#!/usr/bin/env python3
"""Offline RTX 5070 Ti GPT-SoVITS v2ProPlus Inference & Sample Regenerator.

Runs with D:\\codes\\GPT-SoVITS\\.venv\\Scripts\\python.exe (PyTorch CUDA 12.8 Blackwell).
Zero Colab compute units required!

Examples:
  # Regenerate clean sample_ja.wav + sample_zh.wav for all 24 trained 5-star models:
  D:\\codes\\GPT-SoVITS\\.venv\\Scripts\\python.exe voice_studio\\local_infer.py --regen-all-samples

  # Synthesize custom line offline (optionally aligned to LTX-2.3 8n+1 frames @ 24fps):
  D:\\codes\\GPT-SoVITS\\.venv\\Scripts\\python.exe voice_studio\\local_infer.py ^
      --model 101010_tushanxiaoyu_zh --lang zh --text "早上好呀！今天的风很温柔，我们一起出发吧。" ^
      --out voice_studio\\outputs\\xiaoyu_test.wav --ltx23-fps 24
"""
from __future__ import annotations

import argparse
import json
import math
import os
import shutil
import subprocess
import sys
import time
import zipfile
from pathlib import Path

os.environ["HF_XET_HIGH_PERFORMANCE"] = "1"
os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"
os.environ["MPLBACKEND"] = "Agg"
os.environ["TOKENIZERS_PARALLELISM"] = "false"
# PyTorch 2.6+ defaults torch.load(weights_only=True), while GPT-SoVITS .ckpt/.pth store OmegaConf/dict metadata
os.environ["TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD"] = "1"

GSV_DIR = Path(os.environ.get("GPTSOVITS_DIR", r"D:\codes\GPT-SoVITS"))
os.environ.setdefault("HF_HOME", str(GSV_DIR / ".cache" / "hf"))

VOICE_STUDIO_DIR = Path(__file__).resolve().parent
MODELS_ROOT = Path(os.environ["VOICE_MODELS_DIR"]) if os.environ.get("VOICE_MODELS_DIR") else (
    VOICE_STUDIO_DIR / "models" if (VOICE_STUDIO_DIR / "models").is_dir() else VOICE_STUDIO_DIR.parent / "models"
)


def log(msg: str) -> None:
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)


def ensure_inference_encoders() -> None:
    """Download lightweight BERT, CNHuBERT, ERes2NetV2 SV, and G2PWModel if missing."""
    from huggingface_hub import HfApi, hf_hub_download

    pm = GSV_DIR / "GPT_SoVITS" / "pretrained_models"
    pm.mkdir(parents=True, exist_ok=True)
    (pm / "fast_langdetect").mkdir(parents=True, exist_ok=True)

    need_check = [
        pm / "chinese-roberta-wwm-ext-large" / "config.json",
        pm / "chinese-hubert-base" / "config.json",
        pm / "sv" / "pretrained_eres2netv2w24s4ep4.ckpt",
    ]
    if any(not p.exists() for p in need_check):
        log("Downloading lightweight GPT-SoVITS v2ProPlus inference encoders (BERT / HuBERT / SV)...")
        api = HfApi()
        all_files = api.list_repo_files("lj1995/GPT-SoVITS")
        pats = [
            "chinese-roberta-wwm-ext-large/*",
            "chinese-hubert-base/*",
            "sv/pretrained_eres2netv2w24s4ep4.ckpt",
        ]
        for pat in pats:
            hits = [f for f in all_files if (f.startswith(pat[:-1]) if pat.endswith("/*") else f == pat)]
            for rel in hits:
                dst = pm / rel
                if dst.exists() and dst.stat().st_size > 1024:
                    continue
                log(f"  [DL] lj1995/GPT-SoVITS :: {rel}")
                dst.parent.mkdir(parents=True, exist_ok=True)
                hf_hub_download("lj1995/GPT-SoVITS", filename=rel, local_dir=str(pm))

    # G2PWModel for accurate Chinese polyphone pronunciation
    g2pw_dir = GSV_DIR / "GPT_SoVITS" / "text" / "G2PWModel"
    if not (g2pw_dir / "g2pW.onnx").exists():
        log("Downloading G2PWModel for Chinese G2P...")
        tmp_dl = GSV_DIR / ".cache" / "g2pw_dl"
        for repo_id, fname in (
            ("L-jasmine/GPT_Sovits", "G2PWModel_1.1.zip"),
            ("xiaooowen/gpt-sovits", "G2PWModel_1.1.zip"),
            ("XXXXRT/GPT-SoVITS-Pretrained", "G2PWModel.zip"),
        ):
            try:
                zp = Path(hf_hub_download(repo_id=repo_id, filename=fname, local_dir=str(tmp_dl)))
                ext_dir = tmp_dl / "ext"
                with zipfile.ZipFile(zp, "r") as zf:
                    zf.extractall(ext_dir)
                hits = list(ext_dir.rglob("g2pW.onnx"))
                if hits:
                    if g2pw_dir.exists():
                        shutil.rmtree(g2pw_dir)
                    shutil.copytree(hits[0].parent, g2pw_dir)
                    shutil.rmtree(tmp_dl, ignore_errors=True)
                    log(f"  [OK] G2PWModel ready -> {g2pw_dir}")
                    break
            except Exception as exc:
                log(f"  [WARN] G2PW mirror {repo_id} failed: {exc}")


def resolve_model_dir(name_or_path: str) -> Path:
    p = Path(name_or_path)
    if p.is_dir():
        return p
    cand = MODELS_ROOT / name_or_path
    if cand.is_dir():
        return cand
    matches = [d for d in MODELS_ROOT.iterdir() if d.is_dir() and name_or_path.lower() in d.name.lower()]
    if len(matches) == 1:
        return matches[0]
    raise FileNotFoundError(f"Model not found: {name_or_path} (matches={[m.name for m in matches]})")


def load_model_meta(model_dir: Path) -> dict:
    info_p = model_dir / "model_info.json"
    info = json.loads(info_p.read_text(encoding="utf-8")) if info_p.exists() else {}
    gpt = (model_dir / info["gpt_weights"]) if info.get("gpt_weights") else sorted(model_dir.glob("*.ckpt"))[0]
    sov = (model_dir / info["sovits_weights"]) if info.get("sovits_weights") else sorted(model_dir.glob("*.pth"))[0]
    ref_wav = model_dir / "ref.wav"
    ref_txt = (model_dir / "ref.txt").read_text(encoding="utf-8").strip()
    return {
        "dir": model_dir,
        "name": model_dir.name,
        "version": info.get("gptsovits_version", "v2ProPlus"),
        "lang": info.get("lang", "ZH").lower(),
        "gpt": gpt,
        "sovits": sov,
        "ref_wav": ref_wav,
        "ref_txt": ref_txt,
        "info": info,
    }


def save_pcm16_wav(out_path: Path, audio, sr: int) -> float:
    import numpy as np
    import soundfile as sf

    out_path.parent.mkdir(parents=True, exist_ok=True)
    if audio.dtype == np.int16:
        audio_f = audio.astype(np.float32) / 32768.0
    else:
        audio_f = audio.astype(np.float32)
    if audio_f.ndim > 1:
        audio_f = audio_f.mean(axis=1)
    # Trim trailing exact zero padding if any, keep gentle 60ms tail
    sf.write(str(out_path), np.clip(audio_f, -1.0, 1.0), sr, subtype="PCM_16")
    return len(audio_f) / float(sr)


def write_ltx23_aligned_wav(raw_wav: Path, out_wav: Path, fps: int = 24, lead_sec: float = 0.25, tail_sec: float = 0.35) -> tuple[int, float]:
    import numpy as np
    import soundfile as sf

    audio_f, sr = sf.read(str(raw_wav), dtype="float32")
    if audio_f.ndim > 1:
        audio_f = audio_f.mean(axis=1)
    lead_n = int(round(lead_sec * sr))
    tail_n = int(round(tail_sec * sr))
    padded = np.concatenate([np.zeros(lead_n, dtype=np.float32), audio_f, np.zeros(tail_n, dtype=np.float32)])
    raw_frames = math.ceil((len(padded) / float(sr)) * fps)
    aligned_frames = max(25, ((max(0, raw_frames - 1) + 7) // 8) * 8 + 1)
    target_dur = aligned_frames / float(fps)
    extra_n = max(0, int(round(target_dur * sr)) - len(padded))
    if extra_n > 0:
        padded = np.concatenate([padded, np.zeros(extra_n, dtype=np.float32)])
    # Resample to 48kHz stereo PCM16 via PyAV (zero external ffmpeg dependency required!)
    import av

    pcm = (np.clip(padded, -1.0, 1.0) * 32767.0).astype(np.int16).reshape(1, -1)
    in_frame = av.AudioFrame.from_ndarray(pcm, format="s16", layout="mono")
    in_frame.sample_rate = sr
    in_frame.pts = 0
    resampler = av.AudioResampler(format="s16", layout="stereo", rate=48000)
    out_wav.parent.mkdir(parents=True, exist_ok=True)
    with av.open(str(out_wav), mode="w", format="wav") as oc:
        stream = oc.add_stream("pcm_s16le", rate=48000, layout="stereo")
        for rf in resampler.resample(in_frame):
            rf.pts = None
            for pkt in stream.encode(rf):
                oc.mux(pkt)
        for rf in resampler.resample(None):
            rf.pts = None
            for pkt in stream.encode(rf):
                oc.mux(pkt)
        for pkt in stream.encode(None):
            oc.mux(pkt)
    return aligned_frames, round(target_dur, 2)


def build_tts_engine(first_meta: dict):
    import numpy as np
    import soundfile as sf
    import torch
    import torchaudio

    # torchaudio >=2.9 delegates load() to torchcodec; shim cleanly via soundfile on Windows
    def _sf_load(filepath, *args, **kwargs):
        data, sr = sf.read(str(filepath), dtype="float32", always_2d=True)
        # soundfile returns (frames, channels); torchaudio expects (channels, frames)
        return torch.from_numpy(np.ascontiguousarray(data.T)), int(sr)

    torchaudio.load = _sf_load

    os.chdir(str(GSV_DIR))
    sys.path.insert(0, str(GSV_DIR))
    sys.path.insert(0, str(GSV_DIR / "GPT_SoVITS"))

    from GPT_SoVITS.TTS_infer_pack.TTS import TTS, TTS_Config

    cfg_path = GSV_DIR / "GPT_SoVITS" / "configs" / "tts_infer.yaml"
    tts_cfg = TTS_Config(str(cfg_path))
    ver = first_meta["version"]
    if ver in tts_cfg.configs:
        tts_cfg.version = ver
        tts_cfg.configs[ver]["t2s_weights_path"] = str(first_meta["gpt"].resolve())
        tts_cfg.configs[ver]["vits_weights_path"] = str(first_meta["sovits"].resolve())
    tts_cfg.t2s_weights_path = str(first_meta["gpt"].resolve())
    tts_cfg.vits_weights_path = str(first_meta["sovits"].resolve())
    tts_cfg.device = "cuda"
    tts_cfg.is_half = True

    tts = TTS(tts_cfg)
    tts.init_t2s_weights(str(first_meta["gpt"].resolve()))
    tts.init_vits_weights(str(first_meta["sovits"].resolve()))
    return tts


def synth_one(
    tts,
    meta: dict,
    text: str,
    text_lang: str,
    out_wav: Path,
    top_k: int = 10,
    top_p: float = 0.8,
    temperature: float = 0.65,
    split_method: str = "cut0",
    speed_factor: float = 1.0,
    seed: int = 42,
    use_cuda_graph: bool = False,
    ref_wav_override: Path | None = None,
    ref_txt_override: str = "",
) -> float:
    req = {
        "text": text,
        "text_lang": text_lang.lower(),
        "ref_audio_path": str((ref_wav_override or meta["ref_wav"]).resolve()),
        "prompt_text": ref_txt_override or meta["ref_txt"],
        "prompt_lang": meta["lang"],
        "top_k": top_k,
        "top_p": top_p,
        "temperature": temperature,
        "text_split_method": split_method,
        "speed_factor": speed_factor,
        "repetition_penalty": 1.35,
        "seed": seed,
        "use_cuda_graph": use_cuda_graph,
    }
    sr, audio = next(tts.run(req))
    return save_pcm16_wav(out_wav, audio, sr)


def synth_with_duration_guard(
    tts,
    meta: dict,
    text: str,
    text_lang: str,
    out_wav: Path,
    min_dur: float,
    max_dur: float,
    top_k: int = 10,
    top_p: float = 0.8,
    temperature: float = 0.65,
    split_method: str = "cut0",
    speed_factor: float = 1.0,
    seed: int = 42,
    use_cuda_graph: bool = False,
    max_attempts: int = 5,
) -> tuple[float, int]:
    best_dur = 0.0
    best_seed = seed
    for attempt in range(max_attempts):
        cur_seed = seed + attempt
        cur_temp = min(0.85, round(temperature + 0.05 * attempt, 2))
        cur_top_k = top_k if attempt == 0 else min(15, top_k + 2 * attempt)
        cur_top_p = top_p if attempt == 0 else min(0.92, round(top_p + 0.03 * attempt, 2))
        dur = synth_one(
            tts, meta, text, text_lang, out_wav,
            top_k=cur_top_k, top_p=cur_top_p, temperature=cur_temp,
            split_method=split_method, speed_factor=speed_factor,
            seed=cur_seed, use_cuda_graph=use_cuda_graph,
        )
        best_dur, best_seed = dur, cur_seed
        if min_dur <= dur <= max_dur:
            return dur, cur_seed
        log(f"    [RETRY {attempt+1}/{max_attempts}] {meta['name']}/{out_wav.name}: dur={dur:.2f}s outside [{min_dur:.1f},{max_dur:.1f}]s (seed={cur_seed})")
    return best_dur, best_seed


def main() -> int:
    ap = argparse.ArgumentParser(description="Local RTX 5070 Ti GPT-SoVITS v2ProPlus inference")
    ap.add_argument("--regen-all-samples", action="store_true", help="Regenerate sample_ja.wav and sample_zh.wav for all models in voice_studio/models/")
    ap.add_argument("--models-filter", type=str, default="", help="Optional comma-separated substring filter for --regen-all-samples")
    ap.add_argument("--model", type=str, default="", help="Model folder name or path for single-line synthesis")
    ap.add_argument("--text", type=str, default="", help="Text to synthesize")
    ap.add_argument("--lang", type=str, default="zh", choices=["zh", "ja", "en", "ko", "auto"])
    ap.add_argument("--out", type=Path, default=None, help="Output WAV path")
    ap.add_argument("--ref-wav", type=Path, default=None, help="Optional custom reference WAV")
    ap.add_argument("--ref-txt", type=str, default="", help="Optional custom reference text")
    ap.add_argument("--split", type=str, default="cut0", choices=["cut0", "cut1", "cut2", "cut3", "cut4", "cut5"])
    ap.add_argument("--top-k", type=int, default=10)
    ap.add_argument("--top-p", type=float, default=0.8)
    ap.add_argument("--temperature", type=float, default=0.65)
    ap.add_argument("--speed", type=float, default=1.0)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--cuda-graph", action="store_true", help="Enable torch static CUDA graph capture (slower startup, useful only for long batch on 1 model)")
    ap.add_argument("--ltx23-fps", type=int, default=0, help="If >0 (e.g. 24 or 25), also export 8n+1 frame-aligned 48kHz WAV for LTX-2.3")
    ap.add_argument("--zh-sample-text", type=str, default="早上好呀，今天的风很温柔，我们一起出发吧。")
    ap.add_argument("--ja-sample-text", type=str, default="おはようございます、今日も一緒に新しい冒険へ出かけましょうね。")
    args = ap.parse_args()

    ensure_inference_encoders()

    if args.regen_all_samples:
        dirs = sorted(d for d in MODELS_ROOT.iterdir() if d.is_dir() and (d / "model_info.json").exists())
        if args.models_filter.strip():
            flts = [x.strip().lower() for x in args.models_filter.split(",") if x.strip()]
            dirs = [d for d in dirs if any(f in d.name.lower() for f in flts)]
        if not dirs:
            raise SystemExit("No trained model directories matched.")

        t0 = time.perf_counter()
        metas = [load_model_meta(d) for d in dirs]
        log(f"Loading GPT-SoVITS v2ProPlus engine on GPU for {len(metas)} models (cut={args.split}, temp={args.temperature}, top_p={args.top_p}, top_k={args.top_k})...")
        tts = build_tts_engine(metas[0])

        catalog_p = MODELS_ROOT / "_CATALOG.json"
        catalog = json.loads(catalog_p.read_text(encoding="utf-8")) if catalog_p.exists() else []
        cat_by_folder = {c["folder"]: c for c in catalog}

        for idx, meta in enumerate(metas, 1):
            t1 = time.perf_counter()
            if idx > 1:
                tts.init_t2s_weights(str(meta["gpt"].resolve()))
                tts.init_vits_weights(str(meta["sovits"].resolve()))
            # Cross-lingual (_zh -> ja) can skip a short comma-delimited greeting under cut0; use period + cut3
            ja_is_cross = meta["lang"] != "ja"
            ja_text = args.ja_sample_text.replace("おはようございます、", "おはようございます。") if ja_is_cross else args.ja_sample_text
            ja_split = "cut3" if ja_is_cross and args.split == "cut0" else args.split
            dur_ja, seed_ja = synth_with_duration_guard(
                tts, meta, ja_text, "ja", meta["dir"] / "sample_ja.wav",
                min_dur=3.8, max_dur=11.0,
                top_k=args.top_k, top_p=args.top_p, temperature=args.temperature,
                split_method=ja_split, speed_factor=args.speed, seed=args.seed,
                use_cuda_graph=args.cuda_graph,
            )
            dur_zh, seed_zh = synth_with_duration_guard(
                tts, meta, args.zh_sample_text, "zh", meta["dir"] / "sample_zh.wav",
                min_dur=3.6, max_dur=10.5,
                top_k=args.top_k, top_p=args.top_p, temperature=args.temperature,
                split_method=args.split, speed_factor=args.speed, seed=args.seed,
                use_cuda_graph=args.cuda_graph,
            )
            if meta["name"] in cat_by_folder:
                cat_by_folder[meta["name"]]["sample_ja_dur"] = round(dur_ja, 2)
                cat_by_folder[meta["name"]]["sample_zh_dur"] = round(dur_zh, 2)
            log(
                f"  [{idx:2d}/{len(metas)}] {meta['name']:27s} | "
                f"sample_ja={dur_ja:4.2f}s(s={seed_ja}) | sample_zh={dur_zh:4.2f}s(s={seed_zh}) "
                f"({time.perf_counter()-t1:.1f}s)"
            )

        if catalog:
            catalog_p.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        log(f"[DONE] Regenerated {len(metas)*2} samples across {len(metas)} models in {time.perf_counter()-t0:.1f}s!")
        return 0

    if not args.model or not args.text:
        ap.error("Provide --regen-all-samples, or both --model and --text")

    meta = load_model_meta(resolve_model_dir(args.model))
    out_wav = args.out or (VOICE_STUDIO_DIR / "outputs" / f"{meta['name']}_{time.strftime('%Y%m%d_%H%M%S')}.wav")
    tts = build_tts_engine(meta)
    dur = synth_one(
        tts, meta, args.text, args.lang, out_wav,
        top_k=args.top_k, top_p=args.top_p, temperature=args.temperature,
        split_method=args.split, speed_factor=args.speed, seed=args.seed,
        use_cuda_graph=args.cuda_graph,
        ref_wav_override=args.ref_wav, ref_txt_override=args.ref_txt,
    )
    log(f"[OK] Saved {out_wav} ({dur:.2f}s)")
    if args.ltx23_fps > 0:
        ltx_wav = out_wav.with_name(f"{out_wav.stem}_ltx{args.ltx23_fps}fps.wav")
        frames, ltx_dur = write_ltx23_aligned_wav(out_wav, ltx_wav, fps=args.ltx23_fps)
        log(f"[OK] LTX-2.3 aligned WAV: {ltx_wav} ({frames} frames @ {args.ltx23_fps}fps, {ltx_dur:.2f}s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
