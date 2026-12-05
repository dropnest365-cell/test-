# Independent Play-Test Protocol

Automated checks prove the case is *consistent*. Only people prove it is *fun and fair*.
Run this before selling, at zero cost: friends, family, a college puzzle club, an online board-game group.

## Recruit
- 5+ groups (mix of solo, pairs, groups of 4–6), at least two who rarely play puzzles.
- None may have seen the files or this repository.
- Mix print and Screen editions; at least one group on phones only.

## Run
1. Give them only the `standard/` folder contents (Start Here, Case File, Solution Guide).
2. Observe silently, or ask them to self-record. Note the clock time at: start, each ledger CONFIRMED, accusation signed.
3. Do not help. If they ask, tell them to use the hints in the Solution Guide and note which hint.

## Record (one row per group)

| Group | Size | Format | Total time | Hints used (puzzle/tier) | Ledger misses (codes tried) | Culprit correct? | Score /10 | Fun 1–5 | Fairness 1–5 | Confusions (verbatim) |
|---|---|---|---|---|---|---|---|---|---|---|

## Pass criteria
- Median total time 45–75 minutes.
- ≥ 80 % name Samuel Okafor with at least two supporting exhibits.
- No puzzle needs a tier-3 hint in more than 40 % of groups.
- No group reports a genuine contradiction. (If one does: fix in the answer key first, then `case_data.py`, then templates; rebuild; re-validate; re-test with a new group.)
- Average fairness ≥ 4.

## After the test
- Log every confusion in `midnight-museum/05-playtest-log.md` with the decision taken.
- If a ledger miss recurs with the same wrong code, add it as a NOT QUITE decoy with a nudge.
- Bump `VERSION` in `tools/build.py` for any customer-visible change.
