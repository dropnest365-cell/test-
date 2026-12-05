#!/usr/bin/env python3
"""Assemble the customer download ZIPs into dist/ (ready to upload to a store).

    python3 tools/package.py

Standard ZIP: Start Here, Case File (3 formats), Solution Guide (3 formats, in a SOLUTION subfolder).
Collector ZIP: Start Here, Case File, Dossier, Cards, Printables, Collector Solution Guide (SOLUTION subfolder).
Free sample ZIP: Case Zero (2 formats).
The solution sits in its own folder so it is never opened by accident.
"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MM = ROOT / "products/midnight-museum"
DIST = ROOT / "dist"
DIST.mkdir(exist_ok=True)

packs = {
    "MYSTERYBOX_MidnightMuseum_Standard.zip": [
        (MM / "standard", "*.pdf", ""),
        (MM / "solution", "MidnightMuseum_Solution_Guide_*.pdf", "SOLUTION - open only after your accusation/"),
    ],
    "MYSTERYBOX_MidnightMuseum_Collector.zip": [
        (MM / "collector", "*.pdf", ""),
        (MM / "solution", "MidnightMuseum_Collector_Solution_Guide_*.pdf", "SOLUTION - open only after your accusation/"),
    ],
    "MYSTERYBOX_Free_Sample_Case_Zero.zip": [(ROOT / "marketing/free-sample", "*.pdf", "")],
}
if (ROOT / "playtest").exists():  # built by: python3 tools/build.py --playtest
    packs["MYSTERYBOX_MidnightMuseum_PLAYTEST.zip"] = [
        (ROOT / "playtest", "*.pdf", ""),
        (ROOT / "playtest/SOLUTION - open only after your accusation", "*.pdf",
         "SOLUTION - open only after your accusation/"),
    ]
for name, parts in packs.items():
    with zipfile.ZipFile(DIST / name, "w", zipfile.ZIP_DEFLATED) as z:
        n = 0
        for folder, pattern, prefix in parts:
            for f in sorted(folder.glob(pattern)):
                z.write(f, prefix + f.name)
                n += 1
    print(f"dist/{name}: {n} files, {(DIST / name).stat().st_size / 1e6:.1f} MB")
