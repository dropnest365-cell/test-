# INTERNAL ANSWER KEY — Collector Edition additions

> Internal / not for customers. Extends `00-INTERNAL-ANSWER-KEY.md`. Values are asserted in
> `products/midnight-museum/source/case_data.py`.

The Collector Dossier has two parts:

- **Part One: Field Puzzle** (played *during* the main case, no spoilers): Puzzle 7.
- **Part Two: The Lund Papers** (opened *after* the accusation, because its introduction reveals
  the thief): Puzzles 8–10 + the Extra Investigation Challenge.

## Puzzle 7 — "Ninety Seconds" (sequence) · code 0114

Nine shuffled event cards, each with a letter. Every time is printed in E5, E6/E7 or E10.

| Order | Event | Time | Letter |
|---|---|---|---|
| 1 | Cue 1 started by hand, gallery dark | 23:40:00 | S |
| 2 | Cue 2 fires | 23:40:45 | T |
| 3 | Cue 3 fires, downlight out | 23:41:30 | A |
| 4 | Hale radios the checkpoint | 23:41:52 | R |
| 5 | Brooks replies | 23:42:01 | L |
| 6 | Plinth 0.00 g | 23:42:17 | I |
| 7 | Plinth 8.45 g | 23:42:19 | G |
| 8 | Cue 4 fires, downlight back | 23:43:00 | H |
| 9 | Hale broadcast to all | 23:44:08 | T |

Word **STARLIGHT**; code = letter-sum 19+20+1+18+12+9+7+8+20 = **114 → 0114**.
Card presentation order (card 1…9) = events 7, 3, 9, 1, 5, 8, 2, 6, 4 (`SEQ_SHUFFLE`).

## The Lund Papers — background truth

- 1957: Tobias Lund buys rough no. 58/114 with his own money.
- 10 May 1958: Lund agrees to sell the finished stone to Cornelius Aster for 64,000 BEF.
  **Title passes only on payment in full; until then the stone stays with Lund** (C4 letter).
- Aster pays 20,000 (2 Jun 1958), 15,000 (1 Dec 1958), asks for extra work (+4,400, 14 Jan 1959),
  pays 15,000 (20 Mar 1959). **Aster still owes 18,400** and never pays it.
- 1961: Aster produces an IOU dated 12 May 1959 claiming *Lund* borrowed 25,000 from him, with the
  Star pledged as security, and takes the Star "in settlement" (C5).
- The IOU is forged: its paper was made in 1961 and its witness died in February 1959.

## Puzzle 8 — The Watermark · code 1961

C2 rule: *year = 1950 + stars + 5 × bars*. IOU (C1) watermark: 1 star, 2 bars → **1961**, two years
after the date written on it. Self-check: genuine C4 letter (dated 10 May 1958) shows 3 stars, 1 bar → 1958.

## Puzzle 9 — The Dead Witness · code 0302

C3, *Antwerp Evening Post*, **Saturday 7 February 1959**: Hendrik Maes "passed away peacefully on
Tuesday last"; funeral Thursday 12 February. Calendar strip printed. Tuesday before 7 Feb = **3 Feb 1959**,
three months before the IOU's date (12 May 1959) on which he supposedly witnessed it.

## Puzzle 10 — The Ledger · code 1840

64,000 − 20,000 − 15,000 + 4,400 − 15,000 = **18,400 owed by Aster to Lund** → first four digits 1840.

## Extra Investigation Challenge — verdict (fixed answer)

1. Is the IOU genuine? **No, forged.**
2. Proofs: paper from 1961 (P8); witness dead before the date (P9); Lund's ledger shows Aster owed
   Lund, not the reverse (P10).
3. Who owed whom: **Aster owed Lund 18,400 BEF**; title never passed under the 1958 agreement.

Discussion question ("What should happen to the Star now?") is explicitly marked *unscored*.

## Collector ledger

7 → 0114 · 8 → 1961 · 9 → 0302 · 10 → 1840. Decoys listed in `case_data.COLLECTOR_LEDGER`.
`case_data.py` asserts no code collides with the Standard ledger.
