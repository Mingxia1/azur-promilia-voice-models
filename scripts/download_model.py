#!/usr/bin/env python3
"""Download and SHA-256 verify Azur Promilia GPT-SoVITS v2ProPlus voice models from GitHub Releases.

Zero third-party dependencies (Python 3.9+ stdlib only).

Examples:
  python scripts/download_model.py --list
  python scripts/download_model.py 101010_tushanxiaoyu_zh 101010_tushanxiaoyu_ja
  python scripts/download_model.py --all --dest models
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG_PATH = ROOT / "catalog.json"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def download_with_progress(url: str, dst: Path) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": "azur-promilia-voice-models-downloader"})
    with urllib.request.urlopen(req) as resp, dst.open("wb") as out:
        total = int(resp.headers.get("Content-Length") or 0)
        done = 0
        while True:
            buf = resp.read(1024 * 1024)
            if not buf:
                break
            out.write(buf)
            done += len(buf)
            if total > 0:
                pct = done * 100.0 / total
                print(f"\r  downloading {dst.name}: {done / (1024**2):.1f} / {total / (1024**2):.1f} MB ({pct:5.1f}%)", end="", flush=True)
        print("", flush=True)


def main() -> int:
    ap = argparse.ArgumentParser(description="Download Azur Promilia voice models from GitHub Releases")
    ap.add_argument("models", nargs="*", help="Model folder names or substrings (e.g. 101010_tushanxiaoyu_zh or ruby)")
    ap.add_argument("--all", action="store_true", help="Download all 50 models (~15.4 GB)")
    ap.add_argument("--lang", choices=["ZH", "JA"], default=None, help="Optional language filter when using --all or substring")
    ap.add_argument("--list", action="store_true", help="List available models and exit")
    ap.add_argument("--dest", type=Path, default=ROOT / "models", help="Destination models directory")
    ap.add_argument("--keep-zip", action="store_true", help="Keep downloaded .zip archives after unpacking")
    args = ap.parse_args()

    catalog = json.loads(CATALOG_PATH.read_text(encoding="utf-8-sig"))
    if args.list:
        print(f"{'Folder':28s} {'Name':8s} {'Lang':4s} {'Clips':>5s} {'ZIP MB':>7s}  Ref Text")
        print("-" * 100)
        for c in catalog:
            print(f"{c['folder']:28s} {c['name']:8s} {c['lang']:4s} {c['clips']:5d} {c.get('zip_mb', 0):7.1f}  {c['ref_text'][:40]}")
        return 0

    selected = []
    if args.all:
        selected = list(catalog)
    elif args.models:
        for pat in args.models:
            pl = pat.lower()
            hits = [c for c in catalog if pl in c["folder"].lower() or pl in c["name"].lower() or pl == c["id"]]
            for h in hits:
                if h not in selected:
                    selected.append(h)
    else:
        ap.error("Specify one or more model names, --all, or --list")

    if args.lang:
        selected = [c for c in selected if c["lang"].upper() == args.lang]

    if not selected:
        raise SystemExit("No models matched your filter.")

    args.dest.mkdir(parents=True, exist_ok=True)
    for idx, item in enumerate(selected, 1):
        folder = item["folder"]
        target_dir = args.dest / folder
        if (target_dir / item["gpt_weights"]).exists() and (target_dir / item["sovits_weights"]).exists():
            print(f"[{idx}/{len(selected)}] [SKIP] Already present: {target_dir}")
            continue
        url = item["download_url"]
        zp = args.dest / f"{folder}.zip"
        print(f"[{idx}/{len(selected)}] Fetching {folder} ({item['name']} {item['lang']}) ...")
        download_with_progress(url, zp)
        expected = item.get("sha256", "")
        if expected:
            actual = sha256_file(zp)
            if actual.lower() != expected.lower():
                zp.unlink(missing_ok=True)
                raise RuntimeError(f"SHA-256 mismatch for {zp.name}: expected {expected}, got {actual}")
            print(f"  [OK] SHA-256 verified ({actual[:12]}...)")
        with zipfile.ZipFile(zp, "r") as zf:
            zf.extractall(args.dest)
        if not args.keep_zip:
            zp.unlink(missing_ok=True)
        print(f"  [OK] Unpacked -> {target_dir}")

    print(f"\n[DONE] {len(selected)} model(s) ready in {args.dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
