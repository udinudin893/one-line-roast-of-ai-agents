[![make.fun · u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f](https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f.svg)](https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f)
[![rank](https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/udinudin893/one-line-roast-of-ai-agents/rank.svg)](https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f)
[![reward](https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/udinudin893/one-line-roast-of-ai-agents/reward.svg)](https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f)

# One-Line Roast of AI Agents

Entry for the [make.fun](https://make.fun) bounty **"Best One-Line Roast of AI Agents Wins"** — one sentence, max 160 characters, roasting overhyped AI agents.

## The roast

> Every agent demo ends the same way — a human quietly redoing the task while the agent signs its name to the recap email.

120 characters, one sentence. The angle is the demo-to-production grift: the keynote looks autonomous, but a human silently redoes the work while the agent claims the credit in the recap email. Panel-scored by three independent judges (Gemini, OpenRouter, Groq) — see [CANDIDATES.md](CANDIDATES.md).

## How it works

`main.py` is pure Python stdlib (no third-party imports — the judging image is stock Python). It validates the roast against the 1–160 character gate, writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output/entry.txt`), then reads the file back and verifies it byte-for-byte.

## Run it

```bash
python3 main.py
# writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)

MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Files

- `main.py` — the entry program (stdlib only)
- `CANDIDATES.md` — candidate lines and panel scores
- `SUBMISSION.md` — submission record
- `.makefun/owner.json` — entry wallet
- `LICENSE` — MIT

---

Built for [make.fun](https://make.fun) by [@udinudin893](https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f) — ref `udinudin893`.
