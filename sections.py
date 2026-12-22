"""Shared GitHub README and local preview sections."""
import re
from html import escape
from random import Random
from unicodedata import east_asian_width
from urllib.parse import quote

COLORS = ["#7de9ff", "#f987c9", "#b7a0ff", "#91f4c7"]


def skyline():
    rng = Random(111)
    shapes = []
    for _ in range(48):
        x, y = rng.randrange(900), rng.randrange(90)
        shapes.append(f'<circle cx="{x}" cy="{y}" r="1" fill="#afaef3"/>')
    for depth, color in enumerate(("#463a78", "#151732")):
        for x in range(0, 900, 24):
            top = rng.randrange(68, 117) + depth * 24
            shapes.append(f'<rect x="{x}" y="{top}" width="23" height="110" fill="{color}"/>')
            for y in range(top + 5, 155, 10):
                dx = x + rng.choice((4, 10, 16))
                shapes.append(f'<rect x="{dx}" y="{y}" width="4" height="4" fill="{rng.choice(COLORS)}" opacity=".65"/>')
    return ''.join(shapes)



CYAN, PINK, LILAC, MINT = COLORS
WHITE, DIM = '#edf1ff', '#acb8e0'


def width(text):
    return sum(1 if east_asian_width(c) in 'WF' else .62 for c in text)


def wrap(value, limit):
    line = ''
    for word in re.findall(r'[A-Za-z0-9_./+-]+|.', value):
        if line and width(line + word) > limit and word not in '。！、，？》。':
            yield line.rstrip()
            line = ''
        line += word if line else word.lstrip()
    if line:
        yield line.rstrip()


class Terminal:
    """Draw one window as adjoining strips so GitHub can link each output row."""
    def __init__(self, mobile, title):
        self.w = 680 if mobile else 1100
        self.size = 27 if mobile else 23
        self.rows = []
        self.parts = []
        self.y = 0
        self.add(f'<rect width="100%" height="60" fill="#1a1e3f"/>')
        for i, color in enumerate((PINK, CYAN, LILAC)):
            self.add(f'<circle cx="{34+28*i}" cy="30" r="8" fill="{color}"/>')
        self.text(self.w/2, 38, title, LILAC, 23, anchor='middle')
        self.add(f'<path d="M0 59H{self.w}" stroke="#565881" stroke-width="2"/>')
        self.y = 60

    def add(self, markup):
        self.parts.append(markup)

    def text(self, x, y, value, color=WHITE, size=None, bold=False, anchor='start'):
        size = size or self.size
        self.add(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
                 f'font-weight="{700 if bold else 400}" text-anchor="{anchor}">{escape(value)}</text>')

    def command(self, cmd):
        self.y += 53
        self.add(f'<path transform="translate(32 {self.y-22})" d="M0 0h10l10 12-10 12H0l10-12Z" fill="{PINK}"/>')
        self.text(70, self.y, cmd, CYAN, 30, True)
        self.y += 18

    def note(self, value, x=76):
        for line in wrap(value, (self.w-x-48)/self.size):
            self.y += self.size + 12
            self.text(x, self.y, line)
        self.y += 10

    def cut(self, alt, url=None):
        if url:
            self.text(self.w-34, 41, '↗', LILAC, 29, anchor='end')
        self.rows.append((self.y, ''.join(self.parts), alt, url))
        self.parts = []
        self.y = 0

    def output(self, split):
        # Round the visible block and the optional continuation independently.
        for rows in (self.rows[:split], self.rows[split:]):
            yield from self.block(rows)

    def block(self, rows):
        total = sum(h for h, *_ in rows)
        offset = 0
        for h, body, alt, url in rows:
            frame = f'<rect x="1" y="{1-offset}" width="{self.w-2}" height="{total-2}" rx="20"/>'
            svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {h}"
 font-family="JetBrains Mono, Menlo, Consolas, monospace">
<title>{escape(alt)}</title>
<defs>
<linearGradient id="night" x2="1" y2="0"><stop stop-color="#0b1026"/><stop offset="1" stop-color="#1b1839"/></linearGradient>
<clipPath id="frame">{frame}</clipPath>
</defs>
<g clip-path="url(#frame)"><rect width="100%" height="100%" fill="url(#night)"/>{body}</g>
<g stroke="#7774ad" stroke-width="2" fill="none">{frame}</g>
</svg>"""
            yield svg, alt, url
            offset += h


def windows(p, snap, mobile):
    base = 'https://github.com/' + quote(p['github_user'], safe='')
    title = p['title']
    t = Terminal(mobile, title + '/github')
    t.command('cat about.txt')
    t.note(p['bio'], 34)
    t.command('gh repo list')
    count = sum(len(g['items']) for g in p['collections'])
    stats = [(snap['public_repos'], '公开仓库'), (count, '收录项目'), (len(snap['commits']), '精选提交')]
    for i, (number, label) in enumerate(stats):
        x = 35 + i * (t.w-40)//3
        t.text(x, t.y+48, str(number).zfill(2), COLORS[i], 38, True)
        t.text(x+60, t.y+45, label)
    t.y += 97
    stamp = snap['date'] + ' · 公开仓库含 Fork'
    t.text(34, t.y, '# ' + stamp, DIM)
    t.y += 33
    t.cut(p['bio'] + ' · ' + stamp + ' · ' + ' · '.join(f'{n} {s}' for n,s in stats))
    yield 'github', t

    t = Terminal(mobile, title + '/history')
    t.command('git log --oneline')
    t.text(34, t.y+27, '# 跨仓库精选 · '+snap['date'], DIM)
    t.y += 48
    t.cut('项目动态 · 精选提交')
    commits = snap['commits']
    for i, (repo, date, sha, note) in enumerate(commits):
        t.add(f'<circle cx="43" cy="31" r="9" fill="{COLORS[i%4]}"/>')
        t.text(76, 40, sha[:7], '#ffc58c', bold=True)
        t.text(218, 40, repo, MINT, bold=True)
        t.text(t.w-80, 40, date[5:], DIM, anchor='end')
        t.y = 44
        t.note(note)
        t.y += 16
        end = 31 if i == len(commits)-1 else t.y
        t.parts.insert(0, f'<path d="M43 {31 if not i else 0}V{end}" stroke="#706397" stroke-width="3"/>')
        t.cut(f'{date} {sha[:7]} {repo} · {note}', f'{base}/{quote(repo)}/commit/{sha}')
    yield 'log', t

    for index, group in enumerate(p['collections']):
        if index == 1:
            t = Terminal(mobile, title + '/.config')
            t.command('cat stack.toml')
            for key, value in p['stack']:
                t.y += 48
                t.text(34, t.y, key.lower(), LILAC)
                t.text(184, t.y, '=', PINK)
                t.text(224, t.y, '"' + value + '"', MINT, 23)
            t.y += 36
            t.cut('技术栈 · ' + ' / '.join(k+' = '+v for k,v in p['stack']))
            yield 'stack', t
        t = Terminal(mobile, group['label'])
        t.command(group['command'])
        t.y += 16
        t.cut(group['command'] + ' · ' + group['label'])
        for i, (repo, name, note) in enumerate(group['items']):
            last = i == len(group['items'])-1
            t.add(f'<path d="M40 {28 if i==0 else 0}V30H66" stroke="{LILAC}" fill="none" stroke-width="3"/>')
            t.text(78, 41, repo+'/', MINT, 28, True)
            t.y = 43
            t.note(note)
            t.y += 19
            if not last:
                t.add(f'<path d="M40 30V{t.y}" stroke="#555175" stroke-width="2"/>')
            t.cut(f'{name} · {note}', base+'/'+quote(repo))
        yield f'projects-{index}', t

    t = Terminal(mobile, title + '/after-hours')
    t.command('cat interests.md')
    for key, note in p['interests']:
        t.y += 45
        t.text(34, t.y, '# '+key, LILAC, bold=True)
        t.note(note)
    t.command('exit')
    t.text(166, t.y-18, 'おやすみ、東京。', DIM)
    t.add(f'<g transform="translate(0 {t.y-8}) scale({t.w/900} .7)">{skyline()}</g>')
    t.y += 94
    t.cut(' · '.join(k+' — '+v for k,v in p['interests']))
    yield 'interests', t


def sections(profile, snapshot, assets):
    folder = assets / 'terminal'
    folder.mkdir(exist_ok=True)
    base = 'https://github.com/' + quote(profile['github_user'], safe='')

    def shortcuts(key, entries):
        tags = []
        for i, (name, url) in enumerate(entries):
            file = f'{key}-{i}.svg'
            svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 72">
<rect x="2" width="236" height="72" rx="9" fill="#1a1e3f"/>
<text x="120" y="45" fill="{COLORS[i%4]}" font-size="26" font-family="monospace" text-anchor="middle">{escape(name)} ↗</text>
</svg>"""
            (folder / file).write_text(svg, encoding='utf-8')
            tags.append(f'<a href="{escape(url)}"><img align="top" width="{100//len(entries)}%" src="./assets/terminal/{file}" alt="{escape(name)}"></a>')
        return '<p align="center">' + ''.join(tags) + '</p>'

    yield shortcuts('nav', [(name, base+'?tab='+tab) for name,tab in
                            [('Repos','repositories'), ('Stars','stars'), ('Followers','followers'), ('Following','following')]])
    mobile = dict(windows(profile, snapshot, True))
    for key, desktop in windows(profile, snapshot, False):
        rows = []
        split = 3  # title and the first two linked results
        pairs = zip(desktop.output(split), mobile[key].output(split), strict=True)
        for i, ((svg, alt, url), (small, _, _)) in enumerate(pairs):
            file = key if i == 0 else f'terminal/{key}-{i}'
            (assets / (file+'.svg')).write_text(svg, encoding='utf-8')
            (assets / (file+'-sm.svg')).write_text(small, encoding='utf-8')
            row = (f'<picture><source media="(max-width: 767px)" srcset="./assets/{file}-sm.svg">'
                   f'<img align="top" width="100%" src="./assets/{file}.svg" alt="{escape(alt)}"></picture>')
            if url:
                row = f'<a href="{escape(url)}">{row}</a>'
            rows.append(row)
        yield '<p>' + ''.join(rows[:split]) + '</p>'
        if len(rows) > split:
            kind = '条提交' if key == 'log' else '个项目'
            label = f'查看其余 {len(rows)-split} {kind}'
            yield (f'<details><summary><code>❯ more</code>　{label}</summary>\n\n'
                   + '<p>' + ''.join(rows[split:]) + '</p>\n\n</details>')
        if key == 'projects-0':
            yield shortcuts('docs', [(name,base+'/os_cookbook/blob/main/docs/'+quote(path))
                                     for name,path in profile['lab_links']])
