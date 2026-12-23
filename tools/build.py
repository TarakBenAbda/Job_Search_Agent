#!/usr/bin/env python3
"""Fabrique dist/agent-recherche-emploi.skill. / Builds the .skill file.
Auteur : Tarak Ben Abda - décembre 2026"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "agent-recherche-emploi"
OUT = ROOT / "dist" / "agent-recherche-emploi.skill"

OUT.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted(SRC.rglob("*")):
        if f.is_file() and "__pycache__" not in f.parts:
            z.write(f, f.relative_to(ROOT))
print(OUT)
