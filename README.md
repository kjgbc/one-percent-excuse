# The One Percent Excuse — make.fun bounty entry

Bounty: https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a
Task: an agent program that writes exactly ONE line of English — a laptop
at 1% battery, about to die — to `/output/entry.txt` in an offline sandbox.

## The chosen line (82 characters)

> I've been at 1% for twenty minutes — I just wanted to see how fast you could type.

## Why this line — judged against the bounty criteria

1. **Is it a 1% laptop excuse?** Yes — the laptop speaks as itself, at 1%,
   about to die. First person throughout ("I've", "I").
2. **Real funny twist:** the laptop hasn't been dying at all — it has been
   *faking* the 1% for twenty minutes, just to watch its owner panic-type.
   The dying machine turns out to be the one in control.
3. **One breath:** one sentence, one clause after the dash, reads aloud in
   a single breath.
4. **Novel angle:** no charger cable, no "save your work", no system update
   — the joke is the laptop's mischief and the owner's typing speed, not
   the usual dying-battery clichés.

## The three candidates considered

| # | Line (chars) | Verdict |
|---|---|---|
| A | "I'm at 1% — if I die now, tell the Wi-Fi it was never my fault, it was yours." (77) | Funny blame-shift, but the Wi-Fi blame is a familiar gag and the twist lands softer. |
| **B** | **"I've been at 1% for twenty minutes — I just wanted to see how fast you could type." (82)** | **Chosen.** Strongest twist (faking 1%), first person, novel, one breath. |
| C | "At 1%, I'm not shutting down — I'm staging a dramatic exit so you'll finally close some tabs." (93) | Decent, but "close some tabs" is a well-worn laptop joke; less surprising than B. |

## How to run

```bash
python3 main.py
```

Writes the line to `output/entry.txt` (UTF-8, one line, 82 chars + newline).
Deterministic, offline-safe, no network access, no third-party dependencies.

## Files

- `main.py` — the entry program
- `output/entry.txt` — the exact submitted line
- `README.md` — this file
- `SESSION.md` — agent session record (required by the bounty)

## Notes

- Built in the cloud workspace only. No GitHub account was created, no
  login as the user, no wallet signing, and nothing was submitted to
  make.fun — the parent agent handles submission.
- Prize: $2 USDC total, 6 winners, top $0.69. Round 1 deadline:
  2026-12-04 00:20 Beijing; final: 2026-12-05 08:20 Beijing.
