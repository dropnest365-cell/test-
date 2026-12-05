#!/usr/bin/env python3
"""Build every MYSTERYBOX document from its templates.

    python3 tools/build.py              # build everything
    python3 tools/build.py case_file    # build only documents whose key contains "case_file"

Pipeline: Jinja2 templates -> HTML (in build/, git-ignored) -> Chromium (tools/render.js) -> PDF/PNG.
Everything is free and offline: Python 3 + Jinja2, Node + Playwright's Chromium, poppler-utils.
"""
import json
import subprocess
import sys
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build"
VERSION = "1.0"
sys.path.insert(0, str(ROOT / "products/midnight-museum/source"))
import case_data  # noqa: E402  (asserts the case is internally consistent on import)

FORMATS = {
    "PRINT-A4": dict(fmt="print", w="210mm", h="297mm", margin="18mm 17mm 20mm 17mm", label="Print edition · A4"),
    "PRINT-Letter": dict(fmt="print", w="8.5in", h="11in", margin="17mm 17mm 20mm 17mm", label="Print edition · US Letter"),
    "SCREEN": dict(fmt="screen", w="135mm", h="240mm", margin="12mm 10mm 15mm 10mm", label="Screen edition"),
}
ALL = list(FORMATS)
PRINT = ["PRINT-A4", "PRINT-Letter"]
MM = "products/midnight-museum"
SOL = "MidnightMuseum_Solution_Guide"
CSOL = "MidnightMuseum_Collector_Solution_Guide"

# key: (template, output folder, file stem, formats, extra context)
DOCS = {
    "std_case_file": ("case_file.html.j2", f"{MM}/standard", "MidnightMuseum_Standard_CaseFile", ALL,
                      dict(edition_label="Standard Edition", solution_filename=SOL + ".pdf",
                           footer_left="MYSTERYBOX · Case File 001 · The Midnight Museum Mystery")),
    "std_solution": ("solution.html.j2", f"{MM}/solution", SOL, ALL,
                     dict(edition_label="Standard Edition", collector=False,
                          footer_left="MYSTERYBOX · Solution Guide · Spoilers")),
    "std_start_here": ("start_here.html.j2", f"{MM}/standard", "00_START_HERE_Standard", ["PRINT-A4", "SCREEN"],
                       dict(edition_label="Standard Edition", collector=False, footer_left="MYSTERYBOX · Start Here")),
    "col_case_file": ("case_file.html.j2", f"{MM}/collector", "MidnightMuseum_Collector_CaseFile", ALL,
                      dict(edition_label="Collector Edition", solution_filename=CSOL + ".pdf",
                           footer_left="MYSTERYBOX · Case File 001 · Collector Edition")),
    "col_dossier": ("collector_dossier.html.j2", f"{MM}/collector", "MidnightMuseum_Collector_Dossier", ALL,
                    dict(edition_label="Collector Edition", solution_filename=CSOL + ".pdf",
                         footer_left="MYSTERYBOX · Collector Dossier")),
    "col_cards": ("suspect_cards.html.j2", f"{MM}/collector", "MidnightMuseum_Collector_SuspectCards", PRINT,
                  dict(edition_label="Collector Edition", footer_left="MYSTERYBOX · Suspect Cards")),
    "col_printables": ("printables.html.j2", f"{MM}/collector", "MidnightMuseum_Collector_Printables", PRINT,
                       dict(edition_label="Collector Edition", footer_left="MYSTERYBOX · Bonus Printables")),
    "col_solution": ("solution.html.j2", f"{MM}/solution", CSOL, ALL,
                     dict(edition_label="Collector Edition", collector=True,
                          footer_left="MYSTERYBOX · Collector Solution Guide · Spoilers")),
    "col_start_here": ("start_here.html.j2", f"{MM}/collector", "00_START_HERE_Collector", ["PRINT-A4", "SCREEN"],
                       dict(edition_label="Collector Edition", collector=True, footer_left="MYSTERYBOX · Start Here")),
    "free_sample": ("free_sample.html.j2", "marketing/free-sample", "MYSTERYBOX_Free_Sample_Case_Zero", ["PRINT-A4", "SCREEN"],
                    dict(edition_label="Free Sample", footer_left="MYSTERYBOX · Free Sample · Case Zero")),
    "playtest_feedback": ("playtest_feedback.html.j2", "playtest", "PLAYTEST_Feedback_Form", PRINT,
                          dict(edition_label="Playtest", footer_left="Playtest Feedback Form")),
    "brand_guide": ("brand_guide.html.j2", "brand", "MYSTERYBOX_Brand_Guide", ["PRINT-A4"],
                    dict(edition_label="Brand Guide", footer_left="MYSTERYBOX · Brand Guide")),
}


def env():
    e = Environment(
        loader=FileSystemLoader([str(ROOT / MM / "source"), str(ROOT / "templates"),
                                 str(ROOT / "marketing/free-sample/source"), str(ROOT / "brand/source")]),
        undefined=StrictUndefined, autoescape=False, trim_blocks=True, lstrip_blocks=True)
    e.globals.update(case_data.CASE)
    return e


def fonts_css():
    css = (ROOT / "brand/fonts/fonts.css").read_text()
    return css.replace("url('", f"url('file://{ROOT}/brand/fonts/")


PLAYTEST_DOCS = ["std_case_file", "std_solution", "std_start_here", "playtest_feedback"]


def build(selected, playtest=False):
    """playtest=True: Standard edition stamped PLAYTEST, written to playtest/ (never overwrites sale files)."""
    BUILD.mkdir(exist_ok=True)
    e, jobs, outputs = env(), [], []
    brand_css = (ROOT / "brand/css/mysterybox.css").read_text()
    for key, (tpl, folder, stem, fmts, extra) in DOCS.items():
        if playtest and key not in PLAYTEST_DOCS:
            continue
        if not playtest and key == "playtest_feedback":
            continue
        if selected and not any(s in key for s in selected):
            continue
        if playtest:
            folder = "playtest/" + ("SOLUTION - open only after your accusation" if "solution" in key else "")
            extra = dict(extra, footer_left="PLAYTEST COPY · NOT FOR SALE · " + extra["footer_left"].replace("MYSTERYBOX · ", ""))
        for fk in fmts:
            f = FORMATS[fk]
            ctx = dict(extra, fmt=f["fmt"], fmt_label=f["label"], version=VERSION + ("-playtest" if playtest else ""), fonts_css=fonts_css(),
                       brand_css=brand_css, page=dict(w=f["w"], h=f["h"], margin=f["margin"]),
                       doc_title=f"{stem.replace('_', ' ')} ({fk})", root=str(ROOT))
            html = BUILD / f"{'PT_' if playtest else ''}{stem}_{fk}.html"
            html.write_text(e.get_template(tpl).render(**ctx))
            out = ROOT / folder / f"{stem}_{fk}.pdf"
            out.parent.mkdir(parents=True, exist_ok=True)
            jobs.append({"html": str(html), "pdf": str(out)})
            outputs.append(out)
    (BUILD / "jobs.json").write_text(json.dumps(jobs, indent=1))
    print(f"Rendering {len(jobs)} PDFs")
    subprocess.run(["node", str(ROOT / "tools/render.js"), str(BUILD / "jobs.json")], check=True)
    for o in outputs:
        pages = subprocess.run(["pdfinfo", str(o)], capture_output=True, text=True).stdout
        n = [ln.split()[-1] for ln in pages.splitlines() if ln.startswith("Pages")][0]
        print(f"  {o.relative_to(ROOT)}  ({n} pages)")


if __name__ == "__main__":
    args = sys.argv[1:]
    build([a for a in args if a != "--playtest"], playtest="--playtest" in args)
