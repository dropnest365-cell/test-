# MYSTERYBOX Product Validation Checklist (reusable template)

Copy this file to `quality-assurance/<case-slug>/04-checklist.md` for every new product and tick
each line with evidence (file, page, or the automated check number in `reports/validation-report.md`).
A product **may not be listed for sale** until every box is ticked or a waiver is written below it.

## A. Story logic (before any customer-facing page is written)
- [ ] Internal answer key written: one-paragraph truth, fixed facts, master timeline, elimination table
- [ ] Exactly one culprit; method, time, motive and final location each provable from player documents
- [ ] Every suspect except the culprit has an independent alibi (not their own word) for the crime moment
- [ ] Culprit's alibi is breakable by evidence, not by a confession
- [ ] Every red herring has an in-file resolution
- [ ] All dates checked against a real calendar (weekday correct)
- [ ] All times consistent across every document (one master timeline)
- [ ] No outside knowledge required (units, conversions, calendars printed in the file)
- [ ] Content suitable for a broad audience (no graphic violence)

## B. Puzzles
- [ ] Each puzzle has a fixed answer, derived in `case_data.py` with assertions
- [ ] Each answer re-derived independently in `tools/validate.py`
- [ ] Uniqueness argued in `03-puzzle-verification.md` (no second answer fits)
- [ ] Each puzzle lists the exhibits it needs; all exist
- [ ] Ledger: every correct code present and CONFIRMED; decoys cover common slips; no collisions
- [ ] Worked-example codes on puzzle pages are not in any ledger
- [ ] Hints: three tiers per puzzle, in the Solution Guide, before the warning page

## C. Documents & files
- [ ] All promised deliverables exist (automated manifest check)
- [ ] Print A4, Print US Letter, Screen versions; correct page sizes
- [ ] Fonts embedded in every PDF
- [ ] Page numbers on interior pages
- [ ] No template leftovers (`{{`, `TODO`, `Undefined`)
- [ ] No solution text in case files (automated leak scan)
- [ ] Solution in a separate file, behind a warning page
- [ ] Names spelled consistently (automated variant scan + read-through)
- [ ] Exhibit/witness/puzzle cross-references all resolve

## D. Layout, print and screen
- [ ] Visual review of every page (contact sheets) for overflow, orphans and empty pages
- [ ] Printed test on a home printer at 100 %: margins, legibility, black-and-white readability
- [ ] Duplex test for cards (fronts/backs align)
- [ ] Screen edition read on a phone (≈ 390 px wide) and a tablet
- [ ] Clock faces, floor plan and small labels legible at print and phone sizes

## E. Marketing & honesty
- [ ] No invented reviews, testimonials, sales numbers or awards (automated scan + read-through)
- [ ] Page counts and contents in product copy match the built files
- [ ] Previews use real pages and show no spoilers
- [ ] Free sample solvable and its answer verified
- [ ] Every riddle has one valid answer (logic riddles brute-forced)

## F. Independent play-test (cannot be automated)
- [ ] ≥ 5 groups who have never seen the case, per `playtest-protocol.md`
- [ ] Median play time recorded; ≥ 80 % correct culprit with evidence
- [ ] All reported confusions logged and resolved, re-tested

## Waivers / notes
_(write any exception here, with reason and owner)_
