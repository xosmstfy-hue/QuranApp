#!/usr/bin/env python3
"""Crop phone screenshots from fastlane assets into shots/ for the poster and OG image."""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "fastlane/metadata/android/en-US/images/phoneScreenshots"
OUT = Path(__file__).resolve().parent / "shots"
BOX = (88, 290, 992, 1920)
PICKS = {"Screenshot_3.png": "mushaf.png", "Screenshot_2.png": "translations.png", "Screenshot_4.png": "audio.png"}

OUT.mkdir(exist_ok=True)
for src, dst in PICKS.items():
    Image.open(SRC / src).convert("RGB").crop(BOX).save(OUT / dst, optimize=True)
    print("wrote", OUT / dst)
