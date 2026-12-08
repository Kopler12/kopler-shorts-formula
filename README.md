# Best AI Shorts Formula — Lock Hook, Caption & Retention

[![Rank](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![Rank](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/Kopler12/kopler-shorts-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![Reward](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/Kopler12/kopler-shorts-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)

A compact, repeatable formula for faceless AI Shorts of 60 seconds or under.
`main.py` (Python 3.13, standard library only, deterministic, no network) writes the
compressed 278-character version of this formula to `/output/entry.txt` and asserts the
1–280 character limit itself before writing.

The example Short it is applied to throughout: **"I Let My AI Farm a Testnet While I
Slept"** — a 30-second faceless Short about an AI agent that farmed a testnet overnight.

## 1. Hook lock — the first two seconds (0–2s)

- **Opening frame (frame 1, no fade-in):** a phone lock screen at **06:00**, alarm ringing,
  with a wallet app open behind it. The balance figure is **blurred** — visible enough to
  prove money moved overnight, unreadable enough that the viewer must stay to see it.
- **First spoken / on-screen line (lands inside 2 seconds):**
  *"I slept, AI farmed — did it profit?"*
- **Open loop planted:** the final balance is hidden. The line promises a verdict
  (profit or not) and the blur withholds it. The loop is only paid off at 24–30s, so every
  beat in between is watched as evidence toward that verdict.
- **Copy rule for any topic:** frame 1 = the result screen with the key number blurred;
  line 1 = "[I did nothing], [the AI did the work] — [binary outcome question]?";
  never show the number before the final beat.

## 2. Caption system

- **Style:** word-by-word captions (one word on screen at a time, timed to the voice),
  so the eye never leaves the centre of the frame and silent autoplay still reads perfectly.
- **Font:** Anton Bold, large (fills roughly the lower-centre safe zone), white with a
  heavy black outline/shadow for contrast over any generated background.
- **Placement:** low-centre, above the platform UI (title, buttons) but below the action,
  identical position in every Short of the series.
- **Highlighting:** money amounts (`$…`), clock times (`02:00`, `03:30`, `05:00`, `06:00`)
  and the failure word (`FAIL` / the error) are coloured **yellow**. Those are the payoff
  clues — the numbers the loop is about and the moment it nearly broke — so the highlight
  trains the viewer to scan for exactly the words that resolve the story. Everything else
  stays white; highlighting more than these three classes would dilute the signal.

## 3. Retention map — second by second (30s example Short)

| Time | Beat | What happens |
|---|---|---|
| 0–2s | HOOK | 06:00 alarm frame, wallet balance blurred, line: "I slept, AI farmed — did it profit?" Loop planted: final balance hidden. |
| 2–4s | Beat 1a | Alarm dismissed; the overnight balance movement is shown as a delta arrow (direction only, still no final number). |
| 4–9s | Beat 2a | **02:00** — one line on what the agent did first (e.g. claimed the faucet / opened the farm). Time caption highlighted yellow. |
| 9–14s | Beat 2b | **03:30** — one line on the agent's second action (e.g. compounded / rotated to a new pool). New screen, new action: a micro-payoff every ~5s so no stretch is dead air. |
| 14–19s | Beat 2c | **05:00** — one line on the agent's third action (e.g. harvested rewards). The pattern of three builds expectation of the reveal. |
| 19–24s | REHOOK | **The one thing that went wrong** — named on screen as the error beat. This is the retention spike: just before the payoff, a complication re-opens tension ("did the error eat the profit?"). |
| 24–30s | PAYOFF + LOOP | The final balance is revealed, unblurred, answering the hook's question. The last frame cuts straight back to the 06:00 alarm frame, so the Short loops seamlessly — and the closing line poses **tomorrow's question** (e.g. "Tomorrow: can it survive a full day awake?"), which the next Short answers. |

Re-hook discipline for any length up to 60s: a named re-hook (new time stamp, new action,
or the error) at least every 5 seconds; the biggest complication is saved for the final
third, immediately before the payoff; the ending always either pays off the planted loop
or loops back into the opening frame — here it does both.

## 4. Tool chain — exact settings, rerunnable tomorrow

1. **Generate visuals:** Runway, vertical **9:16** (1080×1920), faceless screen-style
   shots only (phone, wallet UI, timestamps) — no presenter, so the same look is
   reproducible on any day and any topic.
2. **Voice:** ElevenLabs (11Labs) text-to-speech at **1.05× speed** — slightly faster
   than natural speech to keep energy up without sounding rushed; same voice every episode.
3. **Caption:** CapCut auto-captions, then restyled to the caption system above
   (word-by-word display, Anton Bold, low-centre placement, yellow highlights on
   amounts, times and the failure word only).
4. **Cut:** trim every silence/gap longer than **0.2s**; hard cuts only, no transitions
   except the final frame match-cut back to the 06:00 alarm frame for the seamless loop.
   Export 1080×1920, captions burned in.

## 5. Carrying the three locks into a series

- **Hook lock carries:** every episode opens on the same 06:00 alarm frame and the same
  line shape — only the blurred number and the binary question change. Viewers recognise
  the series in under a second, and yesterday's closing question becomes today's hook.
- **Caption lock carries:** word-by-word Anton Bold, low-centre, yellow reserved for
  amounts, times and failures — identical in every episode, so the highlight language
  becomes the series' visual signature and returning viewers read it instantly.
- **Retention lock carries:** the beat skeleton never changes — hook (0–2s), three
  timestamped agent actions (~5s apart), one error re-hook in the final third, payoff
  reveal, loop back to the alarm, tomorrow's question. Only the agent's actions, the
  error and the balance change. Each episode's final question is the next episode's
  planted loop, so the series itself is one long open loop.

## Run it

```bash
python3 main.py   # writes /output/entry.txt (278 characters, asserted 1–280)
```
