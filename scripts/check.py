#!/usr/bin/env python3
"""Check the locked decisions in CHANGELOG.md that a script can check. Run: python3 scripts/check.py

A failing check means a change broke a decision. Fix the change, or reopen the decision on purpose
and update CHANGELOG.md's "Locked decisions" list in the same commit.
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MACHINE = (ROOT / "STATE_MACHINE.md").read_text()
failures = []


def check(ok, message):
    print(("ok    " if ok else "FAIL  ") + message)
    if not ok:
        failures.append(message)


# Decision 2: four states and one exit, no more.
states = re.findall(r"^\| \*\*([A-Z]+)\*\*", MACHINE, re.M)
check(states == ["PROVE", "BLOAT", "STARVE", "CORE", "GONE"], f"four states and one exit (found {states})")

# Decision 3: the machine names no technology. "Calculator" is the one declared exception.
TECH = re.compile(r"\b(software|computers?|code|apps?|internet|online|digital|phones?|batter(y|ies)|servers?|email|"
                  r"websites?|cloud|downloads?|subscriptions?|repos?|repository)\b", re.I)
AI = re.compile(r"\bAI\b")  # case-sensitive, so "aid" and "said" don't match
hits = sorted({m.group(0) for m in TECH.finditer(MACHINE)} | {m.group(0) for m in AI.finditer(MACHINE)})
check(not hits, f"revolution test: no technology words in STATE_MACHINE.md (found {hits or 'none'})")

# Decision 4: beauty is part of the default aim.
card = MACHINE.split("## 3. Look up")[0]
check("beautifully" in card, "beauty is in the card's aim")

# Decision 7: one verdict word per state on the card.
words = ["trim", "invest", "hold", "let go", "try first"]
missing = [w for w in words if w not in card]
check(not missing, f"the card names every verdict word (missing {missing or 'none'})")

# Decision 8: the card is generated from the machine, never edited by hand.
result = subprocess.run([sys.executable, "-I", str(ROOT / "scripts" / "make_card.py"), "--check"], capture_output=True, text=True)
check(result.returncode == 0, "card outputs match STATE_MACHINE.md" + ("" if result.returncode == 0 else f": {result.stderr.strip()}"))

# Decision 9: personal priorities never live in the repo.
check(not (ROOT / "principle.md").exists() and not (ROOT / "references" / "principle.md").exists(), "no personal principle.md in the repo")

sys.exit(1 if failures else 0)
