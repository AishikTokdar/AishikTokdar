"""Refresh the public profile using GitHub data. No personal token required."""
from collections import Counter, defaultdict
from datetime import date, timedelta
from html import escape
import json
import os
from pathlib import Path
import re
from urllib.request import Request, urlopen
from xml.etree import ElementTree
from projects import update_projects

ROOT = Path(__file__).resolve().parents[1]
USER = 'AishikTokdar'
FONT = 'system-ui, -apple-system, Segoe UI, sans-serif'
COLORS = ['ff997a', '76e5cf', 'baa4ff', 'f783ba', 'ffd47f', '9894b1']
ICONS = [
    'M3 6Q10 4 16 9Q22 4 29 6V25Q22 23 16 28Q10 23 3 25ZM16 9V28',
    'M16 2L20 12L30 13L22 20L24 30L16 25L7 30L2 13L12 12Z',
    'M3 26H29M6 21V16M13 21V5M20 21V10M27 21V14',
    'M2 17H8L12 6L17 26L21 12L24 17H30',
]


def fetch(url, body=None):
    headers = {'User-Agent': 'AishikTokdar-profile'}
    if url.startswith('https://api.github.com/') and os.getenv('GH_TOKEN'):
        headers['Authorization'] = 'Bearer ' + os.environ['GH_TOKEN']
    if body:
        headers['Content-Type'] = 'application/json'
    with urlopen(Request(url, data=body, headers=headers), timeout=30) as response:
        return response.read().decode()


def repositories():
    result = {}
    page = 1
    while True:
        items = json.loads(fetch(f'https://api.github.com/users/{USER}/repos?type=owner&per_page=100&page={page}'))
        for repo in items:
            if not repo['private'] and repo['owner']['login'] == USER:
                result[repo['id']] = repo
        if len(items) < 100:
            break
        page += 1
    if not result:
        raise ValueError('No public repositories returned')
    return list(result.values())


def calendar():
    if os.getenv('GH_TOKEN'):
        query = '''query($login:String!) {
          user(login:$login) { contributionsCollection {
            contributionCalendar { weeks { contributionDays { date contributionCount } } }
          } }
        }'''
        payload = json.dumps({'query': query, 'variables': {'login': USER}}).encode()
        data = json.loads(fetch('https://api.github.com/graphql', payload))
        weeks = data['data']['user']['contributionsCollection']['contributionCalendar']['weeks']
        days = {date.fromisoformat(d['date']): d['contributionCount']
                for w in weeks for d in w['contributionDays']}
    else:
        # Public, signed-out calendar for local previews.
        html = fetch(f'https://github.com/users/{USER}/contributions')
        ids = re.findall(r'data-date="([0-9-]+)" id="(contribution-day-component-[0-9-]+)"', html)
        counts = re.findall(r'for="(contribution-day-component-[0-9-]+)"[^>]+>(No|[0-9,]+) contributions? on', html)
        values = {key: int(value.replace(',', '')) if value != 'No' else 0 for key, value in counts}
        days = {date.fromisoformat(day): values[key] for day, key in ids}
    if not 365 <= len(days) <= 367 or (max(days) - min(days)).days != len(days) - 1:
        raise ValueError('Incomplete contribution calendar')
    return days


def rect(x, y, w, h, color, radius=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="#{color}"/>'


def text(x, y, value, size, color='fff1da', weight=600):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
            f'fill="#{color}">{escape(str(value))}</text>')


def svg(height, body):
    data = (f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{height}" '
            f'viewBox="0 0 900 {height}" font-family="{FONT}">' +
            rect(0, 0, 900, height, '17172f', 12) + body + '</svg>')
    ElementTree.fromstring(data)
    return data


def numbers(repos, days):
    values = [len(repos), sum(r['stargazers_count'] for r in repos),
              sum(days.values()), sum(n > 0 for n in days.values())]
    labels = ['Public repos', 'Stars received', 'Contributions', 'Active days']
    body = ''
    for i, (value, label) in enumerate(zip(values, labels)):
        x = 225 * i
        if i:
            body += rect(x, 22, 1, 74, '41375e')
        body += (f'<path transform="translate({x+24} 26)" d="{ICONS[i]}" fill="none" '
                 f'stroke="#{COLORS[i]}" stroke-width="2.4" stroke-linejoin="round"/>')
        body += text(x+68, 57, f'{value:,}', 39 if value < 10000 else 31, COLORS[i])
        body += text(x+25, 91, label, 21, weight=500)
    return svg(118, body), ', '.join(f'{label} {n}' for label, n in zip(labels, values))


def languages(repos):
    counts = Counter(r['language'] for r in repos)
    unknown = counts.pop(None, 0)
    top = sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))[:3]
    other = len(repos) - unknown - sum(n for _, n in top)
    if other:
        top.append(('Other', other))
    if unknown:
        top.append(('Unclassified', unknown))
    body = text(24, 33, 'Primary languages across public repositories', 19, COLORS[2])
    x = 24
    for i, (name, n) in enumerate(top):
        width = 852 * n / len(repos)
        color = [COLORS[j] for j in (1, 4, 0, 2, 5)][i]
        body += rect(round(x), 55, max(1, round(width)-3), 24, color, 3)
        x += width
        label = 'Jupyter' if name == 'Jupyter Notebook' else name
        body += rect(25+171*i, 107, 12, 12, color, 3)
        body += text(45+i*171, 120, f'{label}  {n}', min(17, 234//(len(label)+4)), weight=500)
    return svg(156, body), ', '.join(f'{name} {n}' for name, n in top)


def activity(days):
    weeks = defaultdict(int)
    for day, count in days.items():
        weeks[day - timedelta(days=(day.weekday()+1) % 7)] += count
    start, end = min(days), max(days)
    period = f'{start:%d %b %Y} – {end:%d %b %Y}'
    peak = max(weeks.values())
    body = text(23, 32, 'Weekly contributions', 20, COLORS[1])
    body += text(624, 32, period, 17, COLORS[2])
    for j in range(4):
        body += rect(24, 56+38*j, 850, 1, '353153')
    step = 852 / len(weeks)
    for i, (week, n) in enumerate(sorted(weeks.items())):
        h = max(2, round(n / max(peak, 1) * 120))
        color = '3b385f' if not n else COLORS[0] if n == peak else COLORS[2] if n > peak/4 else '7361ae'
        x = round(26 + step*i)
        body += rect(x, 177-h, round(step)-5, h, color, 2)
        first = week + timedelta(days=6)
        if first.day <= 7 and first <= end and x < 860:
            body += text(x, 202, first.strftime('%b'), 15, 'ded7ff')
    return svg(218, body), f'Weekly contributions, {period}. Peak of {peak} contributions.'


def main():
    repos, days = repositories(), calendar()
    readme = ROOT / 'README.md'
    content = update_projects(readme.read_text(encoding='utf-8'), repos)
    for name, (image, alt) in [('numbers', numbers(repos, days)),
                               ('languages', languages(repos)), ('activity', activity(days))]:
        pattern = f'(<img src="assets/{name}.svg" [^>]*alt=")[^"]*"'
        content, count = re.subn(pattern, lambda m: m[1] + escape(alt) + '"', content)
        if count != 1:
            raise ValueError(f'Missing or duplicate {name} image')
        (ROOT / 'assets' / f'{name}.svg').write_text(image, encoding='utf-8')
        print(alt)
    readme.write_text(content, encoding='utf-8', newline='\n')


if __name__ == '__main__':
    main()
