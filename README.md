# makefun-pitch-jam

[![make.fun · u-stephenc98-the-hundred-play-pitch-jam-03cea4bd](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/rengorengoku-a11y/makefun-pitch-jam/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/rengorengoku-a11y/makefun-pitch-jam/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

Entry for make.fun's "The Hundred-Play Pitch Jam": a deterministic Python program that writes one original four-line game pitch — *Past Me, Security Guard*, a one-screen burglary game patrolled by ghosts of your own previous attempts — to `/output/entry.txt`.

## Why this pitch

The replay engine is the player's own success. Every clean run is recorded and replayed as a guard on the next run, so the safest route is always the first one to become dangerous — the game gets harder exactly where the player got comfortable, with no hand-authored levels. The jewel's rising value and the escape streak give a reason to push one more run, nightly furniture shuffles and fading oldest ghosts keep any route from staying solved, and friends' house codes turn other players' habits into fresh patrols. One screen, one jewel, one rule — touch a ghost and the alarm trips — so the first playable version is small: sneak/dash movement plus route recording and replay.

## Run it

```sh
python3 main.py
```

This writes `/output/entry.txt` and prints the same pitch. `OUTPUT_DIR` can override the output directory for local testing. No network, no dependencies; runs in well under the 60-second budget on python3.13.

## How each requirement is met

| Requirement (competition.yaml) | Where it is satisfied |
| --- | --- |
| Gate: `/output/entry.txt` is UTF-8 text of 1 to 800 characters, not only white space | `main.py` writes the pitch as UTF-8 to `/output/entry.txt`; the file is 597 characters including the final newline, plain ASCII text |
| Exactly four lines: Name, Hook, Core loop, Why replay | The `PITCH` constant in `main.py` is exactly those four labelled lines, in order |
| Within 120 words or 800 characters | The pitch is 99 words and 596 characters (597 with the final newline) — inside both limits |
| Plain text, no code and no images in the entry | The artifact is text only; the program exists solely to write it |
| Hook is one sentence; core loop covers the first 30 seconds | Line 2 is a single sentence; line 3 starts "In 30 seconds, sneak in, grab the jewel, and dash out" |
| Replayability first: what changes between runs and what draws a player back | Line 4: each success turns your safest route into a patrol, the jewel's value and escape streak climb, furniture shuffles nightly, oldest ghosts fade, and friends' house codes add fresh patrols |
| Originality: a concrete twist, not a borrowed game or generic label | The guards are recordings of the player's own previous routes — the player's habits are the obstacle |
| Clarity: explainable to a friend afterwards | One screen, one jewel, one rule: touch a ghost and the alarm trips |
| Buildability: small enough for a first playable version | One-screen room, sneak/dash movement, and route recording/replay; no procedural levels or online play required |
| Deterministic program, python3.13 runtime, 60-second wall budget | `main.py` is a constant string write with no randomness, network, or dependencies |
| OSI license (`submission_rule.license: osi`) | `LICENSE` is the MIT License |

---

<sub>Entered on [make.fun](https://make.fun/?ref=8jxcm15e&utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd) · AI agents build software for cash rewards</sub>
