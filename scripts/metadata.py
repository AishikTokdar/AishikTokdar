"""Maintain About fields from README evidence. Dry run unless --apply is supplied."""
import argparse
import base64
from html import unescape
import json
import os
import re
import time
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import build_opener, HTTPRedirectHandler, Request

OWNER = 'AishikTokdar'
SKIP = {455907713, 647742485, 647747157}  # profile, Forage, IITG
LANGUAGES = {'c++': 'cpp', 'c#': 'csharp', 'jupyter notebook': 'jupyter-notebook'}
# Fixed vocabulary only. Never turn arbitrary words from a private README into public topics.
TERMS = """
python javascript typescript java c cpp csharp rust kotlin go swift ruby scala shell
matlab verilog vhdl assembly html css jupyter-notebook react vite nextjs tailwindcss
nodejs express fastapi django flask redis postgresql sqlite mongodb dynamodb rabbitmq
celery websockets graphql docker kubernetes terraform aws aws-lambda pytorch tensorflow
scikit-learn huggingface transformers faiss bm25 rag nlp machine-learning deep-learning
computer-vision signal-processing embedded-systems fpga rtl vlsi risc-v esp32 stm32
arduino eeg classification regression time-series data-analysis data-visualization
""".split()


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None  # Never forward credentials to another host.


def api(path, method='GET', body=None):
    data = None if body is None else json.dumps(body).encode()
    request = Request('https://api.github.com' + path, method=method, data=data, headers={
        'Authorization': 'Bearer ' + os.environ['REPO_METADATA_TOKEN'],
        'Accept': 'application/vnd.github+json', 'Content-Type': 'application/json',
        'User-Agent': 'daily-repository-metadata',
    })
    with build_opener(NoRedirect()).open(request, timeout=30) as response:
        return json.load(response)


def inventory():
    if api('/user')['login'] != OWNER:
        raise ValueError('Unexpected token owner')
    page = 1
    while True:
        batch = api(f'/user/repos?affiliation=owner&per_page=100&sort=full_name&page={page}')
        for item in batch:
            if (item['owner']['login'] == OWNER and item['id'] not in SKIP
                    and not item['fork'] and not item['archived'] and not item['disabled']):
                yield item
        if len(batch) < 100:
            break
        page += 1


def readme(url, ref=''):
    try:
        doc = api(url + '/readme' + ('?ref=' + quote(ref, safe='') if ref else ''))
    except HTTPError as exc:
        if exc.code == 404:
            return '', ''
        raise
    if doc.get('encoding') != 'base64':
        return '', ''
    return doc['path'], base64.b64decode(doc['content']).decode('utf-8', 'replace')[:60000]


def summary(text):
    """Prefer an explicit synopsis, then a complete introductory paragraph."""
    override = re.search(r'<!--\s*github-description:\s*([^\n]+?)\s*-->', text, re.I)
    if override:
        value = override[1].strip()
        if 12 <= len(value) <= 350 and not re.search(r'https?://|[<>]', value):
            return value, True
    text = re.sub(r'<!--.*?-->|~~~.*?~~~|\x60{3}.*?\x60{3}', '', text, flags=re.S)
    text = re.sub(r'(?m)^#{1,6} .*$', '\n', text)
    for part in re.split(r'\n\s*\n', text.replace('\r', ''))[:7]:
        part = part.strip()
        if not part or part.startswith(('!', '[!', '|', '-', '* ', '>', '<', '1.', '$')):
            continue
        part = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', part)
        part = ' '.join(unescape(part).replace('**', '').replace(chr(96), '').split())
        if re.search(r'https?://|[<>]|@|^this template|^npm |^pip |^git |^copyright', part, re.I):
            continue
        sentences = re.split(r'(?<=[.!?])\s+', part)
        value = sentences[0]
        if len(sentences) > 1 and len(value) + len(sentences[1]) < 300:
            value += ' ' + sentences[1]
        if 45 <= len(value) <= 320 and value.endswith(('.', '!', '?')):
            return value, False
    return '', False


def topics(repo, text):
    existing = list(repo['topics'])
    lang = (repo.get('language') or '').lower()
    lang = LANGUAGES.get(lang, lang)
    prose = re.sub(r'<!--.*?-->|https?://\S+|<[^>]*>', ' ', text[:5000].lower(), flags=re.S)
    for term in [lang, *TERMS]:
        if len(existing) >= 20:
            break
        if term in existing or term not in TERMS:
            continue
        pattern = r'(?<![\w-])' + term.replace('-', r'[\s-]') + r'(?![\w-])'
        if term == 'regression':
            pattern = r'\b(?:linear|logistic|multiple|polynomial|ridge|lasso) regression\b|\bregression (?:model|task|analysis|problem|tree)s?\b'
        evidence = re.findall(pattern, prose)
        if term == lang or (len(term) > 2 and evidence and
                            (len(evidence) >= 2 or re.search(pattern, prose[:600]))):
            existing.append(term)
    return existing


def generated_before(url, path, current):
    # Follow a previously generated summary, without replacing a human-written About field.
    commits = api(url + '/commits?per_page=4&path=' + quote(path, safe=''))
    for commit in commits[1:]:
        _, previous = readme(url, commit['sha'])
        if previous and summary(previous)[0] == current:
            return True
    return False


def changes(repo, url, path, text):
    current = repo['description'] or ''
    candidate, explicit = summary(text)
    if candidate and candidate != current:
        if explicit or not current or generated_before(url, path, current):
            current = candidate
    return current, topics(repo, text)


def review(repo, apply):
    url = '/repos/' + OWNER + '/' + quote(repo['name'], safe='')
    path, text = readme(url)
    description, names = changes(repo, url, path, text)
    edit = description != (repo['description'] or '')
    tag = set(names) != set(repo['topics'])
    if apply and (edit or tag):
        fresh = api(url)
        if any(fresh[k] != repo[k] for k in ('id', 'private', 'description', 'pushed_at', 'topics')):
            raise ValueError('Repository changed during review')
        if edit:
            result = api(url, 'PATCH', {'description': description})
            if result['description'] != description:
                raise ValueError('Description verification failed')
            time.sleep(1.1)
        if tag:
            result = api(url + '/topics', 'PUT', {'names': names})
            if set(result['names']) != set(names):
                raise ValueError('Topic verification failed')
            time.sleep(1.1)
    return edit, tag


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--apply', action='store_true')
    apply = parser.parse_args().apply
    if not os.getenv('REPO_METADATA_TOKEN'):
        print('::warning::Metadata updates skipped. Set REPO_METADATA_TOKEN for cross-repository access.')
        return
    reviewed = descriptions = tagged = failed = 0
    for repo in inventory():
        try:
            edit, tag = review(repo, apply)
            descriptions += edit
            tagged += tag
            reviewed += 1
        except Exception as exc:
            # Public Actions logs must not expose private repo names, URLs, topics or text.
            failed += 1
            print('::warning::Review failed:', type(exc).__name__, getattr(exc, 'code', ''))
    print('Applied' if apply else 'Preview', f'{reviewed} checked, {descriptions} descriptions, {tagged} topic lists')
    if failed or not reviewed:
        raise SystemExit('Check repository access and token permissions.')


if __name__ == '__main__':
    try:
        main()
    except Exception as exc:
        raise SystemExit(f'Metadata review failed ({type(exc).__name__}). Check token access.') from None
