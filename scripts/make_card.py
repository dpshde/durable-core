#!/usr/bin/env python3
"""Generate the shareable card from STATE_MACHINE.md, the single source.

Outputs:
  snippet.md                     the card as text, to paste into any agent's instructions
  card/{front,back}-{light,dark}.svg  the card as 4:5 images (front: remember; back: decide), light and dark
  card/*.jpg                     the same at 2x (2160 x 2700), rendered for sharing (needs a Chromium-based browser)
  site/index.html                oldgrowth.page: the card, and the examples from EXAMPLES.md beneath it; fonts embedded
  site/favicon.{svg,ico}, site/apple-touch-icon.png   the mark: a stand of three trees

Run after any change to layers 1 or 2, or to EXAMPLES.md:  python3 scripts/make_card.py
Check that the outputs are current:     python3 scripts/make_card.py --check

Standard library only. Text is measured from the font files themselves, so lines wrap exactly.
The look follows the "paper" theme of share.route.bible: warm paper, ink text, purple labels, grain.
"""
import base64
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "scripts" / "fonts"
OUT = ROOT / "card"
REPO_URL = "https://github.com/dpshde/oldgrowth"
SITE = "oldgrowth.page"  # printed on the back; forwards to REPO_URL

W, H, PAD = 1080, 1350, 104
# The "paper" and "night" themes of share.route.bible (crates/passage-card/src/svg.rs).
THEMES = {
    "light": {"background": "#f4f1ea", "text": "#1d1a24", "label": "#4d5e45", "muted": "#8a8494", "rule": "#cbd1c3",
              "grain": 0.16, "grain_blend": "multiply"},
    "dark": {"background": "#0b0a0e", "text": "#ece8f2", "label": "#a3b79a", "muted": "#7d7888", "rule": "#27301f",
             "grain": 0.05, "grain_blend": "screen"},
}
T = dict(THEMES["light"])  # the theme being drawn
DISPLAY = ("Source Serif 4 Display", "SourceSerif4Display-Regular.ttf")
FACES = [("Source Serif 4 Display", 400, "SourceSerif4Display-Regular.ttf"), ("Source Serif 4", 400, "SourceSerif4-Regular.ttf"),
         ("Lexend", 500, "Lexend-Medium.ttf"), ("Lexend", 400, "Lexend-Regular.ttf")]
BROWSERS = ["/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser",
            "/Applications/Helium.app/Contents/MacOS/Helium", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
            "/Applications/Chromium.app/Contents/MacOS/Chromium", "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser"]
TEXT = ("Source Serif 4", "SourceSerif4-Regular.ttf")


# ---------- reading the source ----------

def read_layers():
    text = (ROOT / "STATE_MACHINE.md").read_text()
    remember = re.search(r"## 1\. Remember\n\n(.*?)\n\n", text, re.S).group(1)
    front = [re.sub(r"^> \*\*(.*)\*\*$", r"\1", line) for line in remember.splitlines()]
    decide = re.search(r"## 2\. Decide.*?\n\n.*?\n\n(.*?)\n\n---", text, re.S).group(1)
    back = []
    for line in decide.splitlines():
        m = re.match(r"\d\. \*\*(\w+):\*\* (.*)", line)
        back.append((m.group(1), m.group(2)))
    return front, back


def plain(s):
    return s.replace("*", "")


# ---------- measuring text from the font file ----------

class Metrics:
    """Advance widths from a TrueType file's cmap and hmtx tables (no kerning: close enough to wrap)."""

    def __init__(self, path):
        data = path.read_bytes()
        tables = {}
        for i in range(struct.unpack(">H", data[4:6])[0]):
            tag, _, offset, _ = struct.unpack(">4sIII", data[12 + 16 * i: 28 + 16 * i])
            tables[tag.decode()] = offset
        self.units = struct.unpack(">H", data[tables["head"] + 18: tables["head"] + 20])[0]
        count = struct.unpack(">H", data[tables["hhea"] + 34: tables["hhea"] + 36])[0]
        hmtx = tables["hmtx"]
        self.advances = [struct.unpack(">H", data[hmtx + 4 * i: hmtx + 4 * i + 2])[0] for i in range(count)]
        self.glyph = self._cmap(data, tables["cmap"])

    @staticmethod
    def _cmap(data, base):
        best = None
        for i in range(struct.unpack(">H", data[base + 2: base + 4])[0]):
            platform, encoding, offset = struct.unpack(">HHI", data[base + 4 + 8 * i: base + 12 + 8 * i])
            fmt = struct.unpack(">H", data[base + offset: base + offset + 2])[0]
            if platform == 3 and fmt in (4, 12) and (best is None or fmt == 12):
                best = (fmt, base + offset)
        fmt, at = best
        table = {}
        if fmt == 12:
            for g in range(struct.unpack(">I", data[at + 12: at + 16])[0]):
                start, end, glyph = struct.unpack(">III", data[at + 16 + 12 * g: at + 28 + 12 * g])
                for c in range(start, end + 1):
                    table[c] = glyph + c - start
            return table
        segs = struct.unpack(">H", data[at + 6: at + 8])[0] // 2
        ends = struct.unpack(f">{segs}H", data[at + 14: at + 14 + 2 * segs])
        p = at + 16 + 2 * segs
        starts = struct.unpack(f">{segs}H", data[p: p + 2 * segs])
        deltas = struct.unpack(f">{segs}h", data[p + 2 * segs: p + 4 * segs])
        range_at = p + 4 * segs
        offsets = struct.unpack(f">{segs}H", data[range_at: range_at + 2 * segs])
        for s in range(segs):
            for c in range(starts[s], ends[s] + 1):
                if c == 0xFFFF:
                    continue
                if offsets[s] == 0:
                    glyph = (c + deltas[s]) & 0xFFFF
                else:
                    gi = range_at + 2 * s + offsets[s] + 2 * (c - starts[s])
                    glyph = struct.unpack(">H", data[gi: gi + 2])[0]
                    glyph = (glyph + deltas[s]) & 0xFFFF if glyph else 0
                table[c] = glyph
        return table

    def width(self, text, size):
        units = sum(self.advances[min(self.glyph.get(ord(ch), 0), len(self.advances) - 1)] for ch in text)
        return units * size / self.units


def wrap(metrics, text, size, width):
    """Greedy wrap, then rebalance so the last line isn't a lonely word."""
    lines, line = [], ""
    for word in text.split():
        trial = f"{line} {word}".strip()
        if line and metrics.width(trial, size) > width:
            lines.append(line)
            line = word
        else:
            line = trial
    lines.append(line)
    if len(lines) > 1 and len(lines[-1].split()) == 1:
        prev = lines[-2].split()
        moved = f"{prev[-1]} {lines[-1]}"
        if metrics.width(moved, size) <= width and len(prev) > 2:
            lines[-2], lines[-1] = " ".join(prev[:-1]), moved
    return lines


# ---------- drawing ----------

def label(x, y, text, size, fill, tracking=3.0, anchor="start", weight=500):
    return (f'<text x="{x}" y="{y}" font-family="Lexend" font-weight="{weight}" font-size="{size}" '
            f'letter-spacing="{tracking}" text-anchor="{anchor}" fill="{fill}">{escape(text)}</text>\n')


def serif(x, y, text, size, family):
    # Quote the family: an unquoted name with a bare number ("Source Serif 4") is invalid CSS and falls back.
    return (f'<text x="{x}" y="{y}" font-family="&apos;{family}&apos;, serif" font-size="{size}" '
            f'fill="{T["text"]}">{escape(text)}</text>\n')


def rule(x, y, length, color, width=2):
    return f'<line x1="{x}" y1="{y}" x2="{x + length}" y2="{y}" stroke="{color}" stroke-width="{width}"/>\n'


def font_faces():
    """Embed the fonts so the SVG renders the same anywhere (they are OFL licensed; see scripts/fonts)."""
    out = ""
    for family, weight, file in FACES:
        data = base64.b64encode((FONTS / file).read_bytes()).decode()
        out += f"@font-face{{font-family:'{family}';font-weight:{weight};src:url(data:font/ttf;base64,{data}) format('truetype')}}"
    return out


def page(body, number, footer=True):
    grain = (
        '<filter id="grain" x="0" y="0" width="100%" height="100%">'
        '<feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="3" seed="7" stitchTiles="stitch"/>'
        '<feColorMatrix type="matrix" values="0 0 0 0 0.45  0 0 0 0 0.42  0 0 0 0 0.40  0 0 0 0.9 0"/>'
        "</filter>"
    )
    foot = (
        rule(PAD, H - PAD - 46, W - 2 * PAD, T["rule"], 1.5)
        + label(PAD, H - PAD, SITE, 20, T["muted"], tracking=0.6, weight=400)
        + label(W - PAD, H - PAD, f"{number} / 2", 20, T["muted"], tracking=1.5, anchor="end", weight=400)
    ) if footer else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">\n'
        "<!-- Generated by scripts/make_card.py from STATE_MACHINE.md. Edit that file, not this one. -->\n"
        f"<defs><style>{font_faces()}</style>{grain}</defs>\n"
        f'<rect width="{W}" height="{H}" fill="{T["background"]}"/>\n'
        + f'<rect width="{W}" height="{H}" filter="url(#grain)" opacity="{T["grain"]}" style="mix-blend-mode:{T["grain_blend"]}"/>\n'
        + body + foot + "</svg>\n"
    )


def front_svg(front, m):
    width = W - 2 * PAD
    size = 84
    while max(m["display"].width(plain(l), size) for l in front) > width:
        size -= 1
    lead = round(size * 1.3)
    top = (H - lead * (len(front) - 1)) / 2 + size * 0.3
    body = label(PAD, PAD + 18, "OLD GROWTH", 22, T["label"], tracking=4.5)
    body += rule(PAD, PAD + 52, 56, T["label"])
    for i, line in enumerate(front):
        body += serif(PAD, round(top + i * lead), plain(line), size, DISPLAY[0])
    return page(body, 1, footer=False)  # the front is the name and four lines, nothing else


def back_svg(back, m):
    width = W - 2 * PAD
    head = PAD + 18
    first = head + 104
    bottom = H - PAD - 46 - 40
    for size in range(36, 22, -1):
        lead, label_gap, gap = round(size * 1.38), round(size * 1.3), round(size * 1.0)
        blocks = []
        for name, text in back:
            text = plain(text).replace("Go to layer 3.", "Open the full machine (link below).")
            blocks.append((name, wrap(m["text"], text[0].upper() + text[1:], size, width)))
        # Height from the first label's baseline to the last body line's baseline.
        total = sum(label_gap + lead * (len(lines) - 1) for _, lines in blocks) + gap * (len(blocks) - 1) + lead * (len(blocks) - 1) * 0
        total += sum(gap for _ in blocks[:-1])
        if first + total <= bottom:
            break
    body = label(PAD, head, "DECIDE IN SIX STEPS", 22, T["label"], tracking=4.5)
    body += rule(PAD, head + 34, 56, T["label"])
    y = first
    for i, (name, lines) in enumerate(blocks, 1):
        body += label(PAD, y, f"{i}   {name.upper()}", 19, T["label"], tracking=3.5)
        y += label_gap
        for k, line in enumerate(lines):
            body += serif(PAD, y, line, size, TEXT[0])
            if k < len(lines) - 1:
                y += lead
        y += gap * 2
    return page(body, 2)


# ---------- the text snippet ----------

def snippet(front, back):
    steps = "\n".join(f"{i}. **{name}:** {body}" for i, (name, body) in enumerate(back, 1))
    return f"""<!-- Generated by scripts/make_card.py from STATE_MACHINE.md. Edit that file, not this one. -->
## Old Growth: how to decide

Use this card whenever the person asks you to decide, choose, buy, evaluate, keep or cut anything: a purchase, a subscription, a tool, a codebase, a job, a habit, a plan. Open with the goal you read, so they can correct it.

**Remember:** {" ".join(front)}

**Decide:**
{steps}

Layer 3, the full machine for edge cases: {REPO_URL}/blob/main/STATE_MACHINE.md
"""


# ---------- the page ----------

# An oldgrowth is not a tree, it is a stand: three separate trees at different heights whose broad, spreading
# crowns overlap, as neighbouring crowns do in an old forest, while each keeps its own lobed silhouette and
# trunk. The uneven top reads as a treeline, not a cloud; the ground line holds the trunks, so they don't read
# as rain. Drawn solid, because at 16px only a solid silhouette survives.
TREES = ('<ellipse cx="3.6" cy="13.4" rx="3.6" ry="3"/><ellipse cx="10" cy="13.4" rx="3.6" ry="3"/>'
         '<ellipse cx="6.8" cy="13.6" rx="3.4" ry="2.9"/><ellipse cx="6.8" cy="9.6" rx="4.4" ry="3.4"/>'
         '<ellipse cx="12.2" cy="10.1" rx="3.8" ry="3.2"/><ellipse cx="19.8" cy="10.1" rx="3.8" ry="3.2"/>'
         '<ellipse cx="16" cy="10.4" rx="3.6" ry="3.1"/><ellipse cx="16" cy="6" rx="4.8" ry="3.8"/>'
         '<ellipse cx="22" cy="13.6" rx="3.6" ry="3"/><ellipse cx="28.4" cy="13.6" rx="3.6" ry="3"/>'
         '<ellipse cx="25.2" cy="13.8" rx="3.4" ry="2.9"/><ellipse cx="25.2" cy="9.8" rx="4.4" ry="3.4"/>'
         '<path d="M5.5 14.2h2.6v13.4H5.5zM14.7 11.2h2.6v16.4h-2.6zM23.9 14.4h2.6v13.2H23.9z"/>'
         '<rect x="0.6" y="27.2" width="30.8" height="2.6" rx="1.3"/>')
# For browsers that take an SVG icon: transparent, and the colour follows the reader's theme.
FAVICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">'
           f'<style>*{{fill:{THEMES["light"]["label"]}}}@media (prefers-color-scheme:dark){{*{{fill:{THEMES["dark"]["label"]}}}}}</style>'
           + TREES + '</svg>\n')
# For everything else (favicon.ico, the home-screen icon): a PNG can't follow the theme, so the trees sit on
# a paper tile, which reads on light and dark tab bars alike.
TILE = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">'
        f'<rect width="32" height="32" rx="7" fill="{THEMES["light"]["background"]}"/>'
        f'<g transform="translate(4 4.4) scale(.75)" fill="{THEMES["light"]["label"]}">' + TREES + '</g></svg>\n')


SITE_TEMPLATE = """<!DOCTYPE html>
<!-- Generated by scripts/make_card.py from STATE_MACHINE.md and EXAMPLES.md. Edit those files, not this one. -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Old Growth</title>
<meta name="description" content="__DESC__">
<meta name="theme-color" content="__BG_LIGHT__" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="__BG_DARK__" media="(prefers-color-scheme: dark)">
<meta property="og:title" content="Old Growth">
<meta property="og:description" content="__DESC__">
<meta property="og:image" content="__OG_IMAGE__">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.ico" sizes="32x32">\n<link rel="icon" href="favicon.svg" type="image/svg+xml">\n<link rel="apple-touch-icon" href="apple-touch-icon.png">
<style>
__FONTS__
:root{color-scheme:light dark;__LIGHT__}
@media (prefers-color-scheme:dark){:root{__DARK__}}
*{box-sizing:border-box;margin:0;padding:0}
[hidden]{display:none!important}
html,body{height:100%;overflow:hidden;overscroll-behavior:none}
body{position:fixed;inset:0;background:var(--bg);color:var(--text);-webkit-font-smoothing:antialiased;-webkit-tap-highlight-color:transparent;
  --pad:clamp(22px,7.7vmin,104px)}
.grain{position:fixed;inset:0;width:100%;height:100%;pointer-events:none;opacity:var(--grain);mix-blend-mode:var(--blend);z-index:1}
/* Two pages, each exactly one screen; the scroll between them snaps, so you see all of one or all of the other. */
.pages{position:absolute;inset:0;overflow-x:hidden;overflow-y:auto;scroll-snap-type:y mandatory;overscroll-behavior:none;scrollbar-width:none}
.pages::-webkit-scrollbar{display:none}
.page{position:relative;height:100%;overflow:hidden;scroll-snap-align:start;scroll-snap-stop:always;display:grid;grid-template-columns:1fr;grid-template-rows:100%;
  padding:env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left)}
.face{grid-area:1/1;display:flex;flex-direction:column;min-width:0;min-height:0;overflow:hidden;padding:var(--pad);transition:opacity .5s ease}
.face[inert]{opacity:0}
.label{font:500 max(11px,calc(var(--pad)*.21))/1 Lexend,sans-serif;letter-spacing:.21em;text-transform:uppercase;color:var(--label)}
.rule{width:max(28px,calc(var(--pad)*.54));height:2px;background:var(--label);margin-top:max(12px,calc(var(--pad)*.32));flex:none}
.lines{flex:1;display:flex;flex-direction:column;justify-content:safe center;white-space:nowrap;
  font-family:'Source Serif 4 Display',serif;font-size:calc(var(--fs,40)*1px);line-height:1.3}
.steps{flex:1;display:flex;flex-direction:column;justify-content:safe center;gap:calc(var(--fs,18)*.95px);list-style:none;
  font-family:'Source Serif 4',serif;font-size:calc(var(--fs,18)*1px);line-height:1.38;padding-top:calc(var(--pad)*.4)}
.steps b{display:block;font:500 .54em/1 Lexend,sans-serif;letter-spacing:.17em;text-transform:uppercase;color:var(--label);margin-bottom:.5em}
.steps b span{margin-right:.9em}
.steps strong{font-weight:inherit;color:var(--label)}
.foot{flex:none;display:flex;justify-content:space-between;align-items:flex-end;gap:1em;
  font:400 max(12px,calc(var(--pad)*.19))/1 Lexend,sans-serif;letter-spacing:.03em;color:var(--muted)}
.foot button{color:inherit;font:inherit;letter-spacing:inherit;background:none;border:0;cursor:pointer;text-decoration:none;padding:.5em 0;
  display:inline-flex;align-items:center;gap:.45em}
.foot button:hover{color:var(--text)}
.foot svg{width:1.1em;height:1.1em;flex:none}
.foot .nav{display:flex;gap:1.6em}
.steps a{color:inherit;text-decoration:underline;text-decoration-color:var(--label);text-decoration-thickness:1.5px;text-underline-offset:.18em}
.steps a:hover{text-decoration-thickness:2.5px}
:focus-visible{outline:2px solid var(--label);outline-offset:4px;border-radius:2px}
/* Examples: one at a time, chosen from the list (wide) or with previous and next (narrow). */
.ex-nav{display:none}
.names{flex:1;display:flex;flex-direction:column;justify-content:safe center;list-style:none;white-space:nowrap;
  font-family:'Source Serif 4 Display',serif;font-size:calc(var(--fs,30)*1px);line-height:1.5}
.names button{font:inherit;color:var(--muted);background:none;border:0;cursor:pointer;text-align:left;padding:0}
.names button:hover,.names button[aria-current=true]{color:var(--text)}
.names small{font:500 .36em/1 Lexend,sans-serif;letter-spacing:.17em;text-transform:uppercase;color:var(--label);margin-left:1.1em;vertical-align:.45em}
.ex-main{flex:1;display:flex;flex-direction:column;justify-content:safe center;min-height:0}
.ex-title{font:400 calc(var(--fs,18)*1.75px)/1.15 'Source Serif 4 Display',serif;padding-top:calc(var(--pad)*.4)}
.ex-verdict{font:500 calc(var(--fs,18)*.6px)/1.3 Lexend,sans-serif;letter-spacing:.17em;text-transform:uppercase;color:var(--label);margin-top:.9em}
.ex .steps{flex:none;padding-top:calc(var(--fs,18)*1.5px);gap:calc(var(--fs,18)*.8px)}
@media (min-aspect-ratio:5/4) and (min-width:900px){
  .page{grid-template-columns:1fr 1fr}
  .back,.ex{grid-area:1/2;border-left:1.5px solid var(--rule)}
  .face[inert]{opacity:1}
  .flip,.front .down,.ex .up{visibility:hidden}
  .ex-nav{display:flex}
}
@media (prefers-reduced-motion:reduce){.face{transition:none}}
</style>
</head>
<body>
<svg class="grain" aria-hidden="true"><filter id="grain" x="0" y="0" width="100%" height="100%">__GRAIN__</filter><rect width="100%" height="100%" filter="url(#grain)"/></svg>
<main class="pages">
<div class="page" id="card">
<section class="face front" id="front" aria-label="The four lines">
<h1 class="label">Old Growth</h1><div class="rule"></div>
<p class="lines" data-fit>__LINES__</p>
<div class="foot"><button class="flip" type="button" aria-controls="back">The six steps</button><button class="down" type="button">Examples__DOWN__</button></div>
</section>
<section class="face back" id="back" aria-label="Decide in six steps" inert>
<h2 class="label">Decide in six steps</h2><div class="rule"></div>
<ol class="steps" data-fit>__STEPS__</ol>
<div class="foot"><button class="flip" type="button" aria-controls="front">The four lines</button><button class="down" type="button">Examples__DOWN__</button></div>
</section>
</div>
<div class="page" id="examples">
<nav class="face ex-nav" aria-label="Examples">
<h2 class="label">Examples</h2><div class="rule"></div>
<ol class="names" data-fit>__NAMES__</ol>
<div class="foot"><button class="up" type="button">__UP__The card</button></div>
</nav>
__EXAMPLES__
</div>
</main>
<script>
// No scroll inside a page: each face's type is sized to fit its box, like the card generator does.
const pages = document.querySelector(".pages");
const card = document.getElementById("card"), examples = document.getElementById("examples");
const faces = {front: document.getElementById("front"), back: document.getElementById("back")};
const nav = document.querySelector(".ex-nav");
const exs = [...document.querySelectorAll(".ex")], names = [...document.querySelectorAll(".names button")];
const wide = matchMedia("(min-aspect-ratio:5/4) and (min-width:900px)");
const smooth = matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth";
let showing = "front", ex = 0;

function fits(face) {
  // Measure the text block, not the face: a face's scroll width ignores its right padding.
  const body = face.querySelector("[data-fit]");
  // Check the region too: text overflowing it can hide in the footer and padding without growing the face.
  return face.scrollHeight <= face.clientHeight + 1 && body.scrollHeight <= body.clientHeight + 1 && body.scrollWidth <= body.clientWidth + 1;
}
function fit(face, cap) {
  let lo = 6, hi = cap;
  for (let i = 0; i < 18; i++) {
    const mid = (lo + hi) / 2;
    face.style.setProperty("--fs", mid);
    if (fits(face)) lo = mid; else hi = mid;
  }
  face.style.setProperty("--fs", lo);
}
function fitAll() {
  // The front's four lines take at most about 60% of the face, as on the card; the back fills its face.
  fit(faces.front, faces.front.clientHeight * 0.115);
  fit(faces.back, 64);
  if (wide.matches) fit(nav, nav.clientHeight * 0.06);
  fit(exs[ex], 30);
}
function show(which) {
  showing = which;
  history.replaceState(null, "", which === "back" ? "#steps" : location.pathname + location.search);
  const both = wide.matches;
  faces.front.inert = !both && which !== "front";
  faces.back.inert = !both && which !== "back";
  const flip = faces[which].querySelector(".flip");
  if (!both && document.activeElement && document.activeElement.classList.contains("flip")) flip.focus({preventScroll: true});
}
function setEx(i) {
  ex = (i + exs.length) % exs.length;
  exs.forEach((a, k) => a.hidden = k !== ex);
  names.forEach((b, k) => b.setAttribute("aria-current", k === ex));
  fit(exs[ex], 30);
}
const toggle = () => show(showing === "front" ? "back" : "front");
const go = page => page.scrollIntoView({behavior: smooth});
const onExamples = () => pages.scrollTop > pages.clientHeight / 2;

document.querySelectorAll(".flip").forEach(b => b.addEventListener("click", e => { e.stopPropagation(); toggle(); }));
document.querySelectorAll(".down").forEach(b => b.addEventListener("click", e => { e.stopPropagation(); go(examples); }));
document.querySelectorAll(".up").forEach(b => b.addEventListener("click", e => { e.stopPropagation(); go(card); }));
document.querySelectorAll(".prev").forEach(b => b.addEventListener("click", e => { e.stopPropagation(); setEx(ex - 1); }));
document.querySelectorAll(".next").forEach(b => b.addEventListener("click", e => { e.stopPropagation(); setEx(ex + 1); }));
names.forEach((b, k) => b.addEventListener("click", () => setEx(k)));
card.addEventListener("click", e => { if (!wide.matches && !e.target.closest("a,button")) toggle(); });
examples.addEventListener("click", e => { if (!wide.matches && !e.target.closest("a,button")) setEx(ex + 1); });
addEventListener("keydown", e => {
  if (e.metaKey || e.ctrlKey || e.altKey) return;
  const k = e.key;
  if (["ArrowDown", "PageDown", " "].includes(k) && !onExamples()) { e.preventDefault(); return go(examples); }
  if (["ArrowUp", "PageUp"].includes(k) && onExamples()) { e.preventDefault(); return go(card); }
  if (onExamples()) {
    if (k === "ArrowRight") setEx(ex + 1);
    if (k === "ArrowLeft") setEx(ex - 1);
    if (k === "Escape") go(card);
  } else if (!wide.matches) {
    if (k === "ArrowRight") show("back");
    if (k === "ArrowLeft" || k === "Escape") show("front");
  }
});
const io = new IntersectionObserver(entries => entries.forEach(e => {
  if (!e.isIntersecting) return;
  if (e.target === examples) history.replaceState(null, "", "#examples"); else show(showing);
}), {root: pages, threshold: 0.6});
[card, examples].forEach(p => io.observe(p));
wide.addEventListener("change", () => { show(showing); fitAll(); });
new ResizeObserver(fitAll).observe(pages);
if (location.hash === "#steps") showing = "back";
document.fonts.ready.then(() => {
  show(showing); setEx(0); fitAll();
  if (location.hash === "#examples") { pages.scrollTop = examples.offsetTop; history.replaceState(null, "", "#examples"); }
});
</script>
</body>
</html>
"""

CHEVRON = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="{d}" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CHEVRONS = {"down": "M4 6.5 8 10.5l4-4", "up": "M4 9.5 8 5.5l4 4", "prev": "M9.5 4 5.5 8l4 4", "next": "M6.5 4l4 4-4 4"}


def cap(text):
    """Uppercase the first letter, even when the text opens with **bold** or *italic* markup."""
    for i, ch in enumerate(text):
        if ch.isalpha():
            return text[:i] + ch.upper() + text[i + 1:]
    return text


def inline(text):
    """The little markdown EXAMPLES.md uses: **bold** and *italic*."""
    text = escape(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", text)


def read_examples():
    """Each '## Name: **verdict**, rest' section with exactly six '- **Step:** text' lines."""
    out = []
    for block in re.split(r"\n## ", (ROOT / "EXAMPLES.md").read_text())[1:]:
        head, _, rest = block.partition("\n")
        m = re.match(r"(.*?): \*\*(.+?)\*\*,? ?(.*)$", head)
        steps = re.findall(r"^- \*\*(\w+):\*\* (.*)$", rest, re.M)
        if m and len(steps) == 6:
            verdict = m.group(2) + (f", {m.group(3)}" if m.group(3) else "")
            out.append((m.group(1).replace('"', ""), verdict, steps))
    return out


def site_html(front, back, examples):
    """Two pages that never scroll inside: the card (both faces side by side when wide, one at a time when
    narrow), and beneath it the worked examples, one at a time. The scroll between the pages snaps."""
    def tokens(t):
        return (f"--bg:{t['background']};--text:{t['text']};--label:{t['label']};--muted:{t['muted']};"
                f"--rule:{t['rule']};--grain:{t['grain']};--blend:{t['grain_blend']}")
    icon = {k: CHEVRON.format(d=d) for k, d in CHEVRONS.items()}
    machine = f"{REPO_URL}/blob/main/STATE_MACHINE.md"
    steps = ""
    for i, (name, text) in enumerate(back, 1):
        text = plain(text)
        text = escape(text[0].upper() + text[1:]).replace("Go to layer 3.", f'<a href="{machine}">Open the full machine.</a>')
        steps += f"<li><b><span>{i}</span>{escape(name)}</b>{text}</li>"
    names, articles = "", ""
    for k, (name, verdict, ex_steps) in enumerate(examples):
        names += (f'<li><button type="button" aria-controls="ex-{k + 1}" aria-current="{str(k == 0).lower()}">'
                  f"{escape(name)}<small>{escape(verdict.split(',')[0])}</small></button></li>")
        items = "".join(f"<li><b><span>{i}</span>{escape(s)}</b>{inline(cap(t))}</li>" for i, (s, t) in enumerate(ex_steps, 1))
        articles += (
            f'<article class="face ex" id="ex-{k + 1}" aria-label="{escape(name)}"{"" if k == 0 else " hidden"}>'
            f'<p class="label">Example {k + 1} of {len(examples)}</p><div class="rule"></div>'
            f'<div class="ex-main" data-fit><h3 class="ex-title">{escape(name)}</h3><p class="ex-verdict">{escape(verdict)}</p>'
            f'<ol class="steps">{items}</ol></div>'
            f'<div class="foot"><button class="up" type="button">{icon["up"]}The card</button>'
            f'<span class="nav"><button class="prev" type="button">{icon["prev"]}Previous</button>'
            f'<button class="next" type="button">Next{icon["next"]}</button></span></div></article>\n')
    grain = ('<feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="3" seed="7" stitchTiles="stitch"/>'
             '<feColorMatrix type="matrix" values="0 0 0 0 0.45  0 0 0 0 0.42  0 0 0 0 0.40  0 0 0 0.9 0"/>')
    fills = {
        "__FONTS__": font_faces(), "__LIGHT__": tokens(THEMES["light"]), "__DARK__": tokens(THEMES["dark"]),
        "__BG_LIGHT__": THEMES["light"]["background"], "__BG_DARK__": THEMES["dark"]["background"],
        "__DESC__": escape(" ".join(plain(l) for l in front)), "__LINES__": "<br>".join(escape(plain(l)) for l in front),
        "__STEPS__": steps, "__NAMES__": names, "__EXAMPLES__": articles.rstrip(), "__GRAIN__": grain,
        "__DOWN__": icon["down"], "__UP__": icon["up"],
        "__OG_IMAGE__": REPO_URL.replace("github.com", "raw.githubusercontent.com") + "/main/card/front-light.jpg",
    }
    page = SITE_TEMPLATE
    for key, value in fills.items():
        page = page.replace(key, value)
    return page


# ---------- main ----------

def find_browser():
    return os.environ.get("BROWSER_BIN") or next((b for b in BROWSERS if Path(b).exists()), None) or shutil.which("chromium")


def render_icons(tile_svg):
    """favicon.ico (16, 32, 48) and apple-touch-icon.png (180), rendered from the paper tile."""
    browser = find_browser()
    if not browser or not (shutil.which("sips") or shutil.which("magick")):
        print("skipped favicon.ico and apple-touch-icon.png: needs a Chromium-based browser and sips or magick")
        return
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        page = d / "tile.html"
        page.write_text('<!DOCTYPE html><html><body style="margin:0">'
                        + tile_svg.replace("<svg ", '<svg width="512" height="512" style="display:block" ', 1) + "</body></html>")
        big = d / "tile.png"
        sandbox = ["--no-sandbox"] if os.environ.get("CI") else []
        subprocess.run([browser, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        "--default-background-color=00000000", *sandbox, f"--user-data-dir={d / 'profile'}",
                        "--window-size=512,512", f"--screenshot={big}", page.as_uri()],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)

        def scaled(size):
            out = d / f"{size}.png"
            cmd = (["sips", "-z", str(size), str(size), str(big), "--out", str(out)] if shutil.which("sips")
                   else ["magick", str(big), "-resize", f"{size}x{size}", str(out)])
            subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return out.read_bytes()

        # An ICO file may hold PNG images directly: a 6-byte header, a 16-byte entry per image, then the images.
        images = [(n, scaled(n)) for n in (16, 32, 48)]
        head = struct.pack("<HHH", 0, 1, len(images))
        entries, data, offset = b"", b"", 6 + 16 * len(images)
        for n, png in images:
            entries += struct.pack("<BBBBHHII", n, n, 0, 0, 1, 32, len(png), offset + len(data))
            data += png
        (ROOT / "site" / "favicon.ico").write_bytes(head + entries + data)
        (ROOT / "site" / "apple-touch-icon.png").write_bytes(scaled(180))
    print("wrote site/favicon.ico")
    print("wrote site/apple-touch-icon.png")



def render_png(svg_path):
    """Render with a headless Chromium browser, which honors the embedded fonts."""
    browser = find_browser()
    if not browser:
        print(f"skipped {svg_path.with_suffix('.png').name}: set BROWSER_BIN to a Chromium-based browser to render PNGs")
        return
    png = svg_path.with_suffix(".png")
    with tempfile.TemporaryDirectory() as profile:
        sandbox = ["--no-sandbox"] if os.environ.get("CI") else []
        subprocess.run([browser, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2", *sandbox, f"--user-data-dir={profile}",
                        f"--window-size={W},{H}", f"--screenshot={png}", svg_path.as_uri()],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
    jpg = png.with_suffix(".jpg")
    # JPEG keeps the grain small on disk (PNG would be ~5 MB); fall back to PNG if no converter.
    for cmd in (["sips", "-s", "format", "jpeg", "-s", "formatOptions", "90", str(png), "--out", str(jpg)],
                ["magick", str(png), "-quality", "90", str(jpg)], ["convert", str(png), "-quality", "90", str(jpg)]):
        if shutil.which(cmd[0]):
            subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            png.unlink()
            print(f"wrote {jpg.relative_to(ROOT)}")
            return
    print(f"wrote {png.relative_to(ROOT)}")


def main():
    front, back = read_layers()
    m = {"display": Metrics(FONTS / DISPLAY[1]), "text": Metrics(FONTS / TEXT[1])}
    outputs = {ROOT / "snippet.md": snippet(front, back), ROOT / "site" / "index.html": site_html(front, back, read_examples()),
               ROOT / "site" / "favicon.svg": FAVICON}
    for mode, theme in THEMES.items():
        T.clear()
        T.update(theme)
        outputs[OUT / f"front-{mode}.svg"] = front_svg(front, m)
        outputs[OUT / f"back-{mode}.svg"] = back_svg(back, m)
    if "--check" in sys.argv:
        stale = [p.name for p, body in outputs.items() if not p.exists() or p.read_text() != body]
        if stale:
            sys.exit(f"Out of date: {', '.join(stale)}. Run: python3 scripts/make_card.py")
        print("Card outputs are current.")
        return
    OUT.mkdir(exist_ok=True)
    (ROOT / "site").mkdir(exist_ok=True)
    for p, body in outputs.items():
        p.write_text(body)
        print(f"wrote {p.relative_to(ROOT)}")
        if p.suffix == ".svg" and p.parent == OUT:
            render_png(p)
    render_icons(TILE)


if __name__ == "__main__":
    main()
