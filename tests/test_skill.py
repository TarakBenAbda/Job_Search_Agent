#!/usr/bin/env python3
"""Contrôles du skill avant publication. / Checks run before each release.
Auteur : Tarak Ben Abda - décembre 2026"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "agent-recherche-emploi"
md = (SKILL / "SKILL.md").read_text(encoding="utf-8")

# En-tête accepté par Claude / Header accepted by Claude
head = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", md)
assert head and head[1] == SKILL.name and len(head[2]) <= 1024

# Chaque fichier cité existe / Every file mentioned exists
for f in SKILL.rglob("*.md"):
    for ref in re.findall(r"`((?:references|assets|scripts)/[\w.\-]+)`", f.read_text(encoding="utf-8")):
        assert (SKILL / ref).exists(), f"{f.name} : {ref} introuvable"

# Site vide de données et complet dans les deux langues / Site ships empty, both languages complete
site = (SKILL / "assets/site.html").read_text(encoding="utf-8")
fr, en = (site.split(f"\n{k}:{{title:", 1)[1].split("foot:", 1)[0] for k in ("fr", "en"))
keys = lambda t: sorted(re.findall(r"[{,\s](\w+):(?=[\"{\[\w(])", re.sub(r'"[^"]*"', '""', t)))
assert keys(fr) == keys(en), set(keys(fr)) ^ set(keys(en))
assert not re.search(r"[\w.]+@[\w.]+\.\w+", site)

# Document d'essai fictif / Fictional sample document
sample = {"lang": "en", "name": "Camille Example", "contact": ["Lyon"], "profile": "Nurse.",
          "letter": {"paragraphs": ["Hello."], "closing": "Regards,"}}
with tempfile.TemporaryDirectory() as d:
    p = Path(d) / "a.json"
    p.write_text(json.dumps(sample), encoding="utf-8")
    subprocess.run([sys.executable, str(SKILL / "scripts/make_docs.py"), str(p), d], capture_output=True)
    assert len(list(Path(d).glob("*.docx"))) == 2

# Liens internes de la documentation / Internal links in the documentation
for f in [ROOT / "README.md", *(ROOT / "docs").glob("*.md")]:
    t = f.read_text(encoding="utf-8")
    for link in re.findall(r"\]\((?!https?:|#)([^)#]+)", t) + re.findall(r'src="(?!https?:)([^"]+)"', t):
        assert (f.parent / link).exists(), f"{f.name} : {link}"
print("OK")
