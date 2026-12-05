# MYSTERYBOX

**Every case has a secret.** Original, downloadable detective investigations, written once and sold
repeatedly at zero running cost.

## First product: *The Midnight Museum Mystery* (Case File 001)

A private gala. A 41.30-carat blue diamond, the Star of Aster, is revealed at midnight as a fake.
Five suspects, five witnesses, a floor plan, a timeline, twenty evidence documents and six
interlocking puzzles. The player names who, how, when, why and where the diamond is hidden.
45–60 minutes, 1–6 players.

| Ready-to-sell download | Contents |
|---|---|
| `dist/MYSTERYBOX_MidnightMuseum_Standard.zip` | Start Here · Case File · Solution Guide (in a SOLUTION folder): A4, US Letter, Screen |
| `dist/MYSTERYBOX_MidnightMuseum_Collector.zip` | Standard plus Collector Dossier (bonus puzzle + *The Lund Papers* investigation), 12 suspect/witness cards, printables kit, Collector Solution Guide |
| `dist/MYSTERYBOX_Free_Sample_Case_Zero.zip` | *Case Zero: The Curator's Key*, a free 10-minute lead magnet |

## Repository map

```
mysterybox/
├─ brand/                  logo (SVG/PNG), fonts (OFL), design-system CSS, Brand Guide PDF
├─ templates/              shared Jinja layout + macros (covers, documents, clock, gem, forms)
├─ products/
│  ├─ midnight-museum/
│  │  ├─ source/           case_data.py (canonical facts + assertions) and page templates
│  │  ├─ standard/         Standard Case File + Start Here (PDF)
│  │  ├─ collector/        Collector Case File, Dossier, Cards, Printables, Start Here (PDF)
│  │  └─ solution/         Solution Guides (Standard, Collector)
│  └─ catalogue/           future case concepts (not in production)
├─ marketing/
│  ├─ short-videos/        10 video scripts
│  ├─ social-posts/        riddles (yaml + md), carousel concepts, templates, rendered PNGs
│  ├─ free-sample/         Case Zero (PDF + source)
│  ├─ product-copy.md      store descriptions, pricing guidance, FAQ
│  └─ launch-announcement.md
├─ previews/               store images and the comparison graphic (made from real pages)
├─ quality-assurance/      answer keys, consistency matrix, puzzle proofs, checklists, reports
├─ documentation/          build guide, selling guide, customer instructions
├─ tools/                  build.py · social.py · validate.py · package.py · render.js
└─ dist/                   customer ZIPs
```

## Rebuild everything (free, offline)

```bash
python3 tools/build.py      # all PDFs (templates → HTML → Chromium → PDF)
python3 tools/social.py     # logos, social graphics, previews (PNG)
python3 tools/validate.py   # 150+ automated checks → quality-assurance/reports/
python3 tools/package.py    # customer ZIPs → dist/
```

Requirements: Python 3 with Jinja2, PyYAML and Pillow; Node with Playwright (Chromium); poppler-utils.
See `documentation/build-guide.md`.

## Status

- Automated validation: see `quality-assurance/reports/validation-report.md`.
- **Independent play-testing has not yet been done.** Run `quality-assurance/playtest-protocol.md`
  before selling and before writing Case File 002.
