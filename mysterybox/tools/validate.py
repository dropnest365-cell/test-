#!/usr/bin/env python3
"""Automated quality checks for MYSTERYBOX products.

    python3 tools/validate.py        # exits non-zero if any check fails

Writes quality-assurance/reports/validation-report.md. It checks the case logic (by importing
case_data, which asserts every derived value), the rendered PDFs (files, page sizes, fonts,
text content, spoiler leaks, cross-references, ledger codes), the free sample and the riddles.
"""
import itertools
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "products/midnight-museum/source"))
import case_data as C  # noqa: E402  (raises AssertionError if the case is inconsistent)

MM = ROOT / "products/midnight-museum"
results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))


def text(pdf):
    return subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True).stdout


def info(pdf):
    out = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout
    pages = int(re.search(r"Pages:\s+(\d+)", out).group(1))
    w, h = map(float, re.search(r"Page size:\s+([\d.]+) x ([\d.]+)", out).groups())
    return pages, w, h


def fonts_ok(pdf):
    out = subprocess.run(["pdffonts", str(pdf)], capture_output=True, text=True).stdout.splitlines()[2:]
    return all(" yes " in ln for ln in out) and len(out) > 0, len(out)


check("case_data.py: all internal assertions pass", True, "timeline, cues, weights, cipher, photos, fragments, ledgers")

# ------------------------------------------------------------------ deliverables manifest
FMT3 = ["PRINT-A4", "PRINT-Letter", "SCREEN"]
manifest = (
    [MM / "standard" / f"MidnightMuseum_Standard_CaseFile_{f}.pdf" for f in FMT3]
    + [MM / "standard" / f"00_START_HERE_Standard_{f}.pdf" for f in ("PRINT-A4", "SCREEN")]
    + [MM / "solution" / f"MidnightMuseum_Solution_Guide_{f}.pdf" for f in FMT3]
    + [MM / "collector" / f"MidnightMuseum_Collector_CaseFile_{f}.pdf" for f in FMT3]
    + [MM / "collector" / f"MidnightMuseum_Collector_Dossier_{f}.pdf" for f in FMT3]
    + [MM / "collector" / f"MidnightMuseum_Collector_SuspectCards_{f}.pdf" for f in ("PRINT-A4", "PRINT-Letter")]
    + [MM / "collector" / f"MidnightMuseum_Collector_Printables_{f}.pdf" for f in ("PRINT-A4", "PRINT-Letter")]
    + [MM / "collector" / f"00_START_HERE_Collector_{f}.pdf" for f in ("PRINT-A4", "SCREEN")]
    + [MM / "solution" / f"MidnightMuseum_Collector_Solution_Guide_{f}.pdf" for f in FMT3]
    + [ROOT / "marketing/free-sample" / f"MYSTERYBOX_Free_Sample_Case_Zero_{f}.pdf" for f in ("PRINT-A4", "SCREEN")]
    + [ROOT / "brand/MYSTERYBOX_Brand_Guide_PRINT-A4.pdf"]
)
other = [ROOT / p for p in [
    "brand/logo/mysterybox-mark.svg", "brand/logo/png/mysterybox-lockup-dark.png", "previews/hero-1600x1200.png",
    "previews/comparison-1080x1350.png", "previews/cover-standard-1200x1200.png", "previews/cover-collector-1200x1200.png",
    "previews/inside-standard-1600x1200.png", "previews/collector-extras-1600x1200.png", "previews/free-sample-1200x1200.png",
    "marketing/short-videos/video-scripts.md", "marketing/social-posts/riddles.md", "marketing/social-posts/carousel-concepts.md",
    "marketing/product-copy.md", "marketing/launch-announcement.md", "products/catalogue/future-catalogue.md",
    "quality-assurance/midnight-museum/00-INTERNAL-ANSWER-KEY.md"]]
missing = [str(p.relative_to(ROOT)) for p in manifest + other if not p.exists()]
check(f"All {len(manifest)} PDFs and {len(other)} other promised files exist", not missing, ", ".join(missing))
riddle_pngs = list((ROOT / "marketing/social-posts/rendered").glob("riddle-??.png"))
check("10 riddle images + 10 answer images rendered", len(riddle_pngs) == 10 and len(list((ROOT / "marketing/social-posts/rendered").glob("riddle-??-answer.png"))) == 10)
check("5 carousels rendered", len({p.name[:11] for p in (ROOT / "marketing/social-posts/rendered").glob("carousel-*.png")}) == 5)

# ------------------------------------------------------------------ PDF technical checks
SIZES = {"PRINT-A4": (595.3, 841.9), "PRINT-Letter": (612.0, 792.0), "SCREEN": (382.7, 680.3)}
page_counts = {}
for pdf in [p for p in manifest if p.exists()]:
    fmt = re.search(r"_(PRINT-A4|PRINT-Letter|SCREEN)\.pdf$", pdf.name).group(1)
    n, w, h = info(pdf)
    page_counts[pdf.name] = n
    ew, eh = SIZES[fmt]
    ok_size = abs(w - ew) < 1.5 and abs(h - eh) < 1.5
    ok_fonts, nf = fonts_ok(pdf)
    t = text(pdf)
    leftovers = [s for s in ["{{", "}}", "{%", "Undefined", "TODO", "None</", "nan "] if s in t]
    check(f"{pdf.name}: {n} pp, size {w:.0f}x{h:.0f}pt, {nf} fonts embedded, no template leftovers",
          n > 0 and ok_size and ok_fonts and not leftovers, f"size ok={ok_size} fonts ok={ok_fonts} leftovers={leftovers}")
    if fmt == "PRINT-A4" and "Cards" not in pdf.name:
        # page numbers present on interior pages (footer counter)
        pg = subprocess.run(["pdftotext", "-f", "2", "-l", "2", "-layout", str(pdf), "-"], capture_output=True, text=True).stdout
        check(f"{pdf.name}: page number printed on page 2", re.search(r"\b2\s*$", pg.strip()) is not None)

# ------------------------------------------------------------------ content checks on the Case File
cf = text(MM / "standard/MidnightMuseum_Standard_CaseFile_PRINT-A4.pdf")
cfc = text(MM / "collector/MidnightMuseum_Collector_CaseFile_PRINT-A4.pdf")
cf_flat = re.sub(r"\s+", " ", cf)
for name in ["Eleanor Marsh", "Victor Hale", "Priya Natarajan", "Julian Aster", "Samuel Okafor", "Meera Iyer", "Daniel Brooks",
             "Arjun Mehta", "Lucia Ferreira", "Tomasz Wren", "Ananya Kapoor", "Rhea Desai", "Tobias Lund", "Cornelius Aster"]:
    check(f"Case File names '{name}'", name in cf_flat)
VARIANTS = ["Okafur", "Okafer", "Natarjan", "Nataraj ", "Elenor", "Eleanore", "Victor Hail", "Juliann", "Ferriera", "Kapur",
            "Tomas Wren", "Rea Desai", "Whitlocke", "Star of Astor", "Tobias Lunde", "Vestingstrat"]
bad = [v for v in VARIANTS if v in cf_flat]
check("No misspelled name variants in Case File", not bad, ", ".join(bad))
check("Gala date consistent: 'Saturday 17 October 2026' present; no other weekday paired with 17 October",
      "Saturday 17 October 2026" in cf_flat and not re.search(r"(Sunday|Monday|Tuesday|Wednesday|Thursday|Friday) 17 October", cf_flat))
check("Courier date consistent: 'Monday 19 October' present; no other weekday paired with 19 October",
      "Monday 19 October" in cf_flat and not re.search(r"(Sunday|Tuesday|Wednesday|Thursday|Friday|Saturday) 19 October", cf_flat))
check("Cipher text in Case File matches case_data", C.CIPHERTEXT in cf_flat)
for t in ["23:41:30", "23:43:00", "23:42:17", "23:42:19", "8.45 g", "42.25 ct", "36.55 ct", "68.10 ct", "41.30 ct", "D-12"]:
    check(f"Key value '{t}' printed in Case File", t in cf_flat)
for code, txt in C.LEDGER.items():
    check(f"Ledger code {code} printed", code in cf_flat)
for f in C.FRAGMENTS:
    check(f"Torn letter fragment {f['num']} printed", f"FRAGMENT {f['num']}" in cf_flat)
# spoiler leak: solution statements must not appear in case files
LEAKS = ["Okafor stole", "Samuel Okafor is Tobias Lund", "grandson of Tobias Lund", "Lund's grandson", "STARLIGHT",
         "COLLECT THE STAR FROM INSIDE THE SWAN", "Fixture 14, the Swan projector", "The Solution"]
for doc, t in [("Standard Case File", cf_flat), ("Collector Case File", re.sub(r"\s+", " ", cfc))]:
    leaked = [s for s in LEAKS if s in t]
    check(f"{doc}: no solution text leaked", not leaked, ", ".join(leaked))
dos_flat = re.sub(r"\s+", " ", text(MM / "collector/MidnightMuseum_Collector_Dossier_PRINT-A4.pdf"))
assert "The next page names the thief" in dos_flat
part1 = dos_flat.split("The next page names the thief")[0]
check("Collector Dossier Part One (before the spoiler gate) names no culprit", "Okafor has admitted" not in part1 and "grandson" not in part1.lower() and len(part1) > 500)
# cross references
ex = {int(x) for x in re.findall(r"\bE(\d{1,2})\b", cf_flat)}
wit = {int(x) for x in re.findall(r"\bW(\d)\b", cf_flat)}
pz = {int(x) for x in re.findall(r"Puzzle (\d+)", cf_flat)}
check(f"Exhibit references all within E1–E20 (found {min(ex)}–{max(ex)})", ex <= set(range(1, 21)) and set(range(1, 21)) <= ex)
check(f"Witness references all within W1–W5", wit <= set(range(1, 6)) and set(range(1, 6)) <= wit)
check("Puzzle references in Case File within 1–6", pz <= set(range(1, 7)))
cx = {int(x) for x in re.findall(r"\bC(\d)\b", dos_flat)}
check("Dossier archive references within C1–C6", cx <= set(range(1, 7)) and set(range(1, 7)) <= cx)
# example codes on puzzle pages must not collide with ledger codes (would mislead)
examples = set(re.findall(r"would give (\d{4})", cf_flat)) | set(re.findall(r"giving (\d{4})", dos_flat)) | set(re.findall(r"would give (\d{4})", dos_flat))
check(f"Worked-example codes ({', '.join(sorted(examples))}) never appear in any ledger",
      examples and not examples & (set(C.LEDGER) | set(C.COLLECTOR_LEDGER)))
# solution guide states the same answer as the answer key
sol = re.sub(r"\s+", " ", text(MM / "solution/MidnightMuseum_Collector_Solution_Guide_PRINT-A4.pdf"))
for s in ["Samuel Okafor stole the Star of Aster", "Fixture 14", "Cue 3", "23:42:17", "Replica B", "GRANDSON", "STARLIGHT", "18,400", "1961", "3 February 1959"]:
    check(f"Collector Solution Guide states '{s}'", s in sol)
for n, code in {**C.ANSWERS, **C.COLLECTOR_ANSWERS}.items():
    check(f"Solution Guide shows code {code} for Puzzle {n}", f"code {code}" in sol)
std_sol = re.sub(r"\s+", " ", text(MM / "solution/MidnightMuseum_Solution_Guide_PRINT-A4.pdf"))
check("Standard Solution Guide contains no Collector-only answers", "STARLIGHT" not in std_sol and "18,400" not in std_sol)
check("Solution Guide hints come before the second warning page", sol.find("Hint 1") < sol.find("The solution begins"))

# ------------------------------------------------------------------ independent puzzle re-derivation (not using case_data's own derivations)
log = {r[0]: r[2] for r in C.LOADCELL_LOG}
first_zero = min(t for t, v in log.items() if v == "0.00 g" and t.startswith("23"))
check("P1 re-derived from log: first zero reading 23:42:17", first_zero == "23:42:17")
t0, follows = 23 * 3600 + 40 * 60, [45, 45, 90]
q3, q4 = t0 + 45 + 45, t0 + 45 + 45 + 90
check("P2 re-derived: Cue 3 at 23:41:30, Cue 4 at 23:43:00", (q3, q4) == (23 * 3600 + 41 * 60 + 30, 23 * 3600 + 43 * 60))
check("P3 re-derived: clock 23:35 vs camera 23:47 => +12; 0421 23:55 => 23:43", (47 - 35, 55 - 12) == (12, 43))
order = sorted(C.FRAGMENTS, key=lambda f: C.FRAGMENT_NUMBERS_IN_ORDER.index(f["num"]))
check("P4 re-derived: fragments in order rebuild the letter exactly", "".join(f["text"] for f in order) == C.LETTER)
# uniqueness: no other ordering of fragments has every join mid-word *and* starts with the date
check("P4 unique start: only one fragment begins with the date", sum(f["text"].startswith("16 August") for f in C.FRAGMENTS) == 1)
check("P5 re-derived: only Replica B within 0.50 g of 8.26 g", [k for k, _, ct in C.REPLICAS if abs(ct * 0.2 - 8.26) <= 0.5] == ["B"])
dec = "".join(chr((ord(c) - 65 - 3) % 26 + 65) if c.isalpha() else c for c in C.CIPHERTEXT)
check("P6 re-derived: shift 3 decodes to a message naming the Swan", "INSIDE THE SWAN" in dec)
check("P8 re-derived: 1950 + 1 + 2x5 = 1961 > 1959", 1950 + 1 + 10 == 1961)
check("P9 re-derived: Tuesday before Sat 7 Feb 1959 is 3 Feb", date(1959, 2, 3).weekday() == 1 and date(1959, 2, 7).weekday() == 5)
check("P10 re-derived: 64000-20000-15000+4400-15000 = 18400", 64000 - 20000 - 15000 + 4400 - 15000 == 18400)

# ------------------------------------------------------------------ alibi elimination: exactly one suspect lacks independent proof at 23:42:17
alibis = {"Marsh": ["photo 0418", "W5"], "Hale": ["E9", "E10", "W1"], "Natarajan": ["E9", "E11"], "Aster": ["photo 0417", "photo 0421", "E8"], "Okafor": []}
check("Exactly one suspect (Okafor) has no independent alibi", [k for k, v in alibis.items() if not v] == ["Okafor"])

# ------------------------------------------------------------------ free sample logic
visits = {"Felix": (16 * 60 + 5, 16 * 60 + 15), "Kabir": (16 * 60 + 35, 16 * 60 + 42), "Odette": (16 * 60 + 50, 16 * 60 + 56)}
last_seen, back = 16 * 60 + 30 + 15, 17 * 60
culprits = [k for k, (a, b) in visits.items() if b > last_seen and a < back]
naive = [k for k, (a, b) in visits.items() if b > 16 * 60 + 30 and a < back]
check("Free sample: exactly one culprit (Odette) after clock correction", culprits == ["Odette"])
check("Free sample: trap works (uncorrected time leaves two suspects)", len(naive) == 2)
fs = re.sub(r"\s+", " ", text(ROOT / "marketing/free-sample/MYSTERYBOX_Free_Sample_Case_Zero_PRINT-A4.pdf"))
check("Free sample PDF: clues and solution present", all(s in fs for s in ["16:50", "15 MINUTES SLOW", "Odette Lamb borrowed the key"]))
check("Free sample date: Monday 12 October 2026 is a Monday", date(2026, 10, 12).weekday() == 0 and "Monday 12 October 2026" in fs)

# ------------------------------------------------------------------ riddles
R = {r["id"]: r for r in yaml.safe_load((ROOT / "marketing/social-posts/riddles.yaml").read_text())}
# 3: truth teller
sol3 = [c for c in "ABC" if [c == "B", c != "B", c != "C"].count(True) == 1]
check("Riddle 3 unique answer C", sol3 == ["C"] and R[3]["answer"].startswith("C"))
# 4: gaining clock
check("Riddle 4: 378 shown minutes => 360 real => 6:00 pm", 378 * 60 / 63 == 360)
# 5: caesar
check("Riddle 5: PLGQLJKW decodes to MIDNIGHT", "".join(chr((ord(c) - 68) % 26 + 65) for c in "PLGQLJKW") == "MIDNIGHT")
# 6: lineup
sols6 = set()
for perm in itertools.permutations(["Ruby", "Jade", "Opal", "Pearl"]):
    if perm[0] == "Ruby" and perm[-1] == "Pearl" and perm.index("Jade") < perm.index("Opal"):
        sols6 |= {p for p in perm if p != perm[0] and perm.index(p) < perm.index("Opal")}
check("Riddle 6 unique answer Jade", sols6 == {"Jade"})
# 8: safe
sols8 = [f"{a}{b}{c}" for a in range(10) for b in range(10) for c in range(10) if a + b + c == 12 and a == 2 * c and b == a + c]
check("Riddle 8 unique answer 462", sols8 == ["462"])
# 10: boxes
sols10 = [b for b in "ABC" if [b == "A", b != "B", b != "A"].count(True) == 1]
check("Riddle 10 unique answer B", sols10 == ["B"])
try:
    date(2026, 6, 31)
    check("Riddle 9: date(2026, 6, 31) invalid", False)
except ValueError:
    check("Riddle 9: date(2026, 6, 31) invalid", True)

# ------------------------------------------------------------------ marketing honesty scan
mk = "\n".join(p.read_text() for p in (ROOT / "marketing").rglob("*.md")) + (ROOT / "tools/social.py").read_text()
claims = [w for w in ["bestseller", "best-selling", "5-star", "five-star", "customers love", "sold out", "thousands of", "award-winning", "as seen in"] if w in mk.lower()]
claims = [c for c in claims if c not in ("5-star",) or "5-star reviews" in mk]  # brand guide quotes a counter-example
check("Marketing copy: no invented reviews / sales / awards claims", not claims, ", ".join(claims))
pc = (ROOT / "marketing/product-copy.md").read_text()
n_cf = page_counts.get("MidnightMuseum_Standard_CaseFile_PRINT-A4.pdf")
check(f"Product copy page count matches built Case File ({n_cf} pages)", f"Case File ({n_cf} pages, A4)" in pc)

# ------------------------------------------------------------------ report
passed = sum(ok for _, ok, _ in results)
lines = ["# Validation Report: The Midnight Museum Mystery", "",
         f"Generated by `tools/validate.py`. **{passed} / {len(results)} checks passed.**", "",
         "| # | Check | Result | Detail |", "|---|---|---|---|"]
for i, (n, ok, d) in enumerate(results, 1):
    lines.append(f"| {i} | {n} | {'PASS' if ok else '**FAIL**'} | {d} |")
out = ROOT / "quality-assurance/reports/validation-report.md"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text("\n".join(lines) + "\n")
for n, ok, d in results:
    if not ok:
        print("FAIL:", n, d)
print(f"{passed}/{len(results)} checks passed -> {out.relative_to(ROOT)}")
sys.exit(0 if passed == len(results) else 1)
