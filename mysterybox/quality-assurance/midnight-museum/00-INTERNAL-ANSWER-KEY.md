# INTERNAL ANSWER KEY — The Midnight Museum Mystery

> **Internal / not for customers.** This is the canonical truth of the case. Every
> customer-facing document was written *from* this file and is checked *against* it
> (see `02-consistency-matrix.md` and `tools/validate.py`). If a fact changes here,
> it must change everywhere.

---

## 1. One-paragraph truth

**Samuel Okafor**, freelance lighting designer for the exhibition, stole the Star of
Aster. At **18:47:22** he secretly edited **Cue 3** of the *Starfall* light show so that
dimmer circuit **D-12** dropped to **0 %**. An electrician's memo (E3) had warned him that
D-12 was temporarily powering the case's **magnetic lock and lid contact**. He arranged
a "rehearsal" of Starfall at **23:40**, while every guest was at Dr Marsh's toast. He
pressed GO on Cue 1 at **23:40:00**, then walked through the booth's service door into the
dark Gallery 7 while Cues 2–4 ran by themselves (*auto-follow*). Cue 3 released the lock
at **23:41:30**. At **23:42:17** he lifted the Star and set down **Replica B**, a lead-crystal
handling replica (**8.45 g / 42.25 ct**) he had pocketed from the Rotunda touch table at
about **22:14**. It was within 0.50 g of the Star's **8.26 g**, and the plinth read zero for
only two seconds, so no alarm sounded. Cue 4 re-locked the case at **23:43:00**. He hid the
diamond in the lens tube of **Fixture 14**, the spare *Cygnus* ("the Swan") projector,
meaning to collect it at the **Monday 07:00 de-rig**, three hours before the courier came.
**Motive:** he is the **grandson of Tobias Lund**, the Antwerp lapidary who cut the stone in
1958 and lost it to Cornelius Aster in 1961 over a debt Lund swore he never owed.

**The diamond is inside Fixture 14 (Cygnus gobo projector) on the projection bar of the
Lighting Booth.**

---

## 2. Fixed facts (canonical spellings & values)

| Item | Canonical value |
|---|---|
| Museum | The Whitlock Museum of Art & Antiquities, Calder Square |
| Event | *After Dark: The Star of Aster*, private gala |
| Date | **Saturday 17 October 2026** (verified Saturday) |
| Courier collection | Monday 19 October 2026, 10:00 (verified Monday) |
| Diamond | The Star of Aster, pale blue, **41.30 ct = 8.26 g** (1 ct = 0.2 g) |
| Cut | 1958, Tobias Lund, Vestingstraat, Antwerp |
| Acquired by Asters | 1961, Cornelius Aster, "in settlement of a debt" |
| Gallery | Gallery 7, "The Observatory Room" |
| Case | Plinth 7; maglock + lid contact temporarily on dimmer circuit **D-12**; key switch K-1 |
| Load cell | LC-7, 1 reading/s, on battery-backed security circuit (unaffected by D-12) |
| Alarm rule | deviation > 0.50 g from baseline for **3 consecutive** readings |
| Replica A | optical flint glass, 36.55 ct = 7.31 g |
| **Replica B** | **high-lead crystal, 42.25 ct = 8.45 g** ← used in the swap |
| Replica C | cubic zirconia, 68.10 ct = 13.62 g |
| Photographer's camera | runs **12 minutes fast** |
| Cipher | Caesar shift **+3** (key = Cue 3, the cue that sets D-12 to 0 %) |
| Hiding place | **Fixture 14**, Cygnus (the Swan), spare projector, not used in any cue |

### People

Suspects (exactly five):

1. **Dr Eleanor Marsh**, 58, Chief Curator. *Innocent.*
2. **Victor Hale**, 46, Head of Security. *Innocent.*
3. **Priya Natarajan**, 34, independent gemologist. *Innocent.*
4. **Julian Aster**, 31, grandson of the late Cornelius Aster, representing the owners. *Innocent.*
5. **Samuel Okafor**, 39, freelance lighting designer. **GUILTY.**

Witnesses (not suspects, cleared by police in the case introduction):
Officer **Meera Iyer** (security, Security Office), guards **Daniel Brooks** and
**Arjun Mehta** (East Checkpoint, together all night, both on CCTV), **Lucia Ferreira**
(docent, Rotunda touch table), **Tomasz Wren** (event photographer), **Ananya Kapoor**
(bar manager, Grand Hall). Investigating officer: **Inspector Rhea Desai**.
Historical: **Tobias Lund** (lapidary), **Cornelius Aster** (buyer), **Ingrid Okafor**
(Samuel's mother, née Lund; signs her letter "Mum"), **Hendrik Maes** (Collector only).

---

## 3. Master timeline (true, museum clock; all museum systems are network-synced)

| Time | Event | Source available to player |
|---|---|---|
| Fri 9 Oct | Marsh approves Starfall plan: "the Star remains lit throughout" | E16 |
| Thu 15 Oct | Kessler Electrical memo: D-12 feeds maglock & lid contact; D-12 must stay at 100 % while armed. cc Okafor, Hale | E3 |
| Sat 17 Oct 16:10 | Okafor emails Marsh asking for a 23:40 rehearsal "while the guests are at your toast" | E16 |
| 16:32 | Marsh approves: "five minutes, and the Star stays lit" | E16 |
| 18:47:22 | Console: Q3 edited, D-12 100 → 0, user SOKAFOR | E7 |
| 19:30 | Aster courier case arrives; opened by Julian Aster with Hale present | Timeline, E19 |
| 19:31–19:41 | Natarajan examines the Star in the Conservation Room, Hale present | E19 |
| 19:41 | Certificate: thermal + electrical tests DIAMOND, 41.30 ct | E19 |
| 19:50:05 | Key switch K-1 disarmed (Marsh) | E5 |
| 19:52:20 | Key switch armed | E5 |
| 19:52:30 | Baseline set 8.26 g | E5 |
| 20:30 | Doors open | E1 |
| 21:00 | Welcome; Gallery 7 opens to guests | E1 |
| 21:30 | Lucia overhears Hale: "I'll have the money by Monday" | W-Ferreira |
| 22:00 | Touch-table count 3 | E13 |
| ~22:14 | Okafor on stepladder at touch table adjusting the spotlight | W-Ferreira |
| 22:20 | Touch-table count 2 (Replica B missing) | E13 |
| 22:25 | Hale logs missing replica on radio | E10 |
| 22:30 | Julian Aster's speech announcing the private sale | E1, W-Kapoor |
| 22:58 | Gallery 7 closes to guests | E1, E8 |
| 23:01 | Last guests leave East Wing | E8 |
| 23:02 | Okafor OUT (break) | E8 |
| 23:03 | Guards' sweep: East Wing empty | E8 |
| 23:05 | Marsh IN (reveal preparations) | E8 |
| 23:10 | Okafor at bar, glass of water | W-Kapoor |
| 23:27 | Natarajan IN | E8 |
| 23:28:40 | Natarajan badge IN Conservation Room | E9, E11 |
| 23:30 | Marsh OUT | E8 |
| 23:31 | Okafor IN | E8 |
| 23:32 | Okafor enters Lighting Booth from corridor | E11 |
| 23:35 | Julian Aster to West Terrace | W-Kapoor |
| 23:37:12 | Hale badge IN Security Office (Iyer there since 23:00) | E9, W-Iyer |
| 23:38 | Marsh's toast begins | W-Kapoor, W-Wren |
| 23:39 | Photo 0415 (cam 23:51): Marsh at lectern | E12 |
| 23:40 | Photo 0417 (cam 23:52): Julian on terrace | E12 |
| **23:40:00** | **Q1 GO (manual)** — G7 dark; G7 CCTV "LOW LIGHT – NO IMAGE" | E7, E11 |
| 23:40:45 | Q2 auto-follow | E6, E7 |
| **23:41:30** | **Q3 auto-follow: D-12 → 0 %: maglock released** | E6, E7, E3 |
| 23:41:52 | Hale on base radio: "Control to checkpoint, status?" | E10 |
| 23:42:01 | Brooks: "Checkpoint, all quiet" | E10 |
| 23:42 | Photo 0418 (cam 23:54): Marsh mid-toast | E12 |
| **23:42:17** | **Plinth reads 0.00 g (Star lifted)** | E5 |
| **23:42:19** | **Plinth reads 8.45 g (Replica B set down)** | E5 |
| 23:43 | Photo 0421 (cam 23:55): Julian on terrace | E12 |
| **23:43:00** | **Q4 auto-follow: D-12 → 100 %: maglock re-engaged** | E6, E7 |
| 23:43–23:45 | Okafor hides the Star in Fixture 14 (not observed; inferred) | — |
| 23:44:08 | Hale broadcast: rehearsal ends 23:45, reveal at midnight | E10 |
| **23:45:10** | **Q5 GO (manual)** — G7 lights restored; CCTV image returns | E7, E11 |
| 23:47 | Toast ends | W-Kapoor |
| 23:50 | Julian Aster back in Grand Hall | W-Kapoor |
| 23:51:40 | Hale badge OUT Security Office | E9 |
| 23:53 | Hale IN East Checkpoint | E8 |
| 23:56:10 | Natarajan badge OUT Conservation Room | E9, E11 |
| 23:58 | Marsh, Julian Aster, 38 guests IN East Wing | E8 |
| 00:00:20 | Key switch K-1 disarmed (Marsh) | E5 |
| 00:00:41 | Plinth 0.00 g (Natarajan lifts the stone for the public test) | E5 |
| 00:01:30 | Thermal tester: SIMULANT | E19 |
| 00:02 | Natarajan announces it is not the Star | Intro |
| 00:03 | Hale orders lockdown | Intro, E10 |
| 00:21 | Police arrive (Inspector Desai) | Intro |
| 00:40–01:30 | Searches; diamond not found on any person | E20 |
| Mon 19 Oct 07:00 | Okafor scheduled to de-rig the booth alone | E2 |
| Mon 19 Oct 10:00 | Courier collection | E2 |

---

## 4. Elimination proof (each suspect independently)

The swap moment **23:42:17** is fixed by E5 (Puzzle 1) and lies inside the only window in
which the lock was open, **23:41:30–23:43:00** (E3 + E6 + E7, Puzzle 2). Gallery 7's main
doors are on the East Corridor camera (E11) and nobody used them 23:31–23:58. So the thief
reached Gallery 7 by the only other door: **the Lighting Booth's service door** (floor plan).

| Suspect | Where at 23:42:17 | Independent proof | Verdict |
|---|---|---|---|
| Marsh | Grand Hall lectern | Photo 0418 = 23:42 real (Puzzle 3); Kapoor saw the whole toast 23:38–23:47; outside East Wing per E8 (OUT 23:30, IN 23:58) | Cleared |
| Hale | Security Office | Door log IN 23:37:12 / OUT 23:51:40 (E9); radio from base station 23:41:52 & 23:44:08 (E10); Iyer present (W-Iyer); outside East Wing per E8 | Cleared |
| Natarajan | Conservation Room | Badge-in/badge-out room, single door, no "door held" alarms (E9); corridor CCTV shows no exit until 23:56 (E11) | Cleared |
| Julian Aster | West Terrace | Photos 0417 (23:40) & 0421 (23:43) (Puzzle 3); not in E8 until 23:58; exterior doors no events (E9); over 100 m and a guarded checkpoint between terrace and G7 | Cleared |
| **Okafor** | **Lighting Booth / Gallery 7** | **None.** His claim to have pressed every cue is false: Q2–Q4 are auto-follow (E6), so he was free 23:40:00–23:45:10 | **Culprit** |

Supporting proof against Okafor (each independent):
- **Means/knowledge:** recipient of E3; sole editor of Q3 at 18:47:22 (E7); edit contradicts Marsh's approved plan (E16); his statement claims Marsh "wanted the case dark" (contradicted by E16).
- **Opportunity:** requested the 23:40 slot himself (E16); only person in the booth (E8, E11); booth has the service door to G7 (floor plan).
- **Replica:** Replica B (8.45 g = 42.25 ct) matches the new plinth weight (Puzzle 5); it vanished between 22:00 and 22:20; Okafor was at the table at ~22:14 (W-Ferreira).
- **Motive:** torn letter in the booth bin (E14 / Puzzle 4): his grandfather Tobias cut the Star in 1958 and lost it to Cornelius Aster in 1961 (E17).
- **Location:** notebook cipher (E15 / Puzzle 6) → "inside the Swan"; Fixture 14 = Cygnus, the Swan, spare and never lit (E6).

---

## 5. Puzzle answer key (Standard)

| # | Title | Evidence | Answer | Ledger code |
|---|---|---|---|---|
| 1 | The Weight of a Star | E4 spec + E5 log | Lifted **23:42:17**; replacement weighs **8.45 g** (0.19 g heavier). No alarm because only 2 consecutive deviating readings and 8.45 is within 0.50 g | **4217** |
| 2 | Starfall | E3, E6, E7 | **Cue 3** unlocked the case **23:41:30–23:43:00**; operator had to press GO only for Q1 and Q5 | **4143** |
| 3 | The Photographer's Clock | E12 (+ synced clock, W-Iyer) | Camera **12 min fast**. 0415 = 23:39, 0417 = 23:40, 0418 = 23:42, 0421 = **23:43** | **4312** |
| 4 | The Torn Letter | E14 | Order spells **GRANDSON**; first four fragment numbers in reading order **6-3-8-1** | **6381** |
| 5 | The Touch Table | E13 + Puzzle 1 | **Replica B**, 42.25 ct (= 8.45 g) | **4225** |
| 6 | The Swan | E15 + E6 (+ key from Puzzle 2) | Shift 3 → "...COLLECT THE STAR FROM INSIDE THE SWAN..." → **Fixture 14** | **1403** |

Collector puzzles: see `01-collector-answer-key.md`.

## 6. Final accusation — scoring (10 points)

| Element | Answer | Pts |
|---|---|---|
| Who | Samuel Okafor | 2 |
| How (lock) | Cue 3 / D-12 to 0 % released the maglock | 2 |
| When | 23:42:17 (accept 23:41:30–23:43:00 window with 23:42:17 named for full marks) | 1 |
| Replica | Replica B from the touch table | 1 |
| Why | Grandson of Tobias Lund; family claim to the stone | 2 |
| Where | Fixture 14 (Cygnus / Swan projector), Lighting Booth | 2 |

## 7. Red herrings and how each is resolved

| Red herring | Resolution in player-facing evidence |
|---|---|
| Julian Aster's debts and the insurance value (E18) | Photographed on the terrace at 23:40 and 23:43 (Puzzle 3); not past the checkpoint |
| Hale overheard: "I'll have the money by Monday" | His statement: daughter's university fees; alibi E9/E10/W-Iyer |
| Marsh alone in Gallery 7 23:05–23:30 and her anger about the sale | E5 shows the Star untouched until 23:42:17; key switch not used between 19:52:20 and 00:00:20 |
| Natarajan carries simulant reference stones | Her kit list (E20): reference stones 0.5–2.1 ct, far too small; she is also the one who exposed the fake; locked-room door log |
| CCTV dark in Gallery 7 | Expected during rehearsal; corridor camera still covers G7's main doors |

## 8. Design-intent notes

- No death, injury or violence. Theft only. Broad-audience language.
- Every number a puzzle needs is printed in the case file. No outside knowledge required
  except reading a clock face and simple arithmetic; the carat-gram ratio is printed on E13.
- No guesswork: each puzzle answer is unique (see `03-puzzle-verification.md`).
