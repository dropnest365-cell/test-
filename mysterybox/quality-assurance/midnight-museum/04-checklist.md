# Case File 001: Completed Validation Checklist

Release candidate v1.0, checked 2026-12-05. Template: `../product-validation-checklist.md`.
Legend: **PASS** verified · **PENDING** not yet done (needs a human or physical test).

## Story & logic
| Check | Status | Evidence |
|---|---|---|
| Internal answer key written before the product | PASS | `00-INTERNAL-ANSWER-KEY.md` |
| Every fact encoded once, with assertions | PASS | `source/case_data.py` (build fails on contradiction) |
| Each puzzle solvable from the listed evidence only | PASS | `03-puzzle-verification.md`; validate.py re-derives all six answers |
| Exactly one suspect fits means + opportunity + motive | PASS | elimination table in the Solution Guide; alibi-uniqueness check |
| Timestamps consistent across all documents | PASS | `02-consistency-matrix.md`; date/time checks in validate.py |
| Names and spellings consistent | PASS | name-variant scan in validate.py |
| Red herrings each have an innocent explanation | PASS | Solution Guide, section C |
| Content suitable for a broad audience (no gore) | PASS | manual read-through |
| Collector extras solvable and consistent with the main case | PASS | `01-collector-answer-key.md`; P7–P10 re-derived; ledger has no collisions |

## Puzzles & ledger
| Check | Status | Evidence |
|---|---|---|
| Six puzzle answers confirm in the ledger | PASS | validate.py ledger checks |
| Decoys say NOT QUITE with a useful nudge | PASS | validate.py |
| Worked examples never equal a real or decoy code | PASS | example-collision check |
| 10 marketing riddles each have one valid answer | PASS | brute-force checks in validate.py |

## Files & layout
| Check | Status | Evidence |
|---|---|---|
| All 32 promised PDFs exist, plus previews, social, docs | PASS | manifest check (validate.py) |
| Fonts embedded; no missing glyphs or template leftovers | PASS | pdffonts + text scan |
| Page numbers on content pages | PASS | validate.py |
| Solution separate from investigation; no spoilers in case files or marketing | PASS | spoiler-leak scan; solution in its own ZIP folder |
| Cross-references (E1–E20, W1–W5, C1–C6) all resolve | PASS | validate.py |
| Visual review of every document (contact sheets) | PASS | reviewed during build; overflows fixed (see `02-consistency-matrix.md`) |
| Screen edition readable at phone width (390 px) | PASS | rendered and inspected |
| Free sample solvable with a unique answer | PASS | free-sample logic check |
| Marketing contains no invented reviews, sales figures or fake urgency | PASS | honesty scan |

## Still to do before selling
| Check | Status | How |
|---|---|---|
| Independent play-test (3+ groups who have never seen the case) | **PENDING** | `../playtest-protocol.md` |
| Physical print test, A4 and Letter, at 100 % | **PENDING** | print one copy of each; check margins and greyscale legibility |
| Duplex test of suspect cards (flip on long edge) | **PENDING** | print `SuspectCards` double-sided; check front/back alignment |
| Store download test on phone and laptop | **PENDING** | `../../documentation/selling-guide.md` |

Automated checks cannot replace a real player. Do not mark the product "ready to sell" until the
PENDING rows pass.
