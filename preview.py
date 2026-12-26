"""Native, keyboard-scrollable version of the profile for a web browser."""
from html import escape
from urllib.parse import quote

from sections import inline, skyline


def command(value):
    return f'<div class="cmd">{escape(value)}</div>'


def window(key, title, body):
    title = escape(title)
    return f'''<section>
<header><i aria-hidden="true"></i><span>{title}</span>
<button hidden type="button" aria-controls="{key}" aria-expanded="false">展开</button></header>
<div id="{key}" class="output" role="region" tabindex="0" aria-label="{title}">{body}</div>
</section>'''


def panels(p, snap, panel):
    base = 'https://github.com/' + quote(p['github_user'], safe='')
    title = p['title']

    def link(path, content):
        return f'<a href="{base}{escape(path)}">{content}</a>'

    def nav(entries):
        return '<nav>' + ''.join(link(path, escape(name)) for path, name in entries) + '</nav>'

    yield nav([('?tab=repositories','Repos'), ('?tab=stars','Stars'),
               ('?tab=followers','Followers'), ('?tab=following','Following')])
    count = sum(len(group['items']) for group in p['collections'])
    stats = [(snap['public_repos'], '公开仓库'), (count, '收录项目'), (len(snap['commits']), '精选提交')]
    bio = ''.join(f'<p>{escape(line)}</p>' for line in p['bio'].split('\n\n'))
    body = command('cat about.txt') + bio + command('gh repo list')
    body += '<div class="stats">' + ''.join(f'<span><b>{n:02}</b> {s}</span>' for n,s in stats) + '</div>'
    body += f'<small># {escape(snap["date"])} · 公开仓库含 Fork</small>'
    yield window('github', title+'/github', body)

    body = command('git log --oneline') + f'<small># 跨仓库精选 · {escape(snap["date"])}</small>'
    for repo, date, sha, note in snap['commits']:
        body += link(f'/{quote(repo)}/commit/{sha}',
                     f'<code>{escape(sha[:7])}</code> <b>{escape(repo)}</b> '
                     f'<small>{escape(date)}</small><br>{escape(note)}')
    yield window('log', title+'/history', body)

    for i, group in enumerate(p['collections']):
        if i == 1:
            yield panel
            body = command('cat stack.toml')
            for key, value in p['stack']:
                body += (f'<div class="pair"><span>{escape(key.lower())}</span>'
                         f'<em>=</em><b>"{escape(value)}"</b></div>')
            yield window('stack', title+'/.config', body)
        body = command(group['command'])
        for repo, name, note in group['items']:
            body += link('/'+quote(repo), f'<b title="{escape(name)}">{escape(repo)}/</b><br>{inline(note)}')
            if repo in p['references']:
                label, path = p['references'][repo]
                body += link('/'+quote(repo+'/blob/main/'+path), f'<small>{escape(label)} · {escape(path)}</small>')
        yield window(f'projects-{i}', group['label'], body)
        if not i:
            yield nav([('/os_cookbook/blob/main/docs/'+quote(file), name) for name,file in p['lab_links']])

    body = command('cat interests.md')
    for name, path, line in p['reviews']:
        body += link('/GamesIvePlayed/blob/main/'+quote(path), f'<b>{escape(name)}</b>　{escape(line)}')
    for key, note in p['interests']:
        body += f'<h3># {escape(key)}</h3><p>{escape(note)}</p>'
    body += command('exit') + 'おやすみ、東京。'
    body += f'<svg aria-hidden="true" viewBox="0 0 900 150">{skyline()}</svg>'
    yield window('interests', title+'/after-hours', body)
