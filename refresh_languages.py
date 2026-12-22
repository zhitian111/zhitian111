"""Refresh public GitHub language data without altering the curated commit log."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import date
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent


def api(path):
    return json.loads(subprocess.check_output(['gh', 'api', '--hostname', 'github.com', path]))


def refresh(owner):
    repos = []
    page = 1
    while True:
        batch = api(f'users/{owner}/repos?type=owner&per_page=100&page={page}')
        repos.extend(r['name'] for r in batch if not r['private'] and not r['fork']
                     and r['name'].lower() != owner.lower())
        if len(batch) < 100:
            break
        page += 1
    totals = Counter()
    counts = Counter()
    with ThreadPoolExecutor(max_workers=4) as pool:
        for result in pool.map(lambda repo: api(f'repos/{owner}/{repo}/languages'), repos):
            totals.update(result)
            counts.update(result.keys())
    if not totals:
        raise ValueError('No language data received')
    return {'date': date.today().isoformat(), 'repositories': len(repos),
            'counts': dict(counts.most_common()), 'bytes': dict(totals.most_common())}


if __name__ == '__main__':
    profile = json.loads((ROOT / 'profile.json').read_text(encoding='utf-8'))
    stats = refresh(profile['github_user'])
    path = ROOT / 'languages.json'
    previous = json.loads(path.read_text(encoding='utf-8')) if path.exists() else {}
    # Keep a monthly snapshot even if the totals have stayed the same.
    if previous.get('date', '')[:7] != stats['date'][:7] or any(
            previous.get(k) != v for k, v in stats.items() if k != 'date'):
        path.write_text(json.dumps(stats, indent=2)+'\n', encoding='utf-8')
