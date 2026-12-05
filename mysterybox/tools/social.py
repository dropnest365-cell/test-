#!/usr/bin/env python3
"""Render logo files, social-media graphics and store preview images (PNG).

    python3 tools/social.py

Needs the PDFs from tools/build.py (previews are made from real product pages).
"""
import json
import subprocess
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build" / "social"
MM = ROOT / "products/midnight-museum"
SOC = ROOT / "marketing/social-posts"
OUT = SOC / "rendered"
PREV = ROOT / "previews"
env = Environment(loader=FileSystemLoader([str(SOC / "templates"), str(ROOT / "templates")]))
FONTS = (ROOT / "brand/fonts/fonts.css").read_text().replace("url('", f"url('file://{ROOT}/brand/fonts/")
jobs = []


def png(tpl, out, W, H, **ctx):
    BUILD.mkdir(parents=True, exist_ok=True)
    html = BUILD / (out.stem + ".html")
    html.write_text(env.get_template(tpl).render(W=W, H=H, fonts_css=FONTS, **ctx))
    out.parent.mkdir(parents=True, exist_ok=True)
    jobs.append({"html": str(html), "png": str(out), "width": W, "height": H, "scale": 1})


def page_png(pdf, page, name, res=110):
    out = BUILD / "pages" / name
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["pdftoppm", "-r", str(res), "-f", str(page), "-l", str(page), "-singlefile", "-png", str(pdf), str(out)], check=True)
    return "file://" + str(out) + ".png"


def find_page(pdf, needle):
    n = int([ln.split()[-1] for ln in subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout.splitlines() if ln.startswith("Pages")][0])
    for p in range(1, n + 1):
        txt = subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), str(pdf), "-"], capture_output=True, text=True).stdout
        if needle in txt:
            return p
    raise SystemExit(f"'{needle}' not found in {pdf.name}")


# ------------------------------------------------------------------ logos (SVG + PNG)
macros = env.get_template("macros.j2").module
logo_dir = ROOT / "brand/logo"
logo_dir.mkdir(parents=True, exist_ok=True)
(logo_dir / "mysterybox-mark.svg").write_text(str(macros.logo_mark(512)))
(logo_dir / "mysterybox-mark-midnight.svg").write_text(str(macros.logo_mark(512, "#0E1726")))
(logo_dir / "mysterybox-gem.svg").write_text(str(macros.gem()).replace('<svg class="gem"', '<svg width="960" height="760"'))
for name, bg, mark, W, H in [("lockup-dark", "#0E1726", "#B08F55", 1600, 900), ("lockup-light", "#F4EEE1", "#0E1726", 1600, 900),
                             ("mark-dark", "#0E1726", "#B08F55", 1024, 1024), ("avatar", "#0E1726", "#B08F55", 800, 800)]:
    png("post-square.html.j2", logo_dir / "png" / f"mysterybox-{name}.png", W, H, bg=bg, kicker="", headline="", body="", footer="")
    # overwrite with a dedicated simple layout
    BUILD.mkdir(parents=True, exist_ok=True)
    lock = "lockup" in name
    word_color = "#F4EEE1" if bg == "#0E1726" else "#0E1726"
    html = BUILD / f"logo-{name}.html"
    html.write_text(f"""<html><head><style>{FONTS} body{{margin:0;width:{W}px;height:{H}px;background:{bg};display:flex;flex-direction:column;align-items:center;justify-content:center}}</style></head><body>
    {macros.logo_mark(int(H * (0.34 if lock else 0.6)), mark)}
    {'<div style="margin-top:50px;font-family:Cormorant Garamond;font-weight:600;font-size:84px;letter-spacing:.32em;color:%s;padding-left:.32em">MYSTERY<span style="color:#B08F55">BOX</span></div><div style="margin-top:24px;font-family:IBM Plex Mono;font-size:24px;letter-spacing:.4em;color:#B08F55">EVERY CASE HAS A SECRET</div>' % word_color if lock else ''}
    </body></html>""")
    jobs[-1]["html"] = str(html)

# ------------------------------------------------------------------ riddles
riddles = yaml.safe_load((SOC / "riddles.yaml").read_text())
md = ["# Ten Standalone Detective Riddles", "",
      "Generated from `riddles.yaml` by `tools/social.py`. Logic and number riddles are machine-checked by `tools/validate.py`.",
      "Images: `rendered/riddle-NN.png` (question) and `rendered/riddle-NN-answer.png`.", ""]
for r in riddles:
    n = f"{r['id']:02d}"
    png("post-square.html.j2", OUT / f"riddle-{n}.png", 1080, 1080, kicker=f"Detective riddle #{r['id']} · {r['title']}",
        headline=r["riddle"], hsize=56 if len(r["riddle"]) < 190 else 46, body="", footer="Answer tomorrow")
    png("post-square.html.j2", OUT / f"riddle-{n}-answer.png", 1080, 1080, kicker=f"Riddle #{r['id']} · Answer",
        headline=r["answer"], hsize=88, body=r["why"], bsize=32)
    md += [f"## {r['id']}. {r['title']}", "", f"**Riddle:** {r['riddle']}", "", f"**Answer:** {r['answer']}", "", f"**Why:** {r['why']}", ""]
(SOC / "riddles.md").write_text("\n".join(md))

# ------------------------------------------------------------------ carousels
carousels = {
    1: ("Case Zero", [
        dict(headline="A key vanished from a curator's desk.", body="Three visitors. Three clues. Can you name the culprit?"),
        dict(headline="The visitor book", doc_tag="Clue 1", doc="Felix 16:05–16:15<br>Kabir 16:35–16:42<br>Odette 16:50–16:56", body="Times from the corridor clock, which is correct."),
        dict(headline="The curator", doc_tag="Clue 2", doc="“The key was there when my office clock said 4:30. When the bell rang five, it was gone.”"),
        dict(headline="The catch", doc_tag="Clue 3", doc="Facilities ticket: the office wall clock runs 15 minutes slow."),
        dict(headline="Your turn.", body="Who borrowed the key? Comment your answer, then swipe."),
        dict(headline="Odette.", body="4:30 on a clock 15 minutes slow is really 4:45. Only Odette visited after that. Play the full free case: link in bio."),
        dict(logo=True)]),
    2: ("What's inside", [
        dict(headline="What's inside a MYSTERYBOX case file?"),
        dict(headline="A briefing", body="Inspector Desai hands you the case: a diamond, a sealed museum, five suspects."),
        dict(headline="Five suspects", body="Each with a profile and an interview. One of them is lying."),
        dict(headline="Twenty documents", body="Logs, letters, a floor plan, a contact sheet, a torn note, all reproduced in full."),
        dict(headline="Six puzzles", body="Linked together, each with a code you can check in the ledger."),
        dict(headline="Your accusation", body="Sign it, then open the separate solution guide and score yourself out of 10."),
        dict(logo=True)]),
    3: ("Detective habits", [
        dict(headline="Think like a detective: five habits"),
        dict(headline="1 · Ask whose clock.", body="A time is only as good as the clock that recorded it."),
        dict(headline="2 · Claims are not proof.", body="“I was in the booth” is a claim. A door log is proof."),
        dict(headline="3 · Notice what didn't happen.", body="An alarm that never sounded is a clue."),
        dict(headline="4 · Units matter.", body="Grams, carats, minutes, seconds. Convert before you compare."),
        dict(headline="5 · Every lie has a reason.", body="Find the motive and you'll know where to look."),
        dict(logo=True)]),
    4: ("Which edition?", [
        dict(headline="Standard or Collector?"),
        dict(headline="Standard", body="The complete case: 20 evidence documents, 6 puzzles, worksheet, accusation form, solution guide. A4, Letter and Screen."),
        dict(headline="Collector adds…", body="Bonus puzzle: Ninety Seconds, played during the case."),
        dict(headline="…a second mystery", body="The Lund Papers: six archive documents, three puzzles and a verdict on a sixty-year-old claim."),
        dict(headline="…and a game night", body="12 suspect & witness cards, host's guide, case board, evidence tags, envelope labels, certificate."),
        dict(headline="Same fair case.", body="Choose the depth you want."),
        dict(logo=True)]),
    5: ("Riddle week", [dict(headline="Five riddles. No googling.")] +
        [dict(headline=f"Riddle #{r['id']}", body=r["riddle"]) for r in riddles if r["id"] in (3, 4, 6, 8, 10)] +
        [dict(headline="Answers are in the caption.", body="Swipe back and check your reasoning."), dict(logo=True)]),
}
for cid, (kicker, slides) in carousels.items():
    for i, s in enumerate(slides, 1):
        png("carousel.html.j2", OUT / f"carousel-{cid:02d}-{i:02d}.png", 1080, 1350, kicker=kicker, n=i, total=len(slides),
            light=(i % 2 == 0 and not s.get("logo")), hsize=78 if len(s.get("headline", "")) < 40 else 64, **s)

# ------------------------------------------------------------------ story + comparison
png("story.html.j2", OUT / "story-launch.png", 1080, 1920, kicker="Case File 001 · Now open", headline="The Midnight<br>Museum Mystery",
    body="A diamond vanished in ninety seconds.", footer="Free sample case · link in bio")
png("post-square.html.j2", OUT / "post-launch.png", 1080, 1080, kicker="Case File 001 · Now open",
    headline="A diamond vanished in ninety seconds. Five suspects. One of them is lying.", hsize=66,
    body="The Midnight Museum Mystery: a printable detective case for 1–6 players.", bsize=32)
rows = [("Full investigation: 5 suspects, 20 documents", "✓", "✓"), ("Six interlocking puzzles + answer ledger", "✓", "✓"),
        ("Worksheet & accusation form", "✓", "✓"), ("Solution guide with hints", "✓", "✓"),
        ("A4 · US Letter · Screen formats", "✓", "✓"), ("Bonus puzzle: Ninety Seconds", "–", "✓"),
        ("The Lund Papers: second investigation", "–", "✓"), ("3 extra puzzles + verdict", "–", "✓"),
        ("12 suspect & witness cards", "–", "✓"), ("Host's guide, case board, tags, labels", "–", "✓"),
        ("Case Closed certificate", "–", "✓")]
png("comparison.html.j2", PREV / "comparison-1080x1350.png", 1080, 1350, rows=rows)
png("comparison.html.j2", PREV / "comparison-1600x1200.png", 1600, 1200, rows=rows, fs=26, pad=13)

# ------------------------------------------------------------------ previews from real pages
std = MM / "standard/MidnightMuseum_Standard_CaseFile_PRINT-A4.pdf"
col = MM / "collector/MidnightMuseum_Collector_CaseFile_PRINT-A4.pdf"
dos = MM / "collector/MidnightMuseum_Collector_Dossier_PRINT-A4.pdf"
cards = MM / "collector/MidnightMuseum_Collector_SuspectCards_PRINT-A4.pdf"
prt = MM / "collector/MidnightMuseum_Collector_Printables_PRINT-A4.pdf"
fs = ROOT / "marketing/free-sample/MYSTERYBOX_Free_Sample_Case_Zero_PRINT-A4.pdf"
c_std, c_col, c_dos, c_fs = (page_png(p, 1, n) for p, n in [(std, "std-cover"), (col, "col-cover"), (dos, "dos-cover"), (fs, "fs-cover")])
p_sus = page_png(std, find_page(std, "Born in Antwerp, raised"), "std-suspect")
p_plan = page_png(std, find_page(std, "Whitlock Museum: Ground Floor"), "std-plan")
p_puz = page_png(std, find_page(std, "YOU NEED: E12"), "std-puzzle")
p_wit = page_png(std, find_page(std, "Statement of Meera Iyer"), "std-witness")
p_cards = page_png(cards, 2, "cards")
p_cert = page_png(prt, find_page(prt, "Case Closed"), "cert")

png("preview.html.j2", PREV / "cover-standard-1200x1200.png", 1200, 1200, pages=[dict(src=c_std, x=330, y=110, w=540)],
    headline="", sub="")
png("preview.html.j2", PREV / "cover-collector-1200x1200.png", 1200, 1200, pages=[dict(src=c_col, x=330, y=110, w=540)], headline="", sub="")
png("preview.html.j2", PREV / "hero-1600x1200.png", 1600, 1200,
    pages=[dict(src=p_plan, x=860, y=150, w=520, r=5), dict(src=p_sus, x=560, y=110, w=520, r=-2), dict(src=c_std, x=200, y=90, w=520, r=-6)],
    headline="The Midnight Museum Mystery", sub="5 suspects · 20 evidence documents · 6 puzzles · 45–60 minutes")
png("preview.html.j2", PREV / "inside-standard-1600x1200.png", 1600, 1200,
    pages=[dict(src=p_wit, x=80, y=110, w=340), dict(src=p_sus, x=450, y=110, w=340), dict(src=p_plan, x=820, y=110, w=340), dict(src=p_puz, x=1190, y=110, w=340)],
    headline="Every document the police have", sub="Briefing · suspects · witnesses · floor plan · evidence · puzzles · worksheet", cap_bottom=150)
png("preview.html.j2", PREV / "collector-extras-1600x1200.png", 1600, 1200,
    pages=[dict(src=c_col, x=90, y=120, w=420, r=-4), dict(src=c_dos, x=560, y=100, w=420), dict(src=p_cards, x=1040, y=130, w=420, r=4)],
    headline="The Collector Edition", sub="Second investigation · bonus puzzle · 12 cards · host's kit · certificate", cap_bottom=110)
png("preview.html.j2", PREV / "free-sample-1200x1200.png", 1200, 1200, pages=[dict(src=c_fs, x=330, y=80, w=540)],
    headline="Free: Case Zero", sub="A ten-minute mystery · download and share", hsize=50, cap_bottom=40)

(BUILD / "jobs.json").write_text(json.dumps(jobs, indent=1))
print(f"Rendering {len(jobs)} images")
subprocess.run(["node", str(ROOT / "tools/render.js"), str(BUILD / "jobs.json")], check=True)
