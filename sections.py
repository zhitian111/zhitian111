"""Native GitHub profile sections and the preview skyline."""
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


def sections(profile, snapshot, languages, panel):
    base = 'https://github.com/' + quote(profile['github_user'], safe='')

    def link(path, name):
        return f'<a href="{base}/{quote(path)}">{escape(name)}</a>'

    def project(repo, name, note):
        return f'<strong>{link(repo, name)}</strong>　{escape(note)}'

    projects = {repo: (name, note) for group in profile['collections']
                for repo, name, note in group['items']}
    bio = escape(profile["bio"])
    for label, repo in profile["bio_links"].items():
        bio = bio.replace(escape(label), link(repo, label), 1)
    yield f'<p>{bio}</p>'
    yield '<p><strong><code>❯ ls ~/projects</code></strong></p>'
    for repo in profile['projects']:
        name, note = projects[repo]
        yield '<p>' + project(repo, name, note) + '</p>'

    if panel:
        yield f'<p>{panel}</p>'
    other = [project(repo, name, note) for repo, (name, note) in projects.items()
             if repo not in profile['projects']]
    guides = [link('os_cookbook/blob/main/docs/'+file, name) for name,file in profile['lab_links']]
    yield fold('tree ~', f'另外 {len(other)} 个项目与课程资料',
               other + ['OS Cookbook　' + ' · '.join(guides)])
    stack = [f'<code>{escape(k)}</code>　{escape(v)}' for k,v in profile['stack']]
    stack.append(f'<sub>{escape(languages["date"])} · GitHub 在 {languages["repositories"]} 个公开仓库中识别到的语言和文件类型，已排除 Fork 和主页仓库。</sub>')
    stack.append(' '.join(f'<code>{escape(k)}</code>' for k in languages['bytes']))
    yield fold('cat stack.toml', '技术栈与开发环境', stack)
    commits = [f'<code>{escape(date)}</code>　' + link(f'{repo}/commit/{sha}', repo+' @ '+sha[:7])
               + '　' + escape(note) for repo,date,sha,note in snapshot['commits']]
    yield fold('git log', '精选提交 · ' + snapshot['date'], commits)
    reviews = [link('GamesIvePlayed/blob/main/'+path, name) + '　' + escape(line)
               for name, path, line in profile['reviews']]
    interests = [f'<strong>{escape(k)}</strong>　{escape(v)}' for k,v in profile['interests']]
    yield fold('cat interests.md', '游戏评测、集卡和桌面美化', reviews + interests)


def language_panel(assets, stats):
    """Embed Nerd Fonts glyph outlines so visitors don't need a patched font."""
    import json
    icons = json.loads((assets / 'nerd-icons.json').read_text(encoding='utf-8'))
    names = [name for name in icons if stats['bytes'].get(name)]
    names.sort(key=lambda n: (-stats['counts'][n], -stats['bytes'][n], n))
    names = names[:12]
    if not names:
        return ''
    alt = 'ls ~/languages · ' + ', '.join(names)
    for columns, filename in [(6, 'languages.svg'), (3, 'languages-sm.svg')]:
        w = columns*204 + 40
        h = 88 + 64*((len(names)+columns-1)//columns)
        body = [f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"
 font-family="JetBrains Mono, Consolas, monospace" font-size="22" fill="#edf1ff">
<title>{escape(alt)}</title>
<defs><linearGradient id="bg"><stop stop-color="#10152c"/><stop offset="1" stop-color="#201936"/></linearGradient></defs>
<rect width="100%" height="100%" rx="16" fill="url(#bg)"/>
<path d="M27 22h8l10 12-10 12h-8l10-12Z" fill="#ff80c0"/>
<text x="60" y="43" fill="#87f3ff" font-size="25" font-weight="bold">ls ~/languages</text>
<text x="{w-28}" y="42" text-anchor="end" fill="#bab4e9" font-size="19"># {stats['repositories']} repos</text>
<path d="M25 62H{w-25}" stroke="#424366"/>"""]
        for i,name in enumerate(names):
            icon = icons[name]
            left,bottom,right,top = icon['bounds']
            scale = 36 / max(right-left, top-bottom)
            x, y = 44+(i%columns)*204, 102+(i//columns)*64
            body.append(f"""<g transform="translate({x} {y})">
<path fill="{icon['color']}" transform="scale({scale:.7f} {-scale:.7f}) translate({-(left+right)/2} {-(bottom+top)/2})" d="{icon['path']}"/>
<text x="30" y="8">{escape(name)}</text>
</g>""")
        (assets / filename).write_text('\n'.join(body+['</svg>','']), encoding='utf-8')
    return f"""<picture>
  <source media="(max-width: 767px)" srcset="./assets/languages-sm.svg">
  <img width="100%" src="./assets/languages.svg" alt="{escape(alt)}">
</picture>"""
