"""Generate standalone images for the GitHub profile README."""
from collections import defaultdict
from base64 import b64encode
from html import escape
import json
from pathlib import Path
from sections import sections, language_panel
from preview import panels
from unicodedata import east_asian_width

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"


def label(value, y, size=38, color="#f2f3ff", x=54, limit=816, weight=500):
    # Reserve two columns for CJK glyphs. Keep both layouts inside the frame.
    columns = sum(2 if east_asian_width(c) in "WF" else 1 for c in value)
    size = min(size, int(limit / (.635 * max(columns, 1))))
    if size < 27 or not value.strip() or '\n' in value:
        raise ValueError(f"Expected a short, non-empty line: {value!r}")
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
            f'fill="{color}">{escape(value)}</text>')


def prompt(y, command=""):
    arrow = f'<path transform="translate(54 {y-29})" fill="#ff72bd" d="M0 0h13l12 15-12 15H0l12-15Z"/>'
    if command:
        return arrow + label(command, y, 43, "#74f4ff", 102, 770, 700)
    return arrow + f'<rect class="cursor" x="103" y="{y-34}" width="22" height="39" fill="#73faff"/>'


def water_mark():
    """Render a small pixel-art drop without a font or external image."""
    sprite = [
        ".......a.......",
        "......aaa......",
        "......aab......",
        ".....aaaab.....",
        "....aaaaabb....",
        "...aawaaaabb...",
        "..aawwaaaabbb..",
        "..awwaaaaabbb..",
        ".aawaaaaaabbbc.",
        ".awwaaaaabbbbc.",
        ".awaaaaabbbbbc.",
        ".aaaaabbbbbccc.",
        ".bbbbbbbbcccdc.",
        "..ccbbbcccddd..",
        "..dccccccdddd..",
        "...ddddddddd...",
        ".....ddddd.....",
    ]
    colors = dict(w="#edfbff", a="#7dfaff", b="#4ec8ff", c="#6393fd", d="#9574ed")
    paths = defaultdict(list)
    for y, row in enumerate(sprite):
        for x, pixel in enumerate(row):
            if pixel != ".":
                paths[pixel].append(f"M{x} {y}h1v1h-1Z")
    return '<g transform="translate(47 282) scale(11)" shape-rendering="crispEdges">' + "".join(
        f'<path fill="{colors[c]}" d="{"".join(segments)}"/>' for c, segments in paths.items()
    ) + '</g>'


def terminal(data):
    rows = [prompt(116, "whoami"),
            label(data["name"], 194, 76, weight=800),
            prompt(255, "fastfetch"), water_mark()]
    for i, (key, value) in enumerate(data["fetch"].items()):
        y = 313 + 51*i
        rows.append(label(key, y, 36, "#c7abff", 239, 155, 700))
        rows.append(label(value, y, 37, x=417, limit=488))
    for i, color in enumerate(("#ff77b8", "#ffc48a", "#93efc7", "#73edff", "#89afff", "#c7abff")):
        rows.append(f'<rect x="{239+i*49}" y="490" width="46" height="18" fill="{color}"/>')
    rows.append(prompt(530))
    height = 566
    return f"""
    <rect width="928" height="{height}" rx="19" fill="#060920" fill-opacity=".85"
          stroke="#b8a8ff" stroke-opacity=".45" stroke-width="2"/>
    <path d="M1 58H927" stroke="#aaa2e5" stroke-opacity=".6" stroke-width="2"/>
    <circle cx="41" cy="29" r="9" fill="#ff72bd"/>
    <circle cx="74" cy="29" r="9" fill="#71f5fc"/>
    <circle cx="107" cy="29" r="9" fill="#afa3f9"/>
    <g text-anchor="middle">{label(data['title'], 39, 30, '#89efff', 437, 550, 600)}</g>
    <g transform="translate(760 17)" stroke="#97e6c9" stroke-width="3" fill="none">
      <path d="M5 6V24M5 18Q29 18 29 6"/><circle cx="5" cy="4" r="4"/><circle cx="29" cy="4" r="4"/><circle cx="5" cy="25" r="4"/>
    </g>
    {label('main', 40, 28, '#97e6c9', 807)}
    {''.join(rows)}""", height


def lights():
    points = [(1070,165), (1216,205), (1041,240), (1540,170), (1005,145),
              (1104,367), (1252,451), (1639,434), (1045,515), (1080,568)]
    for i, (x, y) in enumerate(points):
        yield f'<circle class="pulse" style="animation-delay:-{i*.73}s" cx="{x}" cy="{y}" r="4" fill="white"/>'
    for x, y, radius in [(1179,335,104), (1179,436,83), (1446,354,24)]:
        yield f'<circle class="pulse" cx="{x}" cy="{y}" r="{radius}" fill="url(#neon)"/>'


def render(data, photo, mobile):
    panel, height = terminal(data)
    w, h = (992, 1140) if mobile else (1672, 680)
    wallpaper = "translate(-680 -104)" if mobile else "translate(0 -119)"
    position = "translate(32 533)" if mobile else f"translate(62 {(h-height)/2})"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
 viewBox="0 0 {w} {h}" font-family="JetBrains Mono, Menlo, Consolas, monospace">
<title>{escape(data['name'])} · Tokyo Night</title>
<style>
@keyframes blink {{50% {{opacity:0}}}}
@keyframes breathe {{0%,100% {{opacity:.12}} 50% {{opacity:.92}}}}
.cursor {{animation:blink 1.25s steps(1,end) infinite}}
.pulse {{animation:breathe 5s ease-in-out infinite}}
@media (prefers-reduced-motion:reduce) {{.cursor,.pulse {{animation:none}} .pulse {{opacity:.35}}}}
</style>
<defs>
<radialGradient id="neon"><stop stop-color="#ff79d0" stop-opacity=".68"/><stop offset="1" stop-color="#ff38a4" stop-opacity="0"/></radialGradient>
<linearGradient id="fade" x2="0" y2="1"><stop stop-color="#11132d" stop-opacity="0"/><stop offset="1" stop-color="#11132d"/></linearGradient>
</defs>
<clipPath id="outline"><rect width="100%" height="100%" rx="20"/></clipPath>
<g clip-path="url(#outline)">
<rect width="100%" height="100%" fill="#11132d"/>
<g transform="{wallpaper}">
<image width="1672" height="941" xlink:href="data:image/jpeg;base64,{photo}"/>
{''.join(lights())}
</g>
{'<rect y="535" width="992" height="302" fill="url(#fade)"/>' if mobile else ''}
<g transform="{position}">{panel}</g></g>
</svg>
"""


if __name__ == "__main__":
    data = json.loads((ROOT / "profile.json").read_text(encoding="utf-8"))
    photo = b64encode((ASSETS / "rooftop.jpg").read_bytes()).decode()
    for mobile in (False, True):
        name = "mobile.svg" if mobile else "overview.svg"
        (ASSETS / name).write_text(render(data, photo, mobile), encoding="utf-8")

    alt = escape(data["name"] + " · " + data["intro"] + " · fastfetch · " + " · ".join(data["fetch"].values()))
    picture = f"""<picture>
  <source media="(max-width: 767px)" srcset="./assets/mobile.svg">
  <img width="100%" src="./assets/overview.svg" alt="{alt}">
</picture>"""
    snapshot = json.loads((ROOT / "github.json").read_text(encoding="utf-8"))
    languages = json.loads((ROOT / "languages.json").read_text(encoding="utf-8"))
    panel = language_panel(ASSETS, languages)
    readme = f"<p>{picture}</p>\n\n" + "\n\n".join(sections(data, snapshot, languages, panel)) + "\n"
    (ROOT / "README.md").write_text(readme, encoding="utf-8")
    template = (ROOT / "preview.template.html").read_text(encoding="utf-8")
    preview = picture + "\n" + "\n".join(panels(data, snapshot, panel))
    (ROOT / "preview.html").write_text(template.replace("<!-- PROFILE -->", preview), encoding="utf-8")
