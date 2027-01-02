<div align="center">

<a href="https://mingxia1.github.io/azur-promilia-voice-models/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg" />
    <img src="assets/banner-light.svg" width="100%" alt="Azur Promilia Voice Models" />
  </picture>
</a>

<br/>

[简体中文](README.md) · **English**

[![Voice Preview](https://img.shields.io/badge/Voice_Preview-GitHub_Pages-0EA5E9?style=flat-square)](https://mingxia1.github.io/azur-promilia-voice-models/)
[![KiraPromilia Wiki](https://img.shields.io/badge/KiraPromilia_Wiki-promilia.kiraralink.com-F59E0B?style=flat-square)](https://promilia.kiraralink.com/)
[![Architecture](https://img.shields.io/badge/GPT--SoVITS-v2ProPlus-3B82F6?style=flat-square)](https://github.com/RVC-Boss/GPT-SoVITS)
[![Models](https://img.shields.io/badge/Models-50_(25_Characters)-10B981?style=flat-square)](#model-catalog)
[![Release](https://img.shields.io/badge/Release-v1.0.0-6366F1?style=flat-square)](https://github.com/Mingxia1/azur-promilia-voice-models/releases/tag/v1.0.0)

[Voice Preview](https://mingxia1.github.io/azur-promilia-voice-models/) · [Model Catalog](#model-catalog) · [Quick Download](#quick-download) · [Local Inference](#local-inference) · [Colab Notebook](#colab-online-inference) · [KiraPromilia Wiki](#related-project) · [Disclaimer](#disclaimer)

</div>

---

A collection of standalone Chinese (`ZH`) and Japanese (`JA`) **GPT-SoVITS `v2ProPlus`** character voice models for *Azur Promilia* (《蓝色星原：旅谣》), complete with a zero-dependency downloader, local GPU offline inference tool, [voice preview page](https://mingxia1.github.io/azur-promilia-voice-models/), and self-contained Google Colab notebook.

<a href="https://promilia.kiraralink.com/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/wiki-card-en-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="assets/wiki-card-en-light.svg" />
    <img src="assets/wiki-card-en-light.svg" width="100%" alt="KiraPromilia · Azur Promilia Wiki (promilia.kiraralink.com)" />
  </picture>
</a>

## Model Catalog

Includes **25 characters × separate Chinese & Japanese models (50 bundles total)** hosted on [Releases `v1.0.0`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/tag/v1.0.0). Full metadata and checksums are available in [`catalog.json`](catalog.json) and [`SHA256SUMS.txt`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/SHA256SUMS.txt).

| Avatar | Character | Chinese Model (`ZH`) | Japanese Model (`JA`) |
| :---: | :--- | :--- | :--- |
| <div align="center"><img src="assets/avatars/101003.webp" width="44" height="44" alt="Han Youyou" /></div> | **Han Youyou**<br/><sub>寒悠悠 · `101003`</sub> | [`101003_han_youyou_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/101003_han_youyou_zh.zip)<br/><sub>313.8 MB</sub> | [`101003_han_youyou_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/101003_han_youyou_ja.zip)<br/><sub>313.8 MB</sub> |
| <div align="center"><img src="assets/avatars/101007.webp" width="44" height="44" alt="Pengpeng" /></div> | **Pengpeng**<br/><sub>芃芃 · `101007`</sub> | [`101007_pengpeng_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/101007_pengpeng_zh.zip)<br/><sub>313.9 MB</sub> | [`101007_pengpeng_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/101007_pengpeng_ja.zip)<br/><sub>314.0 MB</sub> |
| <div align="center"><img src="assets/avatars/101008.webp" width="44" height="44" alt="Peipei" /></div> | **Peipei**<br/><sub>佩佩 · `101008`</sub> | [`101008_peipei_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/101008_peipei_zh.zip)<br/><sub>313.9 MB</sub> | [`101008_peipei_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/101008_peipei_ja.zip)<br/><sub>313.9 MB</sub> |
| <div align="center"><img src="assets/avatars/101010.webp" width="44" height="44" alt="Tushan Xiaoyu" /></div> | **Tushan Xiaoyu**<br/><sub>涂山小玉 · `101010`</sub> | [`101010_tushanxiaoyu_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/101010_tushanxiaoyu_zh.zip)<br/><sub>313.8 MB</sub> | [`101010_tushanxiaoyu_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/101010_tushanxiaoyu_ja.zip)<br/><sub>313.9 MB</sub> |
| <div align="center"><img src="assets/avatars/101014.webp" width="44" height="44" alt="Lan Xiangzi" /></div> | **Lan Xiangzi**<br/><sub>兰香子 · `101014`</sub> | [`101014_lan_xiangzi_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/101014_lan_xiangzi_zh.zip)<br/><sub>314.2 MB</sub> | [`101014_lan_xiangzi_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/101014_lan_xiangzi_ja.zip)<br/><sub>313.8 MB</sub> |
| <div align="center"><img src="assets/avatars/102001.webp" width="44" height="44" alt="Lily" /></div> | **Lily**<br/><sub>莉莉 · `102001`</sub> | [`102001_lily_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/102001_lily_zh.zip)<br/><sub>313.8 MB</sub> | [`102001_lily_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/102001_lily_ja.zip)<br/><sub>313.8 MB</sub> |
| <div align="center"><img src="assets/avatars/103002.webp" width="44" height="44" alt="Ruby" /></div> | **Ruby**<br/><sub>红宝石 · `103002`</sub> | [`103002_ruby_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/103002_ruby_zh.zip)<br/><sub>313.8 MB</sub> | [`103002_ruby_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/103002_ruby_ja.zip)<br/><sub>313.9 MB</sub> |
| <div align="center"><img src="assets/avatars/104001.webp" width="44" height="44" alt="Minamoto Chiyo" /></div> | **Minamoto Chiyo**<br/><sub>源千代 · `104001`</sub> | [`104001_minamoto_chiyo_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/104001_minamoto_chiyo_zh.zip)<br/><sub>313.8 MB</sub> | [`104001_minamoto_chiyo_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/104001_minamoto_chiyo_ja.zip)<br/><sub>313.9 MB</sub> |
| <div align="center"><img src="assets/avatars/107001.webp" width="44" height="44" alt="Symphoria" /></div> | **Symphoria**<br/><sub>西芙莉雅 · `107001`</sub> | [`107001_symphoria_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/107001_symphoria_zh.zip)<br/><sub>313.9 MB</sub> | [`107001_symphoria_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/107001_symphoria_ja.zip)<br/><sub>314.0 MB</sub> |
| <div align="center"><img src="assets/avatars/107002.webp" width="44" height="44" alt="Metsa" /></div> | **Metsa**<br/><sub>米砂 · `107002`</sub> | [`107002_metsa_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/107002_metsa_zh.zip)<br/><sub>314.0 MB</sub> | [`107002_metsa_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/107002_metsa_ja.zip)<br/><sub>313.9 MB</sub> |
| <div align="center"><img src="assets/avatars/107003.webp" width="44" height="44" alt="Abby" /></div> | **Abby**<br/><sub>阿比 · `107003`</sub> | [`107003_abby_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/107003_abby_zh.zip)<br/><sub>314.0 MB</sub> | [`107003_abby_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/107003_abby_ja.zip)<br/><sub>314.1 MB</sub> |
| <div align="center"><img src="assets/avatars/108001.webp" width="44" height="44" alt="Terara" /></div> | **Terara**<br/><sub>忒拉拉 · `108001`</sub> | [`108001_terara_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/108001_terara_zh.zip)<br/><sub>313.9 MB</sub> | [`108001_terara_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/108001_terara_ja.zip)<br/><sub>313.8 MB</sub> |
| <div align="center"><img src="assets/avatars/108002.webp" width="44" height="44" alt="Luruka" /></div> | **Luruka**<br/><sub>璐璐卡 · `108002`</sub> | [`108002_luruka_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/108002_luruka_zh.zip)<br/><sub>314.1 MB</sub> | [`108002_luruka_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/108002_luruka_ja.zip)<br/><sub>313.9 MB</sub> |
| <div align="center"><img src="assets/avatars/108003.webp" width="44" height="44" alt="Mitty" /></div> | **Mitty**<br/><sub>米蒂 · `108003`</sub> | [`108003_mitty_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/108003_mitty_zh.zip)<br/><sub>313.8 MB</sub> | [`108003_mitty_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/108003_mitty_ja.zip)<br/><sub>313.8 MB</sub> |
| <div align="center"><img src="assets/avatars/108005.webp" width="44" height="44" alt="Katalua" /></div> | **Katalua**<br/><sub>卡塔露 · `108005`</sub> | [`108005_katalua_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/108005_katalua_zh.zip)<br/><sub>313.8 MB</sub> | [`108005_katalua_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/108005_katalua_ja.zip)<br/><sub>313.9 MB</sub> |
| <div align="center"><img src="assets/avatars/109001.webp" width="44" height="44" alt="Morwyn" /></div> | **Morwyn**<br/><sub>末音 · `109001`</sub> | [`109001_morwyn_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/109001_morwyn_zh.zip)<br/><sub>314.0 MB</sub> | [`109001_morwyn_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/109001_morwyn_ja.zip)<br/><sub>313.8 MB</sub> |
| <div align="center"><img src="assets/avatars/109002.webp" width="44" height="44" alt="Shalle" /></div> | **Shalle**<br/><sub>夏儿 · `109002`</sub> | [`109002_shalle_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/109002_shalle_zh.zip)<br/><sub>313.9 MB</sub> | [`109002_shalle_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/109002_shalle_ja.zip)<br/><sub>314.0 MB</sub> |
| <div align="center"><img src="assets/avatars/111001.webp" width="44" height="44" alt="Faridah" /></div> | **Faridah**<br/><sub>法兰塔 · `111001`</sub> | [`111001_faridah_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/111001_faridah_zh.zip)<br/><sub>313.9 MB</sub> | [`111001_faridah_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/111001_faridah_ja.zip)<br/><sub>313.9 MB</sub> |
| <div align="center"><img src="assets/avatars/112001.webp" width="44" height="44" alt="Cathbelle" /></div> | **Cathbelle**<br/><sub>姬瑟贝露 · `112001`</sub> | [`112001_cathbelle_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/112001_cathbelle_zh.zip)<br/><sub>313.9 MB</sub> | [`112001_cathbelle_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/112001_cathbelle_ja.zip)<br/><sub>314.0 MB</sub> |
| <div align="center"><img src="assets/avatars/112002.webp" width="44" height="44" alt="Anais" /></div> | **Anais**<br/><sub>艾妮丝 · `112002`</sub> | [`112002_anais_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/112002_anais_zh.zip)<br/><sub>313.9 MB</sub> | [`112002_anais_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/112002_anais_ja.zip)<br/><sub>314.1 MB</sub> |
| <div align="center"><img src="assets/avatars/199001.webp" width="44" height="44" alt="Starborn (Female)" /></div> | **Starborn (Female)**<br/><sub>星临者(女) · `199001`</sub> | [`199001_starborn_f_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/199001_starborn_f_zh.zip)<br/><sub>313.8 MB</sub> | [`199001_starborn_f_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/199001_starborn_f_ja.zip)<br/><sub>313.8 MB</sub> |
| <div align="center"><img src="assets/avatars/199002.webp" width="44" height="44" alt="Starborn (Male)" /></div> | **Starborn (Male)**<br/><sub>星临者(男) · `199002`</sub> | [`199002_starborn_m_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/199002_starborn_m_zh.zip)<br/><sub>313.8 MB</sub> | [`199002_starborn_m_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/199002_starborn_m_ja.zip)<br/><sub>313.9 MB</sub> |
| <div align="center"><img src="assets/avatars/199003.webp" width="44" height="44" alt="Nono" /></div> | **Nono**<br/><sub>诺诺 · `199003`</sub> | [`199003_nono_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/199003_nono_zh.zip)<br/><sub>314.0 MB</sub> | [`199003_nono_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/199003_nono_ja.zip)<br/><sub>314.1 MB</sub> |
| <div align="center"><img src="assets/avatars/199008.webp" width="44" height="44" alt="Maple" /></div> | **Maple**<br/><sub>枫糖 · `199008`</sub> | [`199008_maple_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/199008_maple_zh.zip)<br/><sub>313.8 MB</sub> | [`199008_maple_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/199008_maple_ja.zip)<br/><sub>313.9 MB</sub> |
| <div align="center"><img src="assets/avatars/700000.webp" width="44" height="44" alt="Lumi" /></div> | **Lumi**<br/><sub>露米 · `700000`</sub> | [`700000_lumi_zh.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/700000_lumi_zh.zip)<br/><sub>313.7 MB</sub> | [`700000_lumi_ja.zip`](https://github.com/Mingxia1/azur-promilia-voice-models/releases/download/v1.0.0/700000_lumi_ja.zip)<br/><sub>313.7 MB</sub> |

## Quick Download

Use the built-in downloader [`scripts/download_model.py`](scripts/download_model.py) (Python 3.9+ standard library only; verifies SHA-256 checksums and extracts each archive automatically):

```bash
git clone https://github.com/Mingxia1/azur-promilia-voice-models.git
cd azur-promilia-voice-models

# List all available models
python scripts/download_model.py --list

# Download specific characters by name, ID, or folder name
python scripts/download_model.py 101010_tushanxiaoyu_zh 101010_tushanxiaoyu_ja

# Download all Japanese or all Chinese models
python scripts/download_model.py --all --lang JA

# Download all 50 models (~15.3 GB total)
python scripts/download_model.py --all
```

## Local Inference

Prerequisite: clone [RVC-Boss/GPT-SoVITS](https://github.com/RVC-Boss/GPT-SoVITS) and set up its inference Python environment (RTX 50-series GPUs require PyTorch CUDA 12.8). On first run, [`scripts/local_infer.py`](scripts/local_infer.py) automatically downloads the shared public encoders (`chinese-roberta-wwm-ext-large`, `chinese-hubert-base`, `ERes2NetV2`, and `G2PWModel`).

```bash
# Point to your local GPT-SoVITS directory
export GPTSOVITS_DIR=/path/to/GPT-SoVITS
# Windows PowerShell: $env:GPTSOVITS_DIR = "D:\codes\GPT-SoVITS"

# Synthesize a single voice line (add --ltx23-fps 24 to export LTX-2.3 8n+1 frame-aligned 48 kHz WAV)
python scripts/local_infer.py \
  --model 101010_tushanxiaoyu_ja \
  --lang ja \
  --text "おはようございます、今日も一緒に新しい冒険へ出かけましょうね。" \
  --out outputs/xiaoyu_demo.wav \
  --ltx23-fps 24
```

<details>
<summary><b>Package Structure &amp; Common Inference Options</b></summary>

```text
<model_name>/
├── <model_name>_v2ProPlus_GPT.ckpt     # Stage 1 semantic model weights
├── <model_name>_v2ProPlus_SoVITS.pth   # Stage 2 acoustic model weights
├── ref.wav                             # Default reference audio
├── ref.txt                             # Default reference transcript
├── sample_zh.wav                       # Chinese preview sample
├── sample_ja.wav                       # Japanese preview sample
└── model_info.json                     # Model configuration & metadata
```

- **Controlling tone & emotion**: `ref.wav` and `ref.txt` guide the speaking pace, pauses, and emotional delivery of each utterance. To synthesize a different mood, pass a 4–8 second dry clip of the same character via `--ref-wav` and `--ref-txt` — no retraining required.
- **Text splitting**: Defaults to `--split cut0` (single-pass sentence input). For long paragraphs or cross-lingual long lines, use `--split cut3` (split on sentence periods).
- **LTX-2.3 Audio-Video Alignment**: Passing `--ltx23-fps 24` (or `25`) pads natural lead/tail silence, snaps duration to the LTX-2.3 `8n + 1` frame grid, and exports a 48 kHz stereo PCM16 WAV ready for ComfyUI LTX-2.3 IA2V workflows.

</details>

## Colab Online Inference

No local GPU? Upload [`notebooks/AzurPromilia_Voice_Studio_Colab.ipynb`](notebooks/AzurPromilia_Voice_Studio_Colab.ipynb) to Google Colab (works on T4, L4, or A100) for isolated environment setup, batch line synthesis, interactive WebUI auditioning, and LTX-2.3 audio export.

## Related Project

### [KiraPromilia — Azur Promilia Wiki](https://promilia.kiraralink.com/)

A community wiki and interactive world map for *Azur Promilia* (《蓝色星原：旅谣》), continuously updated with game data and calculators:

- **[Interactive Map](https://promilia.kiraralink.com/map)** — Resource nodes, chests, and regional markers
- **[Characters](https://promilia.kiraralink.com/heroes)** — Character stats, skill multipliers, traits, and voice profiles
- **[Kibos & Work Rankings](https://promilia.kiraralink.com/kibos)** — Kibo traits, egg drop probabilities, and base-work tier lists
- **[Equipment & Soul Essence](https://promilia.kiraralink.com/equipment)** / **[Items & Homestead](https://promilia.kiraralink.com/items)** — Gear affixes, items, and building recipes
- **[Story Archive](https://promilia.kiraralink.com/story)** / **[World Lore](https://promilia.kiraralink.com/world)** / **[Tools](https://promilia.kiraralink.com/tools)** — Main/side story reader, lore compendium, and damage/satiety calculators

## Disclaimer

- All models and scripts in this repository are provided **solely for personal learning, technical research, and non-commercial fan creation**.
- All character likenesses and original voice recordings remain the copyright of the *Azur Promilia* rights holders and respective voice actors.
- Commercial use, impersonation, fraud, defamation, or any unlawful application is **strictly prohibited**.
