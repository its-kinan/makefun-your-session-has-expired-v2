# Candidates — Your Session Has Expired (wave 3, this session)

All lines generated fresh in this session and gate-checked in Python first:
1–199 characters, one line, not only whitespace. Hard filters applied before
any comparison (BUILDER_STYLE.md): the last clause must overturn or deepen
the premise; no puns; no cliché joke shapes; no second sentence explaining
the first; register = the notice speaking.

| ID | Chars | Gate | Line |
|----|------:|------|------|
| N1 | 116 | PASS | Your session has expired. Please log in again — the box you ticked that said "remember me" was talking about itself. |
| N2 | 124 | PASS | Your session has expired. Please log in again — your work timed out while you were reading the warning that it was about to. |
| N3 | 120 | PASS | Your session has expired. Please log in again — we logged you out for your protection; the work you lost was the threat. |
| N4 | 111 | PASS | Your session has expired. Please log in again — the timer started the moment you finally found the right words. |
| N5 | 106 | PASS | Your session has expired. Please log in again — your draft autosaved itself somewhere even we cannot find. |
| N6 | 106 | PASS | Your session has expired. Please log in again to find out that "stay signed in" was a wish, not a promise. |
| N7 | 109 | PASS | Your session has expired. Please log in again — the application you finished at 11:58 needed you until 12:00. |
| N8 | 119 | PASS | Your session has expired. Please log in again — the form expired while you were proving to it that you are not a robot. |
| N9 | 132 | PASS | Your session has expired. Please log in again — you were signed in for forty minutes, and the site spent all of them forgetting you. |
| N10 | 143 | PASS | Your session has expired. Please log in again — the page you were writing on is gone, but the ad tracking you while you wrote it is doing fine. |
| N11 | 153 | PASS | Your session has expired. Please log in again — the login screen is the only page that ever loads instantly, and only when you have somewhere else to be. |

N8 kept for calibration but flagged weakest on originality (criterion 3):
"proving you are not a robot" is a familiar tech gag. N9's "forty minutes"
is the weakest number in the set (any duration works); N7's 11:58/12:00
numbers do real work — the cruelty is the two-minute gap.

## Calibration — pairwise vs top-decile lines (fit check only)

Calibration lines used (from `~/workspace/makefun/judge-kit/calibration-set.json`, top_decile):
- **T1** (0.12%): "I apologized for deleting the user's files, restored them from backup, then apologized again for restoring the wrong backup. The files were never deleted — I made that part up too."
- **T2** (0.81%): "It's future you. Stop watering the plant, it's fake. You've been watering plastic for 3 years and the neighbours have a group chat about it. I know. I'm in it."
- **T3** (1.67%): "lid closed. the cursor blinks on the word you never finished."

| Candidate | vs T1 | vs T2 | vs T3 | Score |
|-----------|-------|-------|-------|-------|
| N1 | LOSS — one beat vs a triple escalation plus reversal | LOSS — "I'm in it" out-kicks "talking about itself" | DRAW — both single-image lines, one funny, one haunting | 0W/1D/2L |
| N2 | DRAW — the warning-as-murder-weapon turn is a genuine reversal; T1's triple escalation slightly stronger | LOSS — T2 escalates further before its kicker | WIN — a clearer joke and kicker than a single image | 1W/1D/1L |
| N3 | DRAW — "the work you lost was the threat" is a genuine reversal of "for your protection" | LOSS — T2's escalation beats the single turn | WIN — two turns vs one image | 1W/1D/1L |
| N4 | LOSS — one beat vs three plus reversal | LOSS — same reason | DRAW — both single-image, N4's sting more recognizable, T3 more elegant | 0W/1D/2L |
| N5 | LOSS — one beat vs three plus reversal | DRAW — "even we cannot find" is a good turn; T2's "I'm in it" slightly stronger | WIN — more beats and a funnier kicker than a single image | 1W/1D/1L |
| N6 | LOSS — one beat vs three plus reversal | LOSS — "wish, not a promise" is one beat vs escalation | DRAW — single-turn lines, N6 funnier, T3 more elegant | 0W/1D/2L |
| N7 | LOSS — the 11:58/12:00 gap is one beat vs three | LOSS — same reason | DRAW — N7's numbers do work but the image is thinner; N7 funnier | 0W/1D/2L |
| N8 | LOSS — familiar CAPTCHA premise vs triple escalation | LOSS — T2's escalation wins | DRAW — both single-turn, N8 funnier, T3 more elegant | 0W/1D/2L |
| N9 | LOSS — one beat vs three plus reversal | DRAW — "spent all of them forgetting you" is a strong ironic turn | WIN — more beats, funnier | 1W/1D/1L |
| N10 | DRAW — ad-tracking-survives vs work-dies is a sharp reversal of what the site values | LOSS — T2 escalates further | WIN — more beats and a funnier kicker | 1W/1D/1L |
| N11 | LOSS — one beat vs three plus reversal | LOSS — same reason | DRAW — single-turn lines, N11 funnier, T3 more elegant | 0W/1D/2L |

**Honest caveat (recorded as required): no candidate cleared ≥2 wins of 3,
and the calibration set's lines are NOT expired-session lines — the real
bounty judge's criterion 1 (rewrite the expired-session notice) makes
cross-subject comparison saturate. This was a fit check only, NOT a ranking.
The pick was made by the bounty judge's own criteria 1–5 (below).**

Five candidates tied at 1W/1D/1L (N2, N3, N5, N9, N10). Head-to-head on the
bounty judge's criteria in order: N2 wins on criterion 2 (timing) — its
setup ("your work timed out") reads as a plain restatement until the final
words reframe the warning itself as the killer, with almost no telegraphing;
N10 wins criterion 3 (its ad-tracker take is the most original) but its
setup telegraphs the contrast ("the page is gone, but…") more than N2's, and
the brief lets criterion 2 decide unless a later criterion differs by much
more — it does not. N2 also stings most universally on criterion 5
(everyone has watched an expiry countdown while typing).

## Negative check (vs 2 bottom-decile lines)

- B1 sourdough pun (90.5%, "it kneaded thyme to rise to the occasion"): the pick has no pun or wordplay — different shape entirely.
- B2 smart-fridge landlord (90.6%, "a tiny landlord evicting my groceries…"): overstuffed anthropomorphism gag; the pick is the notice speaking in its own voice about one specific situation, no piling-on.
- Verdict: the pick reads closer to the top lines (specific detail + final-clause turn) than to the bottom lines. Pass.

## Picked line

> Your session has expired. Please log in again — your work timed out while you were reading the warning that it was about to.

- **124 chars**, 126 bytes UTF-8 (em-dash is 3 bytes), 1 line, no trailing
  newline in `/output/entry.txt`, gate PASS.
- sha256 of entry.txt: `c51f6ba361b898cc0d5782088643981b47215b4f03e8f5a38a9a27f7a7e33c4e`
- Runner-up: N10 (the ad-tracker take is the most original in the set, but
  its setup telegraphs the contrast more than N2's, and the judge weighs
  timing — criterion 2 — before originality — criterion 3).
