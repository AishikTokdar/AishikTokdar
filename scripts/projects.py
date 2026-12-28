"""Build a public project index without rewriting the hand-written case studies."""
from datetime import datetime
from html import escape
import re
from urllib.parse import quote

# IDs stay stable if a repository is renamed. Skip profile, two courses and license-only placeholder.
EXCLUDED = {455907713, 647742485, 647747157, 648965570}
GROUPS = {
    'models': 'machine learning and search',
    'software': 'backend and software',
    'notes': 'learning resources',
    'silicon': 'chip design',
    'devices': 'embedded systems and signals',
}
RULES = [
    ('silicon', {'asic', 'fpga', 'verilog', 'vhdl', 'rtl', 'risc-v', 'vlsi', 'cmos', 'sram'}),
    ('devices', {'embedded', 'embedded-systems', 'esp32', 'stm32', 'arduino', 'iot',
                 'dsp', 'signal-processing', 'optical-communications', 'microcontroller'}),
    ('notes', {'nptel', 'study-guide', 'certification', 'study-notes', 'coursework'}),
    ('models', {'rag', 'nlp', 'information-retrieval', 'research', 'text-summarization'}),
    ('software', {'backend', 'rest-api', 'fastapi', 'serverless', 'web-application'}),
    ('models', {'deep-learning', 'machine-learning', 'data-science', 'pytorch', 'regression',
                'jupyter notebook', 'artificial-intelligence', 'computer-vision'}),
]


def category(repo):
    keys = set(repo.get('topics') or [])
    keys.add((repo.get('language') or '').lower())
    keys.update(re.split(r'[-_.]+', repo['name'].lower()))
    for group, terms in RULES:
        if keys & terms:
            return group
    return 'software'


def entry(repo):
    name = repo['name']
    url = 'https://github.com/AishikTokdar/' + quote(name, safe='')
    pushed = repo.get('pushed_at')
    stamp = datetime.fromisoformat(pushed[:10]).strftime('%d %b %Y') if pushed else ''
    label = f'<b><a href="{url}">{escape(name)}</a></b>'
    if stamp:
        label += f' &nbsp; <sub>Last push {stamp} UTC</sub>'
    description = ' '.join((repo.get('description') or '').split())
    if description:
        label += '<br>' + escape(description)
    topics = [escape(t) for t in sorted(repo.get('topics') or [])]
    if topics:
        label += '<br><sub>' + ' · '.join(topics) + '</sub>'
    return '<p>' + label + '</p>'


def update_projects(content, repos):
    groups = {key: [] for key in GROUPS}
    for repo in repos:
        if repo['private'] or repo['id'] in EXCLUDED or repo['owner']['login'] != 'AishikTokdar':
            continue
        groups[category(repo)].append(repo)

    for key, items in groups.items():
        start, end = f'<!-- projects:{key} -->', f'<!-- /projects:{key} -->'
        if content.count(start) != 1 or content.count(end) != 1:
            raise ValueError(f'Expected one {key} section')
        before, rest = content.split(start)
        _, after = rest.split(end)
        items.sort(key=lambda r: (r.get('pushed_at') or '', r['name']), reverse=True)
        title = f'{GROUPS[key].capitalize()} · {len(items)} repositories by latest push'
        block = [start, '<details>', f'<summary>{title}</summary>', '']
        block.extend(entry(repo) for repo in items)
        block.extend(['', '</details>', end])
        content = before + '\n'.join(block) + after
    return content
