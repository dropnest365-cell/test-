"""Canonical data for The Midnight Museum Mystery.

Everything a puzzle depends on is defined (or derived) here, and every derived value is
asserted, so the build fails if the case stops being consistent. Templates read from
`CASE`; `tools/validate.py` re-checks the rendered PDFs against the same values.
"""
from datetime import date, datetime, timedelta

# --------------------------------------------------------------------------- basics
GALA_DATE = date(2026, 10, 17)
COURIER_DATE = date(2026, 10, 19)
assert GALA_DATE.strftime("%A") == "Saturday"
assert COURIER_DATE.strftime("%A") == "Monday"

CT_TO_G = 0.2
STAR_CT = 41.30
STAR_G = round(STAR_CT * CT_TO_G, 2)
assert STAR_G == 8.26

REPLICAS = [  # letter, material, carats
    ("A", "Optical flint glass", 36.55),
    ("B", "High-lead crystal", 42.25),
    ("C", "Cubic zirconia", 68.10),
]
REPLICA_G = {k: round(ct * CT_TO_G, 2) for k, _, ct in REPLICAS}
assert REPLICA_G == {"A": 7.31, "B": 8.45, "C": 13.62}
ALARM_TOLERANCE_G = 0.50
ALARM_CONSECUTIVE = 3
# Only replica B passes the weight rule -> it is the only one that could be used.
assert [k for k, g in REPLICA_G.items() if abs(g - STAR_G) <= ALARM_TOLERANCE_G] == ["B"]


def t(s):
    return datetime.strptime(s, "%H:%M:%S")


# ----------------------------------------------------------------- load cell log (E5)
LOADCELL_LOG = [
    ("19:50:05", "KEYSWITCH", "K-1 turned: DISARMED", ""),
    ("19:51:02", "READING", "8.26 g", ""),
    ("19:52:20", "KEYSWITCH", "K-1 turned: ARMED", ""),
    ("19:52:30", "BASELINE", "8.26 g", "Baseline stored"),
    ("20:00:00", "HEARTBEAT", "8.26 g", ""),
    ("21:00:00", "HEARTBEAT", "8.26 g", ""),
    ("21:47:03", "READING", "8.27 g", "Within tolerance"),
    ("21:47:04", "READING", "8.26 g", ""),
    ("22:00:00", "HEARTBEAT", "8.26 g", ""),
    ("23:00:00", "HEARTBEAT", "8.26 g", ""),
    ("23:10:00", "HEARTBEAT", "8.26 g", ""),
    ("23:20:00", "HEARTBEAT", "8.26 g", ""),
    ("23:30:00", "HEARTBEAT", "8.26 g", ""),
    ("23:40:00", "HEARTBEAT", "8.26 g", ""),
    ("23:42:17", "READING", "0.00 g", "Deviation 1 of 3"),
    ("23:42:18", "READING", "0.00 g", "Deviation 2 of 3"),
    ("23:42:19", "READING", "8.45 g", "Deviation cleared (within 0.50 g)"),
    ("23:50:00", "HEARTBEAT", "8.45 g", ""),
    ("00:00:00", "HEARTBEAT", "8.45 g", ""),
    ("00:00:20", "KEYSWITCH", "K-1 turned: DISARMED", "Alarm disabled"),
    ("00:00:41", "READING", "0.00 g", "Disarmed: not monitored"),
]
# The swap: two zero readings (< 3 needed for an alarm) then a value within tolerance.
_zeros = [r for r in LOADCELL_LOG if r[2] == "0.00 g" and r[0].startswith("23:")]
assert len(_zeros) == 2 < ALARM_CONSECUTIVE
SWAP_TIME = _zeros[0][0]
assert SWAP_TIME == "23:42:17"

# ----------------------------------------------------------------- Starfall cues (E6/E7)
CUES = [  # number, trigger, follow (seconds after previous cue), description, D-12 level
    (1, "GO (manual)", None, "Blackout: house lights and wall washes to 0 %. Dome star field on.", 100),
    (2, "Follow", 45, "Meteor sweep: Fixtures 3-8 chase across the dome.", 100),
    (3, "Follow", 45, "Deep night: star field to 40 %. D-12 (case downlight) to 0 %.", 0),
    (4, "Follow", 90, "First light: D-12 to 100 %. Wall washes to 30 %.", 100),
    (5, "GO (manual)", None, "Restore: house lights to full.", 100),
]
Q1 = t("23:40:00")
Q5 = t("23:45:10")
cue_times = {1: Q1}
for n, trig, follow, _, _ in CUES[1:]:
    if trig == "Follow":
        cue_times[n] = cue_times[n - 1] + timedelta(seconds=follow)
cue_times[5] = Q5
CUE_TIMES = {n: v.strftime("%H:%M:%S") for n, v in cue_times.items()}
assert CUE_TIMES == {1: "23:40:00", 2: "23:40:45", 3: "23:41:30", 4: "23:43:00", 5: "23:45:10"}
UNLOCK_START, UNLOCK_END = CUE_TIMES[3], CUE_TIMES[4]
assert t(UNLOCK_START) < t(SWAP_TIME) < t(UNLOCK_END)
MANUAL_CUES = [c[0] for c in CUES if c[1].startswith("GO")]
assert MANUAL_CUES == [1, 5]
DARK_CUE = [c[0] for c in CUES if c[4] == 0]
assert DARK_CUE == [3]

FIXTURES = [  # number, type, use / constellation, notes
    (1, "Profile spot", "Case downlight (on D-12)", "Patched to D-12"),
    (2, "Wash", "Wall washes, north", ""),
    (3, "Moving spot", "Meteor sweep", ""),
    (4, "Moving spot", "Meteor sweep", ""),
    (5, "Moving spot", "Meteor sweep", ""),
    (6, "Moving spot", "Meteor sweep", ""),
    (7, "Moving spot", "Meteor sweep", ""),
    (8, "Moving spot", "Meteor sweep", ""),
    (9, "Gobo projector", "Orion (the Hunter)", "Star field"),
    (10, "Gobo projector", "Lyra (the Lyre)", "Star field"),
    (11, "Gobo projector", "Aquila (the Eagle)", "Star field"),
    (12, "Gobo projector", "Pegasus (the Winged Horse)", "Star field"),
    (13, "Gobo projector", "Cassiopeia (the Queen)", "Star field"),
    (14, "Gobo projector", "Cygnus (the Swan)", "SPARE: not used in any cue. Lamp off all evening."),
]
SWAN_FIXTURE = [f[0] for f in FIXTURES if "Swan" in f[2]]
assert SWAN_FIXTURE == [14]

# ----------------------------------------------------------------- cipher (E15)
CIPHER_SHIFT = DARK_CUE[0]  # the key is the cue that sets D-12 to 0 %
PLAINTEXT = "MONDAY SEVEN AM. COLLECT THE STAR FROM INSIDE THE SWAN BEFORE THE COURIER COMES."


def caesar(s, k):
    return "".join(chr((ord(c) - 65 + k) % 26 + 65) if c.isalpha() else c for c in s)


CIPHERTEXT = caesar(PLAINTEXT, CIPHER_SHIFT)
assert caesar(CIPHERTEXT, -CIPHER_SHIFT) == PLAINTEXT
# No other shift produces English containing "SWAN" (uniqueness of the key).
assert [k for k in range(26) if "SWAN" in caesar(CIPHERTEXT, -k)] == [3]

# ----------------------------------------------------------------- photographs (E12)
CAMERA_OFFSET_MIN = 12  # camera runs fast
PHOTOS = [  # frame, camera time, description shown to player, real time (derived)
    ("0407", "23:43", "Grand Hall. Guests gathering at the bar."),
    ("0412", "23:47", "The Grand Hall clock (close-up)."),
    ("0415", "23:51", "Dr Marsh at the lectern, raising her glass."),
    ("0417", "23:52", "West Terrace. Julian Aster on the phone at the balustrade."),
    ("0418", "23:54", "Grand Hall from the terrace doorway. Dr Marsh mid-toast."),
    ("0421", "23:55", "West Terrace. Julian Aster, still on the phone."),
]
CLOCK_IN_PHOTO = "23:35"  # the Grand Hall clock face in frame 0412 reads 11:35


def real(cam):
    return (datetime.strptime(cam, "%H:%M") - timedelta(minutes=CAMERA_OFFSET_MIN)).strftime("%H:%M")


assert real("23:47") == CLOCK_IN_PHOTO
PHOTO_REAL = {f: real(c) for f, c, _ in PHOTOS}
assert PHOTO_REAL["0417"] == "23:40" and PHOTO_REAL["0421"] == "23:43"
assert PHOTO_REAL["0418"] == "23:42"  # Marsh mid-toast at the swap minute

# ----------------------------------------------------------------- torn letter (E14)
LETTER = (
    "16 August 2026\n\n"
    "Dear Samuel,\n\n"
    "Your aunt tells me you have taken the lighting job at the Whitlock, for the Aster "
    "exhibition. I know why you wanted it. Please hear me out before you do anything foolish.\n\n"
    "Your grandfather Tobias cut that stone with his own hands in 1958, in the little workshop "
    "on the Vestingstraat. He called it his star. When Cornelius Aster took it from him in "
    "1961, waving a paper debt your grandfather swore he never signed, something in him went "
    "quiet for the rest of his life.\n\n"
    "I still have his letters. Some days I still have his anger too. But a stone is not a "
    "grandfather, and it will not bring him back. Whatever you are planning, it is not justice "
    "if it costs you everything.\n\n"
    "Come home for Christmas. Let the Asters keep their diamond.\n\n"
    "With all my love,\nMum"
)
FRAGMENT_LETTERS = "GRANDSON"
FRAGMENT_NUMBERS_IN_ORDER = [6, 3, 8, 1, 5, 2, 7, 4]


def _split_letter(text, n):
    """Split into n pieces, each cut placed inside a word so pieces interlock uniquely."""
    cuts, L = [], len(text)
    for i in range(1, n):
        pos = round(L * i / n)
        while not (text[pos - 1].isalpha() and text[pos].isalpha()):
            pos += 1
        cuts.append(pos + 1)  # cut after at least one letter of the word
    bounds = [0] + cuts + [L]
    return [text[bounds[i]:bounds[i + 1]] for i in range(n)]


FRAGMENTS_IN_ORDER = _split_letter(LETTER, 8)
assert "".join(FRAGMENTS_IN_ORDER) == LETTER
# every cut falls mid-word, so each join is a word broken in two
for a, b in zip(FRAGMENTS_IN_ORDER, FRAGMENTS_IN_ORDER[1:]):
    assert a[-1].isalpha() and b[0].isalpha(), (a[-10:], b[:10])
FRAGMENTS = sorted(
    [{"num": num, "letter": FRAGMENT_LETTERS[i], "text": FRAGMENTS_IN_ORDER[i]}
     for i, num in enumerate(FRAGMENT_NUMBERS_IN_ORDER)],
    key=lambda f: f["num"],
)
LETTER_CODE = "".join(str(n) for n in FRAGMENT_NUMBERS_IN_ORDER[:4])
assert LETTER_CODE == "6381"

# ----------------------------------------------------------------- ledger (answer check)
ANSWERS = {
    1: SWAP_TIME[3:5] + SWAP_TIME[6:8],                # 4217
    2: UNLOCK_START[3:5] + UNLOCK_END[3:5],             # 4143
    3: PHOTO_REAL["0421"][3:5] + f"{CAMERA_OFFSET_MIN:02d}",  # 4312
    4: LETTER_CODE,                                     # 6381
    5: f"{REPLICAS[1][2]:.2f}".replace(".", ""),       # 4225
    6: f"{SWAN_FIXTURE[0]:02d}{CIPHER_SHIFT:02d}",      # 1403
}
assert ANSWERS == {1: "4217", 2: "4143", 3: "4312", 4: "6381", 5: "4225", 6: "1403"}

LEDGER = {
    # correct answers
    "4217": "CONFIRMED. Puzzle 1 is solved. You have the exact second the Star left its plinth. Write it on your worksheet; Puzzles 2 and 5 depend on it.",
    "4143": "CONFIRMED. Puzzle 2 is solved. You know when the case was unlocked, and how few cues needed a human hand.",
    "4312": "CONFIRMED. Puzzle 3 is solved. Correct every photograph by the same amount and see who the camera really saw.",
    "6381": "CONFIRMED. Puzzle 4 is solved. Read the letter again, slowly. Who is Samuel's grandfather, and what did he make?",
    "4225": "CONFIRMED. Puzzle 5 is solved. You know which replica sits on the plinth. Who was near the touch table when it vanished?",
    "1403": "CONFIRMED. Puzzle 6 is solved. You know where the Star is sleeping. Complete your accusation.",
    # decoys with targeted nudges
    "4219": "NOT QUITE. That is the moment the new weight settled. When did the plinth first read zero?",
    "4218": "NOT QUITE. That is the second zero reading. When did the first one appear?",
    "4000": "NOT QUITE. Heartbeats only confirm the weight at that moment. Look for a change between heartbeats.",
    "0041": "NOT QUITE. At midnight the case was disarmed and the stone lifted in front of the guests. Look earlier.",
    "4043": "NOT QUITE. Cue 1 darkens the room but leaves D-12 at 100 %. Which cue sets D-12 to 0 %?",
    "4145": "NOT QUITE. Cue 5 is the end of the show. Which cue returns D-12 to 100 %?",
    "4041": "NOT QUITE. Check the follow times. Each follow cue starts after the previous cue, not after Cue 1.",
    "4345": "NOT QUITE. The case was locked again before the show ended. Check Cue 4.",
    "5512": "NOT QUITE. That is the camera's time. Subtract the error to get the real time.",
    "4712": "NOT QUITE. Use frame 0421, the second photograph of Julian Aster.",
    "4012": "NOT QUITE. That is the first terrace photograph. Use frame 0421.",
    "4324": "NOT QUITE. The clock face shows the hour hand just past 11. Read the minute hand carefully.",
    "1381": "NOT QUITE. Put the fragments in the order the sentences run; words broken at the tears must join.",
    "8136": "NOT QUITE. You may have the letter backwards. The date comes first.",
    "3655": "NOT QUITE. Replica A weighs 7.31 g: too light. The alarm would have sounded.",
    "6810": "NOT QUITE. Replica C weighs 13.62 g: far too heavy. The alarm would have sounded.",
    "4130": "NOT QUITE. 41.30 ct is the Star itself. Which replica matches the new weight?",
    "0845": "NOT QUITE. Right weight, wrong unit. Convert grams to carats and enter the carats.",
    "1303": "NOT QUITE. Fixture 13 is the Queen. Who is the Swan?",
    "1003": "NOT QUITE. Fixture 10 is the Lyre. Who is the Swan?",
    "0903": "NOT QUITE. Fixture 9 is the Hunter. Who is the Swan?",
    "1401": "NOT QUITE. Right fixture. Now add the shift you used to decode the note.",
}
for k, v in ANSWERS.items():
    assert v in LEDGER and LEDGER[v].startswith("CONFIRMED"), k
assert len(LEDGER) == len(set(LEDGER))
LEDGER_SORTED = sorted(LEDGER.items())

# ----------------------------------------------------------------- Collector puzzles
WATERMARK_RULE = (1950, 1, 5)  # base, per star, per bar


def watermark_year(stars, bars):
    return WATERMARK_RULE[0] + stars * WATERMARK_RULE[1] + bars * WATERMARK_RULE[2]


assert watermark_year(1, 2) == 1961   # the IOU
assert watermark_year(3, 1) == 1958   # genuine 1958 letterhead
IOU_DATE = date(1959, 5, 12)
assert IOU_DATE.strftime("%A") == "Tuesday"
NEWSPAPER_DATE = date(1959, 2, 7)
assert NEWSPAPER_DATE.strftime("%A") == "Saturday"
MAES_DEATH = NEWSPAPER_DATE - timedelta(days=(NEWSPAPER_DATE.weekday() - 1) % 7 or 7)
assert MAES_DEATH == date(1959, 2, 3) and MAES_DEATH.strftime("%A") == "Tuesday"
assert MAES_DEATH < IOU_DATE

LUND_LEDGER = [  # date, description, amount (+ = Aster owes more)
    ("10 May 1958", "Agreed price: the stone to be cut from my rough no. 58/114, sold to Mr C. Aster", 64000),
    ("2 June 1958", "Deposit received from Mr C. Aster", -20000),
    ("1 Dec. 1958", "Second payment received from Mr C. Aster", -15000),
    ("14 Jan. 1959", "Additional work: re-polish of girdle at client's request", 4400),
    ("20 Mar. 1959", "Third payment received from Mr C. Aster", -15000),
]
LUND_BALANCE = sum(a for *_, a in LUND_LEDGER)
assert LUND_BALANCE == 18400

SEQUENCE = [  # letter, event, time
    ("S", "Cue 1 is started by hand. Gallery 7 goes dark.", "23:40:00"),
    ("T", "Cue 2 fires: meteors sweep the dome.", "23:40:45"),
    ("A", "Cue 3 fires: the case downlight goes out.", "23:41:30"),
    ("R", "Victor Hale radios the East Checkpoint.", "23:41:52"),
    ("L", "Daniel Brooks replies: all quiet.", "23:42:01"),
    ("I", "The plinth reads 0.00 g.", "23:42:17"),
    ("G", "The plinth reads 8.45 g.", "23:42:19"),
    ("H", "Cue 4 fires: the case downlight returns.", "23:43:00"),
    ("T", "Victor Hale broadcasts to all staff.", "23:44:08"),
]
assert [s[2] for s in SEQUENCE] == sorted(s[2] for s in SEQUENCE)
assert "".join(s[0] for s in SEQUENCE) == "STARLIGHT"
SEQ_CODE = f"{sum(ord(c) - 64 for c in 'STARLIGHT'):04d}"
assert SEQ_CODE == "0114"
SEQ_SHUFFLE = [6, 2, 8, 0, 4, 7, 1, 5, 3]  # presentation order (indices into SEQUENCE)
assert sorted(SEQ_SHUFFLE) == list(range(9))
SEQ_CARDS = [dict(card=i + 1, letter=SEQUENCE[j][0], text=SEQUENCE[j][1]) for i, j in enumerate(SEQ_SHUFFLE)]

COLLECTOR_ANSWERS = {7: SEQ_CODE, 8: "1961", 9: f"{MAES_DEATH.day:02d}{MAES_DEATH.month:02d}", 10: str(LUND_BALANCE)[:4]}
assert COLLECTOR_ANSWERS == {7: "0114", 8: "1961", 9: "0302", 10: "1840"}
COLLECTOR_LEDGER = {
    "0114": "CONFIRMED. Puzzle 7 is solved. Ninety seconds, nine events, one word.",
    "1961": "CONFIRMED. Puzzle 8 is solved. The paper is younger than the date written on it.",
    "0302": "CONFIRMED. Puzzle 9 is solved. The witness had died before the day he supposedly signed.",
    "1840": "CONFIRMED. Puzzle 10 is solved. Now you know who really owed whom.",
    "0111": "NOT QUITE. Check where the two radio messages fall between the cues.",
    "0113": "NOT QUITE. Check your letter values: A=1, B=2 ... Z=26.",
    "1959": "NOT QUITE. That is the date written on the IOU. What year was the paper made?",
    "1963": "NOT QUITE. Count the bars again. Each bar is worth five years.",
    "1958": "NOT QUITE. That is the year of the genuine Lund letter. Now read the IOU's watermark.",
    "1202": "NOT QUITE. That is the funeral. When did Hendrik Maes die?",
    "0702": "NOT QUITE. That is the date of the newspaper. When did Hendrik Maes die?",
    "1002": "NOT QUITE. 10 February is after the newspaper was printed. Count backwards.",
    "2500": "NOT QUITE. That is the amount the IOU claims. What does Lund's own ledger say?",
    "4840": "NOT QUITE. A payment was added instead of subtracted.",
    "1400": "NOT QUITE. Don't forget the extra work Mr Aster asked for.",
}
for v in COLLECTOR_ANSWERS.values():
    assert COLLECTOR_LEDGER[v].startswith("CONFIRMED")
assert not set(COLLECTOR_LEDGER) & set(LEDGER), "Collector codes must not collide with Standard"
COLLECTOR_LEDGER_SORTED = sorted(COLLECTOR_LEDGER.items())

CASE = {k: v for k, v in globals().items() if k.isupper()}
CASE["caesar"] = caesar
