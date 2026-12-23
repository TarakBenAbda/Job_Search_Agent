#!/usr/bin/env python3
"""Crée un CV et une lettre Word à partir d'un fichier JSON, puis contrôle leur longueur.
Builds a Word CV and cover letter from a JSON file, then checks their length.

Usage : python make_docs.py dossier.json dossier_sortie
Auteur : Tarak Ben Abda - décembre 2026

Format JSON (toute clé absente est omise du document / any missing key is left out) :
{
  "lang": "fr",                      # fr, en ou autre ; autre langue : fournir "labels"
  "file_cv": "CV - Nom - Entreprise", "file_letter": "Lettre - Nom - Entreprise",
  "accent": "1F3A5F",
  "name": "", "headline": "", "contact": ["ville", "courriel", "téléphone", "lien"],
  "profile": "",
  "skills": [{"label": "", "items": ["", ""]}],
  "experience": [{"title": "", "org": "", "place": "", "dates": "", "bullets": [""]}],
  "education": [{"title": "", "org": "", "place": "", "dates": "", "bullets": []}],
  "certifications": [""], "languages": [""],
  "extra": [{"title": "", "items": [""]}],
  "labels": {"profile": "", "skills": "", "experience": "", "education": "",
             "certifications": "", "languages": ""},
  "letter": {"date": "", "recipient": [""], "subject": "", "greeting": "",
             "paragraphs": [""], "closing": ""}
}
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

try:
    from docx import Document
    from docx.enum.text import WD_TAB_ALIGNMENT
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Cm, Pt, RGBColor
except ImportError:
    sys.exit("python-docx manquant : pip install python-docx --break-system-packages")

LABELS = {
    "fr": dict(profile="Profil", skills="Compétences", experience="Expérience professionnelle",
               education="Formation", certifications="Certifications", languages="Langues"),
    "en": dict(profile="Profile", skills="Skills", experience="Professional experience",
               education="Education", certifications="Certifications", languages="Languages"),
}


def new_doc(lang, name, title):
    """Page A4, Calibri 11, styles simples lisibles par les logiciels de tri (ATS)."""
    d = Document()
    s = d.sections[0]
    s.page_width, s.page_height = Cm(21), Cm(29.7)
    s.left_margin = s.right_margin = Cm(2)
    s.top_margin = s.bottom_margin = Cm(1.8)
    st = d.styles["Normal"]
    st.font.name, st.font.size = "Calibri", Pt(11)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
    tag = OxmlElement("w:lang")
    tag.set(qn("w:val"), {"fr": "fr-FR", "en": "en-GB"}.get(lang, lang))
    st.element.rPr.append(tag)
    st.paragraph_format.space_after, st.paragraph_format.space_before = Pt(4), Pt(0)
    st.paragraph_format.line_spacing = 1.05
    d.core_properties.author, d.core_properties.title = name, title
    d.core_properties.comments = ""
    return d


def head(d, c, accent):
    p = d.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(c["name"])
    r.bold, r.font.size, r.font.color.rgb = True, Pt(22), accent
    if c.get("headline"):
        p = d.add_paragraph()
        p.paragraph_format.space_after = Pt(1)
        r = p.add_run(c["headline"])
        r.font.size = Pt(12.5)
    if c.get("contact"):
        p = d.add_paragraph("  |  ".join(filter(None, c["contact"])))
        p.paragraph_format.space_after = Pt(6)


def section(d, text, accent):
    p = d.add_paragraph(style="Heading 2")
    p.paragraph_format.space_before, p.paragraph_format.space_after = Pt(10), Pt(4)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.font.name, r.font.size, r.bold, r.font.color.rgb = "Calibri", Pt(13), True, accent
    b, e = OxmlElement("w:pBdr"), OxmlElement("w:bottom")
    for k, v in dict(val="single", sz="6", space="1", color=str(accent)).items():
        e.set(qn("w:" + k), v)
    b.append(e)
    ppr = p._p.get_or_add_pPr()
    ppr.insert_element_before(b, "w:shd", "w:tabs", "w:spacing", "w:ind", "w:jc", "w:outlineLvl", "w:rPr")


def bullets(d, items):
    for t in filter(None, items):
        p = d.add_paragraph(t, style="List Bullet")
        p.paragraph_format.space_after = Pt(2)


def entries(d, items):
    for e in items:
        p = d.add_paragraph()
        p.paragraph_format.space_before, p.paragraph_format.space_after = Pt(4), Pt(0)
        p.paragraph_format.keep_with_next = True
        p.paragraph_format.tab_stops.add_tab_stop(Cm(17), WD_TAB_ALIGNMENT.RIGHT)
        p.add_run(e.get("title", "")).bold = True
        if e.get("dates"):
            p.add_run("\t" + e["dates"])
        sub = ", ".join(filter(None, [e.get("org"), e.get("place")]))
        if sub:
            p = d.add_paragraph()
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.keep_with_next = bool(e.get("bullets"))
            p.add_run(sub).italic = True
        bullets(d, e.get("bullets", []))


def build_cv(c, accent):
    L = {**LABELS.get(c.get("lang", "fr"), LABELS["en"]), **c.get("labels", {})}
    d = new_doc(c.get("lang", "fr"), c["name"], "CV - " + c["name"])
    head(d, c, accent)
    if c.get("profile"):
        section(d, L["profile"], accent)
        d.add_paragraph(c["profile"])
    if c.get("skills"):
        section(d, L["skills"], accent)
        for s in c["skills"]:
            p = d.add_paragraph()
            p.paragraph_format.space_after = Pt(2)
            if s.get("label"):
                p.add_run(s["label"] + (" : " if c.get("lang", "fr") == "fr" else ": ")).bold = True
            p.add_run(", ".join(s["items"]))
    for k in ("experience", "education"):
        if c.get(k):
            section(d, L[k], accent)
            entries(d, c[k])
    for k in ("certifications", "languages"):
        if c.get(k):
            section(d, L[k], accent)
            d.add_paragraph("  |  ".join(c[k]))
    for x in c.get("extra", []):
        section(d, x["title"], accent)
        bullets(d, x["items"])
    return d


def build_letter(c, accent):
    l = c["letter"]
    d = new_doc(c.get("lang", "fr"), c["name"], c["name"])
    head(d, {**c, "headline": ""}, accent)
    for t in l.get("recipient", []):
        d.add_paragraph(t).paragraph_format.space_after = Pt(0)
    if l.get("date"):
        p = d.add_paragraph(l["date"])
        p.paragraph_format.space_before, p.paragraph_format.space_after = Pt(10), Pt(10)
    if l.get("subject"):
        p = d.add_paragraph()
        p.paragraph_format.space_after = Pt(10)
        p.add_run(l["subject"]).bold = True
    for t in filter(None, [l.get("greeting"), *l["paragraphs"], l.get("closing")]):
        d.add_paragraph(t).paragraph_format.space_after = Pt(9)
    d.add_paragraph(c["name"])
    return d


def clean(n):
    return re.sub(r"\s+", " ", re.sub(r"[^\w .\-]", " ", n)).strip()


def pages(f, out):
    """Convertit en PDF, crée une image par page et renvoie le nombre de pages."""
    if not (shutil.which("soffice") and shutil.which("pdftoppm")):
        return None
    chk = out / "controle"
    chk.mkdir(exist_ok=True)
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(chk), str(f)],
                   check=True, capture_output=True, timeout=120)
    for old in chk.glob(f.stem + "-page*.png"):
        old.unlink()
    subprocess.run(["pdftoppm", "-r", "70", "-png", str(chk / (f.stem + ".pdf")),
                    str(chk / (f.stem + "-page"))], check=True)
    return len(list(chk.glob(f.stem + "-page*.png")))


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    c = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    out = Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    accent = RGBColor.from_string(c.get("accent", "1F3A5F"))
    jobs = [(clean(c.get("file_cv") or "CV - " + c["name"]), build_cv, 2)]
    if c.get("letter"):
        jobs.append((clean(c.get("file_letter") or "Lettre - " + c["name"]), build_letter, 1))
    bad = False
    for name, make, limit in jobs:
        f = out / (name + ".docx")
        make(c, accent).save(f)
        n = pages(f, out)
        ok = n is not None and n <= limit
        bad |= not ok
        print(f"{'OK' if ok else 'A CORRIGER'} : {f} : {n if n is not None else 'pages non vérifiées'}"
              f" page(s), maximum {limit}")
    print("Images de contrôle :", out / "controle")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
