# Durable Core

A way to decide anything, from a cup to a codebase: find what lasts, give it exactly enough, depend on little, and protect what you love. Beauty is part of "enough": the aim is never just any calculator, but a beautiful one.

<p>
  <img src="card/front.png" width="49%" alt="Front of the card: Find what lasts. Give it enough: no more, no less. Depend on little. Protect what you love.">
  <img src="card/back.png" width="49%" alt="Back of the card: decide in six steps: time, aim, core, floor, needs, verdict.">
</p>

It works the same on a steel cup, a subscription, a programming language, a job offer, or a weekly date night. It's one small state machine. Every part of a thing is either **above** what's enough (trim it), **below** it (invest), **at** it (hold), or **not needed at all** (let it go). The only exception is what you do for its own sake, which it protects rather than optimizes.

## Quick start

```sh
git clone https://github.com/dpshde/durable-core && cd durable-core
mise run install                          # install the skill, create your private principle file
mise run decide stainless steel cup       # run the machine on anything
```

Other tasks (`mise tasks` lists them): `principle` edits your priorities, `snippet` copies the card for any agent's instructions, `card` regenerates the images, `check` verifies the locked decisions, and `release vX.Y.Z` publishes a release. No mise? Each task is a one-line script in `mise.toml`, or download the latest [release](https://github.com/dpshde/durable-core/releases/latest): the skill zip, both card images, and the snippet.

## Use it yourself

1. Save or print the card above (both images are 4:5, ready to share).
2. Pick one decision you're stuck on this week, and run the six steps on it.
3. If a step stalls, or the choice can't be undone, open [`STATE_MACHINE.md`](STATE_MACHINE.md), the full machine. Its numbered sections match the six steps.

See it in use: [**six worked examples**](EXAMPLES.md) (a water bottle, streaming subscriptions, a notes app, a codebase, a job offer, and a family dinner), plus prompts to try with your agent.

## Give it to your AI agent

| Your agent | Do this |
|---|---|
| **Claude Code, or any agent that reads skill folders** | `git clone https://github.com/dpshde/durable-core ~/.claude/skills/durable-core` |
| **Any other agent** (Codex, Cursor, Copilot, a custom assistant) | Paste [`snippet.md`](snippet.md) into its instructions file (`AGENTS.md`, `CLAUDE.md`, `.cursorrules`, or custom instructions) |
| **A chat window** | Paste [`STATE_MACHINE.md`](STATE_MACHINE.md) and ask: "Run this on …" |

Then try something like: *"Should I keep Amazon Prime?"*, *"Cut this repo by half without losing features"*, or just *"stainless steel cup"*.

## Make it yours

The machine decides real conflicts using **your** priorities and hard limits. Copy [`principle.example.md`](principle.example.md) to `~/.claude/durable-core/principle.md` (or include it in your agent's instructions) and fill it in. That file stays private: it never belongs in this folder.

## What's inside

| File | What it is |
|---|---|
| `STATE_MACHINE.md` | The machine, in three layers: **remember** (four lines), **decide** (six steps), **look up** (the full reference, with test cases). It names no technology, so it should hold in any era. |
| `SKILL.md` | The thin wrapper that turns the machine into an agent skill |
| `references/instances.md` | Today's translations: objects, subscriptions, software choices, codebases, commitments. Dated, and replaced as the world changes. |
| `references/lineage.md` | Where the ideas come from: Value Engineering and TRIZ |
| `EXAMPLES.md` | Six worked examples, one per move, and prompts to try |
| `evals/` | Test cases and trigger tests for the skill |
| `card/`, `snippet.md` | Generated from `STATE_MACHINE.md` by `scripts/make_card.py` (standard library Python; PNGs use any Chromium browser). Edit the machine, then re-run the script. Fonts: Source Serif 4 and Lexend, under the SIL Open Font License. |

## Decisions

The settled design decisions, and why, are at the top of [`CHANGELOG.md`](CHANGELOG.md). The ones a script can check are enforced by `mise run check` (`python3 scripts/check.py`), and CI runs it on every push. Tagging a version re-renders the card and publishes a release.

## How it was tested

It was checked by running it on itself until nothing changed, and with blind evaluations: one agent answered 28 cases without seeing the expected answers, and a separate agent graded them strictly (about three quarters of assertions pass outright; the misses guide each revision). The smallest Claude model, given only the card, matched the expected verdicts on 5 of 6 everyday decisions and correctly knew when to open the full machine.

## Credit

Built on Value Engineering (Lawrence Miles) and TRIZ (Genrich Altshuller), plus a simple standard: **value that returns without being asked.**

MIT licensed. Share the card freely.
