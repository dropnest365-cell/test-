# Puzzle Verification: each puzzle checked independently

For each puzzle: the data the player has, the derivation, and why no other answer fits.
Derivations are asserted in `case_data.py` and re-derived separately in `tools/validate.py`.

## P1 · The Weight of a Star → 23:42:17 · 8.45 g · code 4217
- **Data:** E5 logs changes only; E4 alarm rule (> 0.50 g for 3 consecutive readings).
- **Derivation:** After the 19:52:30 baseline, the first non-8.26 reading other than the 21:47:03 wobble (8.27, within tolerance, back at 21:47:04) is 0.00 g at 23:42:17.
- **Uniqueness:** Only two zero readings exist before midnight; the first is the lift. The 00:00:41 zero follows a logged DISARM and is the public test. 23:42:19 is the set-down (ledger nudges both slips).
- **No-alarm reasoning:** 2 deviating readings < 3; |8.45 − 8.26| = 0.19 ≤ 0.50.

## P2 · Starfall → Cue 3 · 23:41:30–23:43:00 · code 4143
- **Data:** E3 (D-12 at 0 % releases lock), E6 (follow times 0:45, 0:45, 1:30; only Q3 has D-12 0 %), E7 (execution times).
- **Derivation:** Q1 23:40:00 → Q2 +45 s 23:40:45 → Q3 +45 s 23:41:30 → Q4 +90 s 23:43:00. Q4 sets D-12 back to 100 %.
- **Uniqueness:** Only one cue in E6 sets D-12 to 0 %. Window contains P1's time (cross-check). Manual cues: exactly Q1 and Q5 (Trigger column), so Okafor's "I ran every cue myself" is false.

## P3 · The Photographer's Clock → +12 min · 0421 = 23:43 · code 4312
- **Data:** E12 frame 0412 shows the hall clock at 11:35 with camera time 23:47; W1 says museum clocks are correct; W4 says the camera is "out by some minutes".
- **Derivation:** 23:47 − 23:35 = 12 min fast. Real: 0407 23:31, 0412 23:35, 0415 23:39, 0417 23:40, 0418 23:42, 0421 23:43.
- **Uniqueness:** The clock face is unambiguous (minute hand on VII = 35; hour hand between XI and XII). 23:35 rather than 11:35 am because it is night. Verified visually at 200 dpi.
- **Consequence:** Aster on the terrace at 23:40 and 23:43; Marsh at the lectern at 23:42.

## P4 · The Torn Letter → GRANDSON · code 6381
- **Data:** 8 fragments (numbers shuffled 1–8), each torn mid-word (asserted), corner letters.
- **Derivation:** Fragment 6 is the only one starting with the date. Each tear splits a word so each join is forced: "fo|r", "fooli|sh", "on th|e", "a pa|per", "li|fe", "grandf|ather", "yo|u". Order 6-3-8-1-5-2-7-4 → letters G-R-A-N-D-S-O-N.
- **Uniqueness:** Checked by reading every pairing: only one completion of each broken word also continues the sentence grammatically (e.g. "a pa|r the Aster" forms a word but not a sentence). The corner letters spelling a real word is a second, independent confirmation.
- **Meaning:** Letter from "Mum" to Samuel; "your grandfather Tobias cut that stone… 1958… Vestingstraat" + E17 (Tobias Lund, 1958, Vestingstraat) ⇒ Okafor is Lund's grandson.

## P5 · The Touch Table → Replica B · code 4225
- **Data:** E13 carats and 1 ct = 0.2 g; P1 new weight 8.45 g.
- **Derivation:** A 7.31 g (−0.95), B 8.45 g (+0.19), C 13.62 g (+5.36). Only B ≤ 0.50 g and equals 8.45 g.
- **Uniqueness:** Exact match; the other two would trip the alarm.

## P6 · The Swan → Fixture 14 · shift 3 · code 1403
- **Data:** E15 cipher + "key = the cue that puts out the Star"; P2: that is Cue 3; E6 fixture schedule.
- **Derivation:** Shift back 3 → "MONDAY SEVEN AM. COLLECT THE STAR FROM INSIDE THE SWAN BEFORE THE COURIER COMES." Swan = Cygnus = F14.
- **Uniqueness:** Asserted: of all 26 shifts only 3 yields "SWAN". Only one fixture is the Swan.

## Collector P7 · Ninety Seconds → STARLIGHT · code 0114
All nine times are printed (E5, E6/E7, E10); they are all distinct, so the order is unique. Letter-sum 114.

## Collector P8 · The Watermark → 1961 · code 1961
Rule printed (C2) with two worked examples; self-check on C4 (3 stars 1 bar = 1958). IOU: 1 star 2 bars = 1961. Unique by arithmetic.

## Collector P9 · The Dead Witness → 3 Feb 1959 · code 0302
Newspaper Saturday 7 Feb 1959 (real weekday verified); "Tuesday last" = 3 Feb; calendar strip printed (1 Feb 1959 = Sunday, verified). Funeral Thursday 12 Feb verified.

## Collector P10 · The Ledger → 18,400 · code 1840
64,000 − 20,000 − 15,000 + 4,400 − 15,000 = 18,400. Each line labelled "owed" or "paid".

## Final deduction
Elimination table in `00-INTERNAL-ANSWER-KEY.md` §4. Exactly one suspect has no independent proof
of location at 23:42:17, and every element of the accusation (who, how, when, replica, why, where)
is supported by at least two independent exhibits.
