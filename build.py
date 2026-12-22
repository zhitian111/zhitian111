"""Generate standalone images for the GitHub profile README."""
from base64 import b64encode
from html import escape
import json
from pathlib import Path
from sections import sections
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


def terminal(data):
    rows = [prompt(117, "whoami"),
            label(data["name"], 197, 76, weight=800),
            label(data["intro"], 245, 39),
            prompt(326, "ls ~/projects")]
    y = 326
    for project in data["projects"]:
        y += 48
        rows.append(label(project, y))
    y += 79
    rows.append(prompt(y, "cat skills.toml"))
    for key, values in data["skills"].items():
        y += 49
        line = key + " = " + json.dumps(values, ensure_ascii=False)
        parts = label(line, y).split("&quot;")
        for i in range(1, len(parts), 2):
            parts[i] = '<tspan fill="#98f5c7">&quot;' + parts[i] + '&quot;</tspan>'
        rows.append("".join(parts))
    rows.append(prompt(y + 80))
    height = y + 126
    return f"""
    <rect width="928" height="{height}" rx="26" fill="#070b23" fill-opacity=".81"
          stroke="#b8a8ff" stroke-opacity=".8" stroke-width="3"/>
    <path d="M1 58H927" stroke="#aaa2e5" stroke-opacity=".6" stroke-width="2"/>
    <circle cx="41" cy="29" r="9" fill="#ff72bd"/>
    <circle cx="74" cy="29" r="9" fill="#71f5fc"/>
    <circle cx="107" cy="29" r="9" fill="#afa3f9"/>
    <g text-anchor="middle">{label(data['title'], 39, 30, '#89efff', 464, 650, 600)}</g>
    {''.join(rows)}""", height


def lights():
    points = [(1070,38), (1216,112), (1041,120), (1540,61), (1005,37),
              (1104,367), (1252,451), (1639,434), (1045,515), (1080,568)]
    for i, (x, y) in enumerate(points):
        yield f'<circle class="pulse" style="animation-delay:-{i*.73}s" cx="{x}" cy="{y}" r="4" fill="white"/>'
    for x, y, radius in [(1179,335,104), (1179,436,83), (1446,354,24)]:
        yield f'<circle class="pulse" cx="{x}" cy="{y}" r="{radius}" fill="url(#neon)"/>'


def render(data, photo, mobile):
    panel, height = terminal(data)
    scale = min(1, 826 / height)
    w, h = (992, 680 + height) if mobile else (1672, 941)
    wallpaper = "translate(-680 0)" if mobile else "translate(0 0)"
    position = "translate(32 643)" if mobile else f"translate(56 {(h-height*scale)/2}) scale({scale})"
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
<rect width="100%" height="100%" fill="#11132d"/>
<g transform="{wallpaper}">
<image width="1672" height="941" xlink:href="data:image/jpeg;base64,{photo}"/>
{''.join(lights())}
</g>
{'<rect y="650" width="992" height="291" fill="url(#fade)"/>' if mobile else ''}
<g transform="{position}">{panel}</g>
</svg>
"""


if __name__ == "__main__":
    data = json.loads((ROOT / "profile.json").read_text(encoding="utf-8"))
    photo = b64encode((ASSETS / "rooftop.jpg").read_bytes()).decode()
    for mobile in (False, True):
        name = "mobile.svg" if mobile else "overview.svg"
        (ASSETS / name).write_text(render(data, photo, mobile), encoding="utf-8")

    skills = [f"{key}: {', '.join(values)}" for key, values in data["skills"].items()]
    alt = " · ".join([data["name"], data["intro"], *data["projects"], *skills])
    picture = f"""<picture>
  <source media="(max-width: 767px)" srcset="./assets/mobile.svg">
  <img width="100%" src="./assets/overview.svg" alt="{escape(alt)}">
</picture>
"""
    snapshot = json.loads((ROOT / "github.json").read_text(encoding="utf-8"))
    readme = picture + "\n" + "\n\n".join(sections(data, snapshot, ASSETS)) + "\n"
    (ROOT / "README.md").write_text(readme, encoding="utf-8")
    template = (ROOT / "preview.template.html").read_text(encoding="utf-8")
    preview = picture + "\n".join(panels(data, snapshot))
    (ROOT / "preview.html").write_text(template.replace("<!-- PROFILE -->", preview), encoding="utf-8")
