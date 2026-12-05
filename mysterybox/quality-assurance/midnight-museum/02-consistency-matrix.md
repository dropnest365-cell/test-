# Consistency Matrix: The Midnight Museum Mystery

Every key fact, and every document that states it. Each cell was read against the answer key.
Automated checks in `tools/validate.py` cover the starred (★) rows.

| Fact | Value | Stated in | Status |
|---|---|---|---|
| ★ Gala date | Saturday 17 Oct 2026 | Briefing, E1, E16, E19, timeline | Consistent |
| ★ Courier | Monday 19 Oct, 10:00 | Briefing, E2, timeline, E18 (completion 19 Oct) | Consistent |
| ★ Star weight | 41.30 ct = 8.26 g | Briefing, E5, E13, E17, E19 | Consistent |
| ★ Replica B | 42.25 ct = 8.45 g | E13, E5 (8.45 g) | Consistent |
| Alarm rule | > 0.50 g for 3 consecutive readings | E4; E5 notes "Deviation 1 of 3 / 2 of 3" | Consistent |
| ★ Swap | 23:42:17 lift, 23:42:19 set down | E5 | Consistent |
| ★ Lock window | Q3 23:41:30 → Q4 23:43:00 | E6 follow times (45/45/90 from 23:40:00), E7, E15 notes | Consistent |
| Manual cues | Q1 23:40:00, Q5 23:45:10 | E6, E7, E15; G7 CCTV dark 23:40:00–23:45:10 (E11) | Consistent |
| Q3 edit | 18:47:22 by SOKAFOR | E7; timeline "18:47" | Consistent |
| Marsh condition | Star stays lit | E16 (two emails), Marsh interview | Consistent; contradicts Okafor's claim (intended) |
| Kessler memo | D-12 feeds maglock + lid contact; cc Okafor & Hale | E3; Hale interview; E4 | Consistent |
| Checkpoint | 23:02 Okafor OUT, 23:05 Marsh IN, 23:27 Natarajan IN, 23:30 Marsh OUT, 23:31 Okafor IN, 23:53 Hale IN, 23:58 guests | E8, W2, E11, timeline | Consistent |
| Conservation Room | IN 23:28:40, OUT 23:56:10 | E9, E11 (23:28 / 23:56), Natarajan interview | Consistent |
| Security Office | Hale IN 23:37:12 / OUT 23:51:40; Iyer from 23:00:04 | E9, W1, Hale interview | Consistent |
| Radio | Hale BASE 23:41:52 & 23:44:08 | E10, W1, Hale interview, Collector P7 | Consistent |
| ★ Photos | camera +12 min; 0412 clock 11:35 at cam 23:47 | E12, W4 | Consistent |
| Toast | 23:38–23:47 | W5, Marsh interview ("from about 23:38"), photo 0415 = 23:39, 0418 = 23:42 | Consistent |
| Julian on terrace | ~23:35–~23:50 | W5, W4, his interview, photos 23:40 & 23:43 | Consistent |
| Touch-table counts | 3 at 22:00, 2 at 22:20; Okafor at table ~22:14 | E13, W3, E10 22:25:40 | Consistent |
| Guests | 42 invited; 2 left 22:40, 2 left 23:21; 38 at reveal | timeline, E9, E8, briefing | Consistent |
| Lockdown | 00:03; police 00:21; search 00:40–01:30 | Briefing, E10, E20, timeline | Consistent |
| Torn letter | Found 00:52 in booth bin; signed "Mum"; Tobias, 1958, Vestingstraat | E14, E20, E17 | Consistent |
| Notebook | Found 00:47 in tool bag | E15, E20 | Consistent |
| ★ Cipher | shift 3; plaintext names the Swan | E15, E6 (F14 Cygnus) | Consistent |
| Fixture 14 | spare, never used, lens tube removable, in booth | E6, E15, floor plan | Consistent |
| Okafor background | born in Antwerp; console sole account; booth key | Profile, E7, E9, E20 | Consistent |
| Provenance | cut 1958 by Tobias Lund; acquired 1961 by Cornelius Aster; Lund died 1979 | E17, E14, Collector C1–C6 | Consistent |
| Collector: IOU | dated Tue 12 May 1959; watermark 1 star 2 bars = 1961 | C1, C2 | Consistent |
| Collector: Maes | died Tue 3 Feb 1959; funeral Thu 12 Feb | C3 (paper Sat 7 Feb 1959) | Consistent (calendar-verified) |
| Collector: ledger | balance 18,400 owed by Aster | C4 | Consistent |
| Free sample | Mon 12 Oct 2026; clock 15 min slow; Odette 16:50–16:56 | Case Zero | Consistent |

## Issues found during writing and fixed

| # | Issue | Fix |
|---|---|---|
| 1 | Early draft had the reveal-guest count (38) not adding up with 40 invited | Invited set to 42; 4 recorded departures (E9) |
| 2 | Collector ledger originally treated an "offcut returned" as credit, which implied Aster owned the rough | Rough is Lund's own (C4); entry changed to a third payment; title passes only on full payment |
| 3 | Collector puzzle numbering put the in-case bonus puzzle last | Renumbered: P7 in-case; P8–P10 post-case |
| 4 | Worked example "9 March → 0903" collided with a Standard ledger decoy | Example changed to 21 March → 2103; automated collision check added |
| 5 | Hint said the hour hand was "just past XI" at 11:35 (it is between XI and XII) | Wording corrected |
| 6 | Load-cell log's date divider appeared after the first entries | Moved to the top of the log |
| 7 | Answer key quoted "110 m"; floor plan scale gives ≈ 120 m | All documents now say "over 100 m" |
