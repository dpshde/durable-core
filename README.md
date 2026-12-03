# Old Growth

**Find what holds. Give it enough. Owe it little. And rest.**

[oldgrowth.page](https://oldgrowth.page)

Most of what we buy, subscribe to, and maintain is either too much (features we never use, subscriptions we forgot, code nobody needs) or not enough (the cheap tool that breaks, the shortcut that costs more later). Old Growth is a six-step card that tells you which, for anything: a $400 knife, a streaming bill, a notes app, a codebase, a job offer.

<p>
  <picture><source media="(prefers-color-scheme: dark)" srcset="card/front-dark.jpg"><img src="card/front-light.jpg" width="49%" alt="Front of the card: Old Growth. Find what holds. Give it enough. Owe it little. And rest."></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="card/back-dark.jpg"><img src="card/back-light.jpg" width="49%" alt="Back of the card: decide in six steps: time, aim, core, floor, needs, verdict."></picture>
</p>

**What you get, every time:**
- **One clear verdict:** trim, invest, hold, or let go, and the one move to make next.
- **Quality first:** it tells you to buy the better thing when the cheap one would cost you more, and it favors things that are well made and a pleasure to use.
- **Less upkeep:** it counts everything a thing depends on to keep working, and prefers what needs the least.
- **Your time protected:** a family dinner or an evening walk is never "optimized". It cuts only the friction around what you love.
- **In your head or with your AI agent:** a minute on the card for a purchase, or your agent on a whole repo.

**What it sounds like:**
> *Streaming:* keep one service, and rotate the others month by month.
>
> *A $400 knife:* yes, if you cook daily. The blade is the part that lasts, so that's where to spend.
>
> *Cut this repo in half:* too big for the card, so list every behavior first, then cut on a branch, one commit at a time.

## Quick start

```sh
git clone https://github.com/dpshde/oldgrowth && cd oldgrowth
mise run install                          # install the skill, create your private principle file
mise run decide stainless steel cup       # run the machine on anything
```

Other tasks (`mise tasks` lists them): `principle` edits your priorities, `snippet` copies the card for any agent's instructions, `card` regenerates the images, `check` verifies the locked decisions, and `release vX.Y.Z` publishes a release. No mise? Each task is a one-line script in `mise.toml`, or download the latest [release](https://github.com/dpshde/oldgrowth/releases/latest): the skill zip, both card images, and the snippet.

## Use it yourself

1. Save or print the card above (4:5 images in light and dark, ready to share).
2. Pick one decision you're stuck on this week, and run the six steps on it.
3. If a step stalls, or the choice can't be undone, open [`STATE_MACHINE.md`](STATE_MACHINE.md), the full machine. Its numbered sections match the six steps.

See it in use: [**seven worked examples**](EXAMPLES.md), one for each word the card can give (a knife, streaming subscriptions, a family dinner, a water bottle, a notes app, a job offer, and a codebase), plus prompts to try with your agent.

## Give it to your AI agent

| Your agent | Do this |
|---|---|
| **Claude Code, or any agent that reads skill folders** | `git clone https://github.com/dpshde/oldgrowth ~/.claude/skills/oldgrowth` |
| **Any other agent** (Codex, Cursor, Copilot, a custom assistant) | Paste [`snippet.md`](snippet.md) into its instructions file (`AGENTS.md`, `CLAUDE.md`, `.cursorrules`, or custom instructions) |
| **A chat window** | Paste [`STATE_MACHINE.md`](STATE_MACHINE.md) and ask: "Run this on …" |

Then try something like: *"Should I keep Amazon Prime?"*, *"Cut this repo by half without losing features"*, or just *"stainless steel cup"*.

## Make it yours

The machine decides real conflicts using **your** priorities and hard limits. Copy [`principle.example.md`](principle.example.md) to `~/.claude/oldgrowth/principle.md` (or include it in your agent's instructions) and fill it in. That file stays private: it never belongs in this folder.

## What's inside

| File | What it is |
|---|---|
| `STATE_MACHINE.md` | The machine, in three layers: **remember** (four lines), **decide** (six steps), **look up** (the full reference, with test cases). It names no technology, so it should hold in any era. |
| `SKILL.md` | The thin wrapper that turns the machine into an agent skill |
| `references/instances.md` | Today's translations: objects, subscriptions, software choices, codebases, commitments. Dated, and replaced as the world changes. |
| `references/lineage.md` | Where the ideas come from: Value Engineering and TRIZ |
| `EXAMPLES.md` | Seven worked examples, one per word the card can give, and prompts to try |
| `evals/` | Test cases and trigger tests for the skill |
| `site/index.html` | [oldgrowth.page](https://oldgrowth.page): the card as one screen (both faces side by side when wide, one at a time when narrow; `#steps` opens the back), and beneath it, one snapped scroll away, the worked examples from EXAMPLES.md, one at a time (`#examples`). Generated by the same script, with the favicon files beside it, and published by CI on every push to main, so it always matches the machine. |
| `card/`, `snippet.md` | Generated from `STATE_MACHINE.md` by `scripts/make_card.py` (standard library Python; PNGs use any Chromium browser). Edit the machine, then re-run the script. Fonts: Source Serif 4 and Lexend, under the SIL Open Font License. |

## Decisions

The settled design decisions, and why, are at the top of [`CHANGELOG.md`](CHANGELOG.md). The ones a script can check are enforced by `mise run check` (`python3 scripts/check.py`), and CI runs it on every push. Tagging a version re-renders the card and publishes a release.

## How it was tested

It was checked by running it on itself until nothing changed, and with blind evaluations: one agent answered 28 cases without seeing the expected answers, and a separate agent graded them strictly (about three quarters of assertions pass outright; the misses guide each revision). The smallest Claude model, given only the card, matched the expected verdicts on 5 of 6 everyday decisions and correctly knew when to open the full machine.

## Why "Old Growth"

An old-growth forest is the method in one picture. It has held through many lifetimes, it gives and takes in balance, it asks almost nothing from outside itself, and it is at rest. It was not made in a hurry, and it cannot be remade quickly: it is received, and looked after. The method's former name, Durable Core, still triggers the skill.

## Credit

Built on Value Engineering (Lawrence Miles) and TRIZ (Genrich Altshuller), plus a simple standard: **value that returns without being asked.**

MIT licensed. Share the card freely.
