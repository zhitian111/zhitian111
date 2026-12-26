"""Native GitHub profile sections and the preview skyline."""
import json
from html import escape
from random import Random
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


def fold(command, label, paragraphs):
    return (f'<details>\n<summary><code>{escape(command)}</code>　{escape(label)}</summary>\n\n'
            + '\n'.join(f'<p>{line}</p>' for line in paragraphs) + '\n\n</details>')


def inline(text):
    """Allow inline code in notes while keeping the rest literal."""
    parts = escape(text).split('`')
    return ''.join(f'<code>{s}</code>' if i % 2 else s for i, s in enumerate(parts))


def sections(profile, snapshot, languages, panel):
    base = 'https://github.com/' + quote(profile['github_user'], safe='')

    def link(path, name):
        return f'<a href="{base}/{quote(path)}">{escape(name)}</a>'

    def project(repo, name, note):
        line = f'<strong>{link(repo, name)}</strong>　{inline(note)}'
        if repo in profile['references']:
            title, path = profile['references'][repo]
            line += ' <sub>' + link(repo + '/blob/main/' + path, title + ' ↗') + '</sub>'
        return line

    projects = {repo: (name, note) for group in profile['collections']
                for repo, name, note in group['items']}
    bio = escape(profile["bio"])
    for label, repo in profile["bio_links"].items():
        bio = bio.replace(escape(label), link(repo, label), 1)
    for paragraph in bio.split("\n\n"):
        yield f'<p>{paragraph}</p>'
    yield '<p><strong><code>❯ ls ~/projects</code></strong>　我做过的几个项目</p>'
    for repo in profile['projects']:
        name, note = projects[repo]
        yield '<p>' + project(repo, name, note) + '</p>'

    if panel:
        yield f'<p>{panel}<br><sub>每种语言旁边的数字，是我用到这门语言的公开仓库数。</sub></p>'
    other = []
    for group in profile['collections']:
        extra = [project(*item) for item in group['items'] if item[0] not in profile['projects']]
        if extra:
            other.append(f'<strong><code>❯ {escape(group["command"])}</code>　{escape(group["label"])}</strong>')
            other.extend(extra)
    other.append('<strong><code>❯ ls ~/os_cookbook/docs</code>　山东大学操作系统实验</strong>')
    guides = [link('os_cookbook/blob/main/docs/'+file, name) for name,file in profile['lab_links']]
    yield fold('tree ~', f'其他 {len(projects)-len(profile["projects"])} 个项目和课程资料',
               other + [' · '.join(guides)])

    stack = [f'<code>{escape(k)}</code>　{escape(v)}' for k,v in profile['stack']]
    stack.append(f'<sub>{escape(languages["date"])} · GitHub 语言统计，数字为包含该语言的公开仓库数。排除了 Fork 和主页仓库。</sub>')
    stack.append(' '.join(f'<code>{escape(k)} ×{v}</code>' for k,v in languages['counts'].items()))
    yield fold('cat stack.toml', '工具、架构和语言统计', stack)
    commits = [f'<code>{escape(date)}</code>　' + link(f'{repo}/commit/{sha}', sha[:7])
               + f'　<strong>{escape(repo)}</strong>　' + escape(note)
               for repo,date,sha,note in snapshot['commits']]
    yield fold('git log --oneline', '项目的几次更新', commits)
    reviews = [link('GamesIvePlayed/blob/main/'+path, name) + '　' + escape(line)
               for name, path, line in profile['reviews']]
    interests = [f'<strong>{escape(k)}</strong>　{escape(v)}' for k,v in profile['interests']]
    yield fold('cat interests.md', '我玩过的一些游戏',
               reviews + interests + [link('GamesIvePlayed', '其他游戏评测 ↗')])


def language_panel(assets, stats):
    """A meter measures repository coverage, not bytes or proficiency."""
    icons = json.loads((assets / 'nerd-icons.json').read_text(encoding='utf-8'))
    counts = stats['counts']
    names = [name for name in icons if stats['bytes'].get(name)]
    names.sort(key=lambda n: (-counts[n], -stats['bytes'][n], n))
    names = names[:12]
    if not names:
        return ''
    total = stats['repositories']
    alt = f'语言分布（共 {total} 个仓库） · ' + ', '.join(f'{n} ×{counts[n]}' for n in names)
    for columns, filename in [(4, 'languages.svg'), (2, 'languages-sm.svg')]:
        w = columns * 306 + 32
        h = 88 + 72*((len(names)+columns-1)//columns)
        body = [f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"
 font-family="JetBrains Mono, Consolas, monospace" font-size="23" fill="#edf1ff">
<title>{escape(alt)}</title>
<defs><linearGradient id="bg" x2="1" y2=".35"><stop stop-color="#0b1024"/><stop offset="1" stop-color="#1c1634"/></linearGradient></defs>
<rect width="100%" height="100%" rx="16" fill="url(#bg)"/>
<path d="M27 21h8l10 12-10 12h-8l10-12Z" fill="#ff80c0"/>
<text x="60" y="43" fill="#87f3ff" font-size="26" font-weight="bold">ls ~/languages</text>
<text x="{w-30}" y="42" text-anchor="end" fill="#bab4e9" font-size="20"># {len(counts)} types / {total} repos</text>
<path d="M25 62H{w-25}" stroke="#424366"/>"""]
        for i,name in enumerate(names):
            icon = icons[name]
            left,bottom,right,top = icon['bounds']
            scale = 40 / max(right-left, top-bottom)
            x, y = 50+(i%columns)*306, 108+(i//columns)*72
            count = counts[name]
            color = icon['color']
            # The 16 ticks stay the same width as more repositories are added.
            meter = 205 * count / total
            body.append(f"""<g transform="translate({x} {y})">
<path fill="{color}" transform="scale({scale:.7f} {-scale:.7f}) translate({-(left+right)/2} {-(bottom+top)/2})" d="{icon['path']}"/>
<text x="36" y="0">{escape(name)}</text>
<text x="241" text-anchor="end" y="0" fill="{color}" font-size="21">{count:02}</text>
<path d="M36 17h205" stroke="#393956" stroke-width="7" stroke-dasharray="10 3"/>
<path d="M36 17h{meter:.2f}" stroke="{color}" stroke-width="7" stroke-dasharray="10 3"/>
</g>""")
        (assets / filename).write_text('\n'.join(body+['</svg>','']), encoding='utf-8')
    return f"""<picture>
  <source media="(max-width: 767px)" srcset="./assets/languages-sm.svg">
  <img width="100%" src="./assets/languages.svg" alt="{escape(alt)}">
</picture>"""
