# Build & Editing Guide

## How the pipeline works
1. **Facts** live in `products/midnight-museum/source/case_data.py`: times, weights, cues, fixtures,
   photos, the letter, cipher, ledgers. Importing it runs dozens of `assert`s; if you break the
   logic, the build stops.
2. **Pages** are Jinja2 templates (`*.j2`) in the same folder; shared layout and components are in
   `templates/` and the look is in `brand/css/mysterybox.css`.
3. `tools/build.py` renders every document in up to three formats (PRINT-A4, PRINT-Letter, SCREEN)
   to HTML in `build/`, then `tools/render.js` prints them to PDF with Chromium. Page numbers use
   CSS `@page` margin boxes; covers use a named page with no margins.
4. `tools/social.py` renders logos, riddle cards, carousels, story, comparison graphic and store
   previews. Previews are made from real PDF pages.
5. `tools/validate.py` checks logic, files, fonts, sizes, names, spoilers, cross-references, ledgers,
   riddles and the free sample, and writes `quality-assurance/reports/validation-report.md`.
6. `tools/package.py` builds the customer ZIPs in `dist/`.

## Setup (all free)
```bash
pip install jinja2 pyyaml pillow
npm install playwright && npx playwright install chromium   # skip if Chromium is already available
sudo apt install poppler-utils                               # pdftotext, pdfinfo, pdffonts, pdftoppm
```
Fonts are bundled in `brand/fonts/` (SIL Open Font License; licences included).

## Common edits
| I want to… | Edit | Then |
|---|---|---|
| Fix a typo in a suspect interview | `source/suspects.j2` | `python3 tools/build.py case_file` |
| Change a time or weight | `case_data.py` **and** the answer key | full build + validate (asserts will tell you what else breaks) |
| Change colours or fonts | `brand/css/mysterybox.css` | full build + social |
| Add a ledger decoy | `LEDGER` in `case_data.py` | build + validate |
| Add a new format (e.g. A5) | `FORMATS` in `tools/build.py` | build |
| Change product copy | `marketing/product-copy.md` | validate (it checks page counts) |

Partial builds: `python3 tools/build.py <substring>` builds only documents whose key contains it,
e.g. `col_` (all Collector files), `solution`, `free_sample`, `brand_guide`.

## Starting Case File 002
1. Copy `products/midnight-museum/` to `products/<slug>/`; empty the templates.
2. Write the internal answer key first (`quality-assurance/<slug>/00-INTERNAL-ANSWER-KEY.md`).
3. Encode every fact in `case_data.py` with assertions **before** writing prose.
4. Add the documents to `DOCS` in `tools/build.py` and the manifest in `tools/validate.py`.
5. Copy `quality-assurance/product-validation-checklist.md` and work through it.

## Playtest kit
`python3 tools/build.py --playtest && python3 tools/package.py` builds the Standard edition stamped
"PLAYTEST COPY · NOT FOR SALE" (version `1.0-playtest`) plus a tester feedback form into `playtest/`,
and zips it as `dist/MYSTERYBOX_MidnightMuseum_PLAYTEST.zip`. Sale files are never overwritten.
Hand testers the ZIP and follow `quality-assurance/playtest-protocol.md`.
