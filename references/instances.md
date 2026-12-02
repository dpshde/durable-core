# Today's instances (as of December 2026)

This file translates `../STATE_MACHINE.md` into current tools and domains. It's the blade: replace it when the era changes. It holds only what's specific to a domain or an era. Every rule lives in the machine, and isn't restated here.

## Translations
- **What grows back today** (assessed late 2026 from the abundance signals only, with no trial run, so `[estimated]`; re-prove at least yearly):
  - **Machine labor and compute.** False-abundance risk: a few providers supply it, partly subsidized. Never make one provider the core's only footing.
  - Cash within liquidity, code that can be regenerated, commodity materials.
- **Newly scarce complements:** attention, judgment and taste, verification and review, trust and provenance. Expect rent to move here.
- **Cheapest trial labor:** an AI agent in a sandbox. When software, data, or code can be trialed, the agent runs the trial before asking anything. No global installs, accounts, or payments without asking.
- **Carrying the core out:** open formats and one-command export.
- **Verifying jobs:** automated tests; code changes on a branch with tests green.
- **Known vs. guessed:** tag figures `[measured]` or `[estimated]`.
- **The material budget for software:** compute, memory, storage, bandwidth, lines of code, dependencies, layers, states.

## Today's baselines
| Form | Baseline at the floor | Core you keep | Must keep existing |
|---|---|---|---|
| Object | A thick-walled steel cup | The vessel | Nothing |
| Procedure | Binary search, Euclid's GCD, standard sorts | The method | A reader |
| Software tool | The calculator: one job, no state, no account, no network, finished, composable, learned once, and a pleasure to use (clear type, good proportion, calm) | The job done | A battery or light |
| Whole system | Rare: TeX (features frozen by its author decades ago, fixes only), SQLite (support committed through 2050). Most repos drift up into BLOAT. | The data model and architecture | Few, plain joints |
| Lasting artifact | An image of a scripture verse, made to be shared | The word remembered | Any image viewer |
| Fitness tracker | None; it should graduate | The habit and capacity, not the data | A battery, an app, a phone, the maker's servers |
| Shared link | None | The page it points to | The site, the domain, the page structure |

## Objects
- **Core:** the body that does the basic job. Consumable: edges, coatings, batteries, handles that can be replaced.
- **Measure:** breadth (ordinary weekly uses), reach frequency, failure points (moving parts, coatings, batteries, electronics), material, weight, space, and cost per use = price ÷ (uses per year × years), plus consumables.
- **Floor shapes:**
  - one piece, ideally with no moving parts (a proxy for low failure, not a rule)
  - an isolated consumable (a utility-knife blade, a lighter refill)
  - a maintainable edge (sharpen, re-season)
  - one multi-use body that replaces several narrow items
- **Common BLOAT:** a feature count achieved through weak parts (the "15-function card"), which is BLOAT on features and STARVE on each weak part.
- **Common STARVE:** a thin version that dents, slips, or annoys on every use.
- **Electronics:** the device is usually a consumable. The core is the outcome it produces.
- **Trust:** high volume × a good rating beats a few perfect reviews.

## Subscriptions and services
- **Core:** access. What survives canceling (purchases, exported data) is the part you own.
- **Jobs:** list every benefit as a verb and a thing, and mark each one used or unused over 3–12 months, from order history, statements, or usage.
- **Never quote prices from memory.** Check the current price.
- **Moves (min/max):**
  - remove overlap with other services
  - downgrade the tier
  - match billing to use (annual if used about 10+ months a year, otherwise monthly)
  - use eligible discounts, or sharing within the terms
  - **pulse:** subscribe only in the months you need it, and batch purchases into them
  - set a review reminder 7 days before renewal
  - export trapped data (photos, files) before any cancel
- **Common BLOAT:** auto-renewing rent, unused tiers, duplicate services.
- **Common STARVE:** you cancelled, and now pay more in per-use fees and friction.

## Choosing software, languages, and frameworks
- **Core:** your data in open formats, the architecture, and the knowledge that transfers. The tool is a consumable.
- **Floor:** the closest thing to a calculator: pure, few dependencies, no outside services, plain inputs and outputs, finishable. Prefer proven, boring tools. Spend novelty only where the new thing *is* the job, or where learning it was chosen on purpose.
- **Agent trial:**
  1. Write a spec and an acceptance test first.
  2. Build each candidate in its own scratch directory, time-boxed.
  3. Measure time to green, errors, lines, direct and transitive dependencies, size, build time, RAM, and a data round-trip.
  4. Check its age, release cadence, and breaking changes per year.
  5. Ask one taste question: "Which would you rather read in 6 months?" (If a candidate couldn't run, the install question replaces this one.)
  6. Report LLM-fluency bias.
  7. Delete the losing trials.

  If a candidate can't run locally, trial the rest, mark it `[estimated]`, and ask whether to install it instead of the taste question.
- **Common BLOAT:** breaking upgrades several times a year, a recurring fee on data you could keep in plain files, a novel tool where a proven one does the job, upkeep that's needed forever even though the tool is fast.
- **Common GONE trap:** data that can't leave in an open format.

## Codebases (cutting an existing repo)
- **Core:** the data and the architecture, never the code. Code is a consumable. Protect the data formats and the shape that would survive a rewrite.
- **Expect drift:** most repos sit in BLOAT. Small, pure units inside them (algorithms) are often at CORE already.
- **Target:** find a path to −50% of the code with zero lost behavior, and report what blocked the rest.
- **Before cutting:**
  - Write a behavior inventory: public API, CLI commands, routes, screens, formats, config keys actually used, side effects, platforms.
  - Get tests green.
  - Write characterization tests for any untested inventory behavior.
- **Where to look, by typical yield:**
  1. **Dead code:** unused exports, files, routes, and flags (`knip`, `vulture`, `deadcode`, `cargo udeps`).
  2. **Implicit state machines:** boolean clusters, status strings, mode switches, nullable phase fields. Replace them with one explicit state type plus a transition function, and draw it before and after.
  3. **Near-duplicates:** collapse them into a table plus one function.
  4. **Pass-through layers:** wrappers that only forward, interfaces with one implementation.
  5. **Dependencies:** replace with the standard library or about 30 lines.
  6. **Options nobody sets:** make them constants.
  7. **Stored derived state:** compute it instead.
  8. **Committed artifacts:** delete what can be regenerated.
  9. **Duplicate copies of logic across languages or hosts.**
- **Process:** a branch; one move per commit; tests after each; revert any cut that breaks an inventory behavior. Report before → after (lines, deps, size, RAM, layers, states).
- **Never** delete data, already-run migrations, or public API without asking. No code golf: cut concepts, not syntax.
- **Tools that serve creative work** (music, writing, art): optimize the engine; protect the making. Suggestions appear on demand, offer several options, and are easy to ignore.

## Commitments and ambitions (jobs, roles, habits, projects)
- **Core:** what you'd keep when you leave: skills, relationships, health, savings. The role itself is a consumable.
- **Measure:** hours per week chosen vs. unchosen (including commute and recovery), money in and out, energy and health after a typical week, effect on relationships, optionality, exit cost, reversibility.
- **Job offers:** compare what you'd *keep when you leave* (skills, network, savings, health), not just salary.
- **Ambitions:** the core must be worth having even if it fails. Cap the downside (a time box, a money cap, keep the job while testing). Make it compound (keep notes, keep relationships warm). Set a review date with a concrete measure.
- **Before adding a commitment, ask what you'll remove to make room.** Attention doesn't grow back, so a yes that removes nothing is a hidden cut somewhere else.
- **Phrases that signal fear, not value** (from the retired signal-value skill). When one appears, re-run the floor step without it:
  - "I might need this someday": storage, not use. Check reach.
  - "This will be important later": future-casting. Compare with doing nothing.
  - "It only takes 5 minutes": the cost compounds. Count it per year.
  - "I already invested so much in…": sunk cost. Only future value counts.
  - "I should probably…": guilt, not choice. Would you choose it again?
- **Grade commitments and logistics, not people.** For relationship, health, or legal decisions, suggest the right human expert where the stakes warrant one.

## Documents, prompts, and skills (including this one)
- **Core:** the decisions the text enables. The words are consumable.
- **Measures:** words, token cost, duplicated rules, rules no eval exercises, stale references.
- **Floor:** the shortest text that produces the same behavior on every eval.
- **Moves:** delete sentences with no job; one source of truth per rule; move rarely needed detail into a reference; tables over comparative prose.
- **This skill:** the machine names no technology; the wrapper stays thin; the evals are its behavior inventory.

## Lasting artifacts
- **Core:** the content the artifact carries. The tool that made it is consumable.
- An image carries text, typography, and the reference together, and needs only a viewer. Text is better for searching, quoting, and screen readers. **Separate by condition:** an image with the text embedded in its metadata or alt text.

## Diagram (Mermaid)
```mermaid
flowchart TD
  S((start)) -->|"read the goal; split; name functions"| PROVE
  PROVE -->|"above floor"| BLOAT
  PROVE -->|"at floor"| CORE
  PROVE -->|"below floor"| STARVE
  PROVE -->|"floor is zero"| GONE
  BLOAT -->|"trim"| CORE
  STARVE -->|"invest up"| CORE
  CORE -->|"hold: durable core"| CORE
  CORE -->|"drift up"| BLOAT
  CORE -->|"drift down"| STARVE
  CORE -.->|"floor moved"| PROVE
  GONE -->|"carry the outcome out"| E((end))
```
