# Changelog

## Locked decisions

Each is settled. To reopen one, change it here in the same commit, and say why. Decisions marked *checked* are enforced by `python3 scripts/check.py`, which runs on every push.

1. **The machine is the artifact; the skill is its thinnest wrapper.** The method has to outlive any agent platform.
2. **Four states and one exit** (PROVE, BLOAT, STARVE, CORE, then GONE), judged per function, not per thing. Few states are memorable, and one thing can be bloated and starved at once. *Checked.*
3. **The machine names no technology.** It must hold in 1026 and in 2036; era details live in `references/instances.md`. "The calculator" is the one declared exception. *Checked.*
4. **One objective:** value returned ÷ (solution + upkeep), over a lifetime. The default goal is the calculator version, **and a beautiful one**: beauty felt in use is value, decoration isn't. A stated goal picks the jobs, never the direction. *Beauty is checked.*
5. **The floor is two-sided:** trim above it, invest below it. Removal-only methods starve the core ("buy nice or buy twice"). This is why the removal-only signal-value skill was retired into this one.
6. **The time question is asked of each part:** optimize what's for use, protect what's the point. Tools unblock, never replace. Otherwise optimizing consumes the moments it serves.
7. **Three layers: remember, decide, look up.** People use the card; agents read the whole machine. The card stays short, and blind evals showed agents skip checks that live only in layer 3. One verdict word per state. *Verdict words are checked.*
8. **The card is generated, never hand-edited.** One source; copies drift. *Checked.*
9. **Personal priorities live outside the repo** (`~/.claude/oldgrowth/principle.md`), so the repo can be shared as is. *Checked.*
10. **Checks over prose; no ADR folder.** A failing check guards a decision better than a document. Revisit if contributors start reopening settled questions.

## History

### 2026-12-03 (v10.3.8: wider crowns)
- Each tree's crown is now broad and spreading (flattened lobes, wider than tall) instead of round, which is also the profile of a mature tree in an old stand. The crowns still overlap, and the notches between them still separate the three trees. A smaller widening was tried and dropped: at tab size it was indistinguishable from the previous mark.

### 2026-12-03 (v10.3.7: crowns that overlap)
- Three separate trees, with the lobed crowns enlarged and pulled inward so each overlaps its neighbour, as crowns do in an old forest. Each tree keeps its own silhouette and trunk. More overlap was tried and rejected: past a point the three crowns merge back into the single canopy already ruled out.

### 2026-12-03 (v10.3.6: three trees, bushier)
- Back to three separate trees, as chosen; the closed canopy in v10.3.5 merged them, which was not asked for. Each crown is now three lobes instead of one flat oval, so each tree reads as leafy rather than as a mushroom, and the stand still reads as a treeline on a ground line.

### 2026-12-03 (v10.3.5: a fuller canopy)
- The treeline's crowns were three separate tufts with gaps between them; the canopy now closes over all three trunks, still rising in three uneven crowns. That is also what an old-growth forest is: the crowns of the stand meet. A scalloped underside was tried first and rejected, because the arches between trunks read as a viaduct at large sizes.

### 2026-12-03 (v10.3.4: a treeline, not a cloud)
- The four-trunk stand read as a cloud with rain. Both readings came from the geometry: one billowy crown says cloud, and thin trunks ending in mid-air say rain. The mark is now three trees at different heights, each crown sitting on its own trunk, standing on a ground line. Uneven crowns say treeline; the ground line says the trunks are held. Three shapes that are one silhouette at 16px.

### 2026-12-03 (v10.3.3: the mark is a stand, not a tree)
- Graded the mark against the machine, per the standing rule that a symbol has to pass: the single tree was **STARVE** on the job that matters. One tree is a planted specimen, managed and watched, which is the opposite picture of old growth; it also marks landscaping, forestry, and file trees, so it identifies nothing. A stand under one closed canopy is what makes a forest old, and it holds at 16px as a solid silhouette. Everything else about the mark was already at floor: one generated shape, no second file, no upkeep, legible on light and dark from inside the SVG.

### 2026-12-03 (v10.3.2: the favicon is an oldgrowth)
- The ring was a symbol standing in for the thing; the mark is now the thing itself: a broad, lobed crown on a trunk that widens at the base. That silhouette is what separates old growth from the pointed sapling every other mark uses, and it is the picture the README opens with. Drawn as a solid silhouette because at 16px only solids survive, and checked in a rendered tab strip in both themes before it was committed.

### 2026-12-03 (v10.3.1: a favicon)
- The page had none (`href="data:,"`). It now has one annual ring: the mark of a thing that grew slowly, and the O of Old Growth. Generated by make_card.py like everything else, and embedded as a data URI, so the page stays one file. The colour follows the reader's theme from inside the SVG (`prefers-color-scheme`), moss on paper, pale moss on night.
- Drawn and rejected first, after rendering each at 16px: two offset rings (mush at 16), the four lines (reads as a menu), a card outline (reads as the generic text file), and a solid ring with a plus knocked out (reads as an add button, then as a medical cross). One shape survived.

### 2026-12-03 (v10.3.0: one example per word)
- The examples were graded as a teaching set: it should give the card's whole vocabulary in the fewest examples. Five of the seven held as they were; two moves were needed.
  - **Added** a chef's knife at $400: the set's only try first, and its only decision whose floor can't be known without a trial. It also shows the price trap: if a $60 knife you'd choose again cuts as well, the rest is decoration.
  - **Refiled** the notes app from "aim" (a step) to **let go** (the app is the consumable, the notes are carried out). No new text; the set's only let-go finally names itself.
  - **Reordered** the seven by the state table, so the list on the page reads as the table.
  - Not added, on purpose: hard limits (layer 3, not the card), and flip triggers (every example already ends with one).
- The prompts list stays in EXAMPLES.md, for reading on GitHub; the page renders only the worked examples.

### 2026-12-03 (v10.2.0: examples on the page)
- oldgrowth.page gains a second page beneath the card: the worked examples, generated from EXAMPLES.md like the card is from STATE_MACHINE.md. The scroll between the two snaps (all of one page or all of the other), and neither page scrolls inside. Examples show one at a time, because six full runs never fit one screen: the list on the left when wide, previous and next when narrow. Editing EXAMPLES.md now requires regenerating, and the check fails on a stale page.

### 2026-12-03 (v10.1.0: art is the point)
- A test run graded a well-made film, watched by a couple after their toddler was asleep, as "let go". The run broke three rules (it guessed a harder goal, counted the runtime as cost, and said "let go" for a function that was only below the floor in one condition), and two gaps in the machine made that easy. Fixed in layer 3; the card is unchanged:
  - Step 1: *the point* now names beholding (a story, music, or a painting taken in for its own sake). Making things was listed; receiving them wasn't.
  - Step 2: time that is the point counts as value returned, never as cost. And when a guess about the person's situation would flip the verdict, ask it with a default or give the verdict for each reading.
  - Step 4: a function that fails only under one condition is a separation, not a let go.
- New eval: art_is_the_point.

### 2026-12-03 (v10.0.0: Old Growth)
- Renamed from Durable Core to **Old Growth**, by running the name through the machine. "Durable Core" named only step 3 (and the CORE state, so "core" meant three things), collided in software (a `durable-core` package, durable.com, DuraCore), and sounded like infrastructure. Old Growth pictures the whole method: it holds across generations, gives and takes in balance, asks little from outside, and rests. It is received and looked after, never claimed to outlast anything. Most single evocative words were already taken by agent tools (Coppice, Drystone, Catenary, Levain, Selvedge, Heartwood, Even Keel); the two-word term was free everywhere. "core" stays the name of step 3 and the CORE state, and "durable core" still triggers the skill.
- The front of the card is now: "Find what holds. / Give it enough. / Owe it little. / And rest." *Holds* adds reliability to lasting, and echoes the hold verdict. Lines 2 and 3 are the objective's two costs, the solution and the upkeep. "Depend on little" was unclear outside code; "owe it little" ties the burden to the thing. "Protect what you love" was read as a reason to keep things, said nothing about time, and fit no agent case; *rest* is the time that is the point, and stopping at the floor. "And", not "then": rest is part of the rhythm, not earned by finishing. Rejected along the way: hurry (praises rushing), chores, spend time well, owe nothing (often impossible: everything owes something).
- The front has no footer: the name and four lines, nothing else. The back keeps the link, since its step 6 points there. The accent is moss instead of violet. No logo until a job needs one.
- The back of the card prints **oldgrowth.page**, which forwards to the repo: short, flat renewal (owe it little), chosen over clever TLDs whose first-year promos hide higher renewals.
- New triggers: "is X old growth?" asks for a yes-or-no grade (old growth means the core is at its floor and it owes little), and the skill invoked with nothing named runs on the current context.
- **oldgrowth.page** is a single page generated from STATE_MACHINE.md by make_card.py, like the card: no framework, no build step, fonts embedded, no scroll in either direction (type is fitted to each face). Wide screens show both faces; narrow ones show one at a time. CI publishes it to GitHub Pages on every push to main, after the check that fails on stale outputs, so the page can't drift from the source. Rejected: fetching and parsing the source in the browser (a second parser that would drift, and a request on every visit).
- The private principle file moves to `~/.claude/oldgrowth/`; `mise run install` moves an existing one and replaces the old skill link. The skill still reads the old path until then.

### 2026-12-02 (v9.1.0: light and dark)
- The card now comes in light (paper) and dark (night) themes, rendered at 2x (2160 x 2700) as high-quality JPEG. The README switches with the reader's color scheme.
- Tried an engraving backdrop; dropped it (a 990 px scan smears at card size, and it added a dependency).

### 2026-12-02 (v9.0.0: actionable and released)
- mise tasks: decide, install, principle, snippet, card, check, release. Each is a thin script, so nothing depends on mise.
- CI/CD in one workflow: every push checks the locked decisions; a version tag re-renders the card on the runner and publishes a GitHub Release (skill zip, both card images, snippet). No third-party actions beyond checkout.
- Checks (scripts/check.py) enforce the checkable locked decisions; the changelog is public, with the decisions at the top.
- Six worked examples (EXAMPLES.md).
### 2026-12-02 (v9: beauty, images, distribution)
- Beauty is a default: the calculator version is a beautiful one. Beauty felt in use raises the floor (an ugly thing met daily is STARVE); decoration that isn't felt is BLOAT. New eval: beauty_default.
- Blind grade of v8.1: 81/112 PASS (72.3%), triggers 24/24. The recurring miss (checks living only in layer 3) is fixed by separating by condition: people use the card; the skill now has agents read the whole machine, with each layer-3 Step section as that step's checklist. The card adds "unknown, try first". Several things at once get one verdict each.
- The card became two 4:5 images in the share.route.bible paper style (Source Serif 4, Lexend, grain), generated with fonts embedded from STATE_MACHINE.md by scripts/make_card.py.
- Prepared for public release: README, MIT license, principle template, .gitignore for private files, personal and project names scrubbed from public files.

### 2026-12-02 (v8.1: merged signal-value)
- Installed as a skill by symlink (~/.claude/skills/durable-core).
- Merged the signal-value skill's unique parts: the fear-phrase checks and "what will you remove to make room?" (instances, commitments), plus its triggers (backlog/TODO review, overwhelmed by options, before saying yes). Left behind its removal-only bias, which conflicts with the two-sided floor. Retired signal-value to ~/.claude/skills-retired/.

### 2026-12-02 (v8: the fixed point, self-run to convergence)
- Pass 1: one line on top ("Find what still returns value when everything else is gone. Give it exactly enough, for life: no less, no more."). The kernel became six named beats (time, aim, core, floor, needs, verdict), and the body sections are numbered to match. The output format moved into the verdict beat. "Large" is defined as more parts than you can hold in mind. The verdict words collapsed to one per state (try first, trim, invest, hold, let go) plus "your call". "Buy nice" vs. "cheapest" is clarified as applying to different parts. Group priorities are defined. Added four timeless reference cases (cup, ferry pass, mill, feast).
- Pass 2: cut the pseudocode (it duplicated the beats) and a duplicated hard-limits list. Synced the wrapper and evals to "six beats". The wrapper uses instances for the current era only.
- Pass 3: no state changed, so this is the fixed point (pending the grader's findings).
- Pass 4 (from the blind grade: 85/112 PASS, 75.9%; triggers 20/20): moved the checks that were being skipped into the beats. Aim now weighs every option against doing nothing and the calculator version, ranked by the ratio. Core now asks the GONE check. Floor now says to grade on a guessed default and go on. Needs now says to build from parts already at their floor. Verdict now says escalation wins over a request to stay brief. The wrapper limits the priority order to the tie rule. The install question replaces the taste question when a trial can't run. Each instances section opens with its core. Fixed 5 bad assertions; added 2 triggers.
- Pass 5 (from the Haiku reproduce test): the one line now encodes all six beats, one clause each ("Unless the time is the point, find what still returns value when everything else is gone, and give it exactly enough, needing the least, for life: trim, invest, hold, or let go."). Haiku had missed time and verdict from the old line. Also: the verdict names its five words outright, "for use" gives everyday examples, and the cup's flip trigger names its verdict.
- Pass 6: the user found the one-clause-per-beat line confusing (it optimized for reproducibility over clarity). It's replaced by a four-line front of the card: "Find what lasts. / Give it enough: no more, no less. / Depend on little. / Protect what you love." Then the layers were labeled by what you do with them: 1. Remember (four lines), 2. Decide (six steps), 3. Look up (the reference, with sections Step 1–6 nested under it). "Beat" became "step" throughout. Layer 2 was cut to six one-line steps (146 words), with its detail moved into the matching layer-3 sections. Haiku, given only layers 1–2, matched the expected answers on 5 of 6 inputs (1 close) and escalated correctly on all 6. Its three gaps were fixed: layer 1 now names how aim and verdict frame the four lines; "enough" is defined on the card; "older is safer" applies to dependencies.
- The artifact: the machine's own verdict is that STATE_MACHINE.md is the artifact (plain text, no needs, layered line → beats → sections → reference cases). A separate summary or page would be a joint.

### 2026-12-02 (v7: the kernel you can apply anywhere)
- The kernel is now steps 0–6 (the verse and the card merged). It covers the three-way time question, the calculator objective with scarcity, hard limits and priority order, the core, the functions you reach for, the two-sided floor with separation, dependencies, and a verdict plus escalation.
- The objective, always the same: value = value returned ÷ (solution + upkeep), over a lifetime. The calculator is the default goal. A stated goal chooses the jobs, never the direction.
- The goal is an input, and every answer opens with the goal read. A restated goal means the floor moved.
- Step 0 is asked per layer. "Unblock, don't replace" and "would you still call it yours?" protect what's done for its own sake.
- Added an invent move toward the calculator, a single priority rule (the order decides for one-way doors or the top two priorities, otherwise "your call"), and a trial fallback.
- Files cut from about 13 to 5 skill files: SKILL.md, STATE_MACHINE.md, references/instances.md (the profiles merged in, with restated rules removed), references/lineage.md (Value Engineering and TRIZ mapping, plus the origin), and evals. principle.md moved to ~/.claude/durable-core/.
- Evals: fixed the 10 outdated assertions and the profile references; added music_engine_layers, two goal-sensitivity cases, ease_kernel_only, and invent_calculator (28 total); added 5 harder triggers (20 total).

### 2026-12-02 (v6.1: kernel verse and self-trim)
- The kernel is now an eight-line verse covering the split, the floor, all states and the exit, separation, reach/lasting/dependencies, scarcity with priority and proof, recursion, and the lanes.
- Self-trim: the outputs were merged into the function signature; the tests, moves, and rules folded into the states and the floor; duplicate revolution text removed. 13.2 KB → 10.8 KB.

### 2026-12-02 (v6: the floor machine)
- New four states, each judged per function against its floor: PROVE (unknown), BLOAT (excessive or harmful: trim), STARVE (insufficient: invest up), CORE (sufficient: hold). GONE is the exit when the floor reaches zero (the Ideal Final Result). This replaces DELIVER/DRAIN.
- The machine is stated as a recursive function: durable_core(thing, person, era). Recursion into candidates, parts, jobs (why/how), outputs, inputs (abundance), time, and itself. Base cases: fixed point, depth bounded by attention, thrash, and the foundation (the priority order).
- Split first (core: buy nice; consumables: cheapest that passes reach). Basic vs. secondary functions. Use vs. esteem value. The core is usually the outcome at the top of the why ladder.
- Two-sided floor; lowering the floor vs. starving. Baselines at every scale, rare among large assemblies; small pure units are often at CORE. Durability measured by the dependencies needed to stay useful. Three endings: finishes, graduates, deepens.
- TRIZ separation (time, space, condition, scale) before any trade-off. Evolution toward more function with fewer parts as an abundance signal.
- Revolution scan fixed era words that had crept into the machine.
- instances.md: today's baselines (cup, standard algorithms, calculator, TeX, SQLite, scripture images) and dependency examples. Added 4 evals.

### 2026-12-02 (v5.1: proving abundance)
- Abundance is a claim, proven by running it through the four states: signals and a trial (PROVE), false abundance such as subsidy, debt, a depleting stock, or a gatekeeper (DRAIN), never being the core's only footing (GONE), then spent freely (DELIVER).
- Added the complement rule: whatever turns abundant makes what it depends on scarce. Look there for new scarcity and new rent.
- instances.md records today's proven abundance with its false-abundance risks and the newly scarce complements.
- Added the abundance_discovery eval.

### 2026-12-02 (v5: the machine is the artifact)
- `STATE_MACHINE.md` is now the artifact: one timeless document holding all three faces (grade, optimize, durable core). It names no technology and must pass the revolution test (true in 1026, 1926, 2016, today, and 2036). Transitions are written as a plain table, not a diagram language.
- `SKILL.md` is reduced to the thinnest wrapper: a trigger description plus four lines pointing at the machine.
- Era-specific translations (what grows back today, agent trials, open formats, tests, Mermaid) moved to `references/instances.md`, dated and replaceable. Profiles are instances too.
- Added the revolution_1026 eval; self_compile now checks the revolution test and the wrapper's thinness.

### 2026-12-02 (v4.2: agent trials)
- Discovery order is now look → trial → infer → ask: run the trial yourself when you can (machine labor is renewable, the user's attention isn't), and leave the human only the taste check.
- Stack profile: an agent-trial protocol (spec first, isolated builds, measured metrics, one taste question, LLM-fluency bias, clean up).
- Added the agent_trial eval.

### 2026-12-01 (v4.1: any form, not just objects)
- Tests rewritten form-neutral: Outlast = what you keep when it ends (physical cores don't decay; intangible cores compound). Reach is measured by a cheap trial before ownership.
- Added a "Same machine, any form" translation table (object, software, stack, job, ambition).
- New `stack` profile for choosing tools, languages, and frameworks (Lindy, proven by default, data and knowledge as the core, trial-based reach).
- Commitment profile: ambitions ("is the core worth having even if it fails?") and the job-offer example.
- Added 3 evals and 3 triggers for stack and ambition decisions.

### 2026-12-01 (v4: value that returns without being asked)
- Kernel is now the standing principle: name the core, three tests (outlast, reach, choose again), two lanes (tools vs. moments), cut only unchosen friction.
- Quality-aware floor: the least lifetime cost at the quality you'd choose again. Buy nice or buy twice; premium you don't feel is packaging.
- Four states relabeled as the three tests over a lifetime; diagram updated.
- Borrowed from Value Engineering (verb + noun jobs) and TRIZ (Ideal Final Result, trimming questions in the codebase profile).
- Priority order and personal examples moved to `references/principle.md` (local, kept out of shared copies).
- Added evals for quality, premium-as-packaging, the moments lane, and vague-input discovery.

### 2026-12-01 (v3: grade / verb / state of being)
- Reframed as one engine with three faces: Grade (distance from floor), Optimize (the verb, which moves toward the floor), and Durable core (the state of being: the loop's fixed point).
- Added input classification with profiles in `references/profiles/`: object, subscription, codebase, commitment, document.
- Every state now checks *and* moves. Replaced "smallest patch" with a ranked optimize loop and a fixed-point stop rule (stop when the gain is smaller than the cost of the change).
- Codebase profile: −50% target, behavior inventory, implicit-state-machine consolidation, branch-and-test process.
- Subscription profile: used-vs-unused audit, tiers and billing cadence, pulsing, overlap removal.
- Added a hard-limits gate and a one-way/two-way door test; expanded the non-renewable list (health, trust, reputation, reversibility).
- Fixed ranking edge cases (dominance definition, no survivors, renewable-only ties), defined fast-path output, and made the diagram renderer optional.
- Fixed broken Markdown (lost parentheses before backticks).
- Rewrote evals and triggers for the broader scope; added self-compilation as an eval.
- Restored the four-state machine: normalization, hard limits, the optimize loop, and the fixed point are now transitions or self-loops of PROVE/DELIVER/DRAIN/GONE, not extra stages. Grade/Optimize/Decide are readings of the machine, not states. Diagram is a Mermaid flowchart.

### 2026-12-01
- Major rewrite: replaced physical-tool philosophy with the Durable Core Compiler (PROVE → DELIVER ↔ DRAIN → GONE).
- Expanded scope from EDC/tools to any tool, software stack, architecture, product, build, or commitment.
- Added full Compiler Mode with Frontend IR lowering, four empirical passes, defect resolution, deterministic ranking, and human-facing output format.
- Preserved Fast Mode for low-stakes decisions.
- Refined Key Tradeoff / Next Step: autonomous paths stay short; human-required paths now demand explicit numbered step-by-step instructions (exchange rate or unmeasured variable, ordered actions/measurements, exact return value to finalize).

### 2026-11-29
- Initial skill creation from durable-core philosophy discussions
- Defined three core tests, evaluation workflow, category table, and output format
- Added philosophy reference and real eval/trigger cases
- Cleaned example placeholder files
- Amended: limited-use-case tools are naturally slightly weaker fits; durable-core is almost min-maxing resources (space, energy, attention) for highest functional value. Knipex Cobra 5" cited as example of narrower use-case penalty.
- Further: high frequency of a narrow use can balance the weakness (value per week/month). Cost is part of the equation. High-cost items used once a month that save <1 hour are questionable.