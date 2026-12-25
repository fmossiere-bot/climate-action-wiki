#!/usr/bin/env python3
"""
build_feed.py
Generates wiki/feed.json: one short card per article, for the app's Home feed
(wiki.the-uptake.com/news/app/home.php). Labels come from the frontmatter
(theme, subject, kind, place, for), the text from the first real paragraph, or
"Say this" for myths. Sources, infographics and unlabelled pages are left out.

Run: python3 .github/scripts/build_feed.py
Output: wiki/feed.json
"""
import json, re
from pathlib import Path

WIKI_DIR = Path(__file__).parent.parent.parent / 'wiki'
SKIP_DIRS = {'sources', 'infographics'}
MAX_TEXT = 240


def field(fm: str, key: str) -> str:
    m = re.search(rf'^{key}:[ \t]*(.*)$', fm, re.M)
    return m[1].strip().strip('"').strip("'") if m else ''


def words(fm: str, key: str) -> list[str]:
    return [w.strip().strip('"\'') for w in field(fm, key).strip('[]').split(',') if w.strip()]


def plain(s: str) -> str:
    s = re.sub(r'<!--.*?-->|!\[.*?\]\(.*?\)|!\[\[.*?\]\]', '', s, flags=re.S)
    s = re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]', r'\1', s)
    s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)
    s = re.sub(r'(?<!\w)#[A-Za-z][\w-]*|\[!\w+\]|[*_`>]', '', s)
    return re.sub(r'\s+', ' ', s).strip()


def shorten(s: str) -> str:
    if len(s) <= MAX_TEXT:
        return s
    cut = s[:MAX_TEXT]
    end = max(cut.rfind('. '), cut.rfind('? '), cut.rfind('! '))
    return cut[:end + 1] if end > 80 else cut.rsplit(' ', 1)[0] + '…'


def first_text(body: str, kind: str) -> str:
    if kind == 'myth':
        m = re.search(r'^## Say this\s*\n(.+?)(?=\n## |\Z)', body, re.S | re.M)
        if m:
            return plain(m[1])
    for block in re.split(r'\n\s*\n', body):
        text = plain(block)
        if len(text) > 70 and not re.match(r'[#|!<-]|> *\[!|\d+\.|\* |https?:|\W*Sources?:', block.strip()):
            return text
    # A page made only of lists: use its first list item, so it stays in the feed.
    m = re.search(r'^(?:\d+\.|[-*]) +(.{70,})$', body, re.M)
    return plain(m[1]) if m else ''


def build() -> list[dict]:
    out = []
    for f in sorted(WIKI_DIR.rglob('*.md')):
        rel = f.relative_to(WIKI_DIR)
        if len(rel.parts) < 2 or SKIP_DIRS & set(rel.parts) or f.name.startswith('DRAFT') or any(p.startswith('_') for p in rel.parts):
            continue
        m = re.match(r'---\r?\n(.*?)\r?\n---\r?\n?(.*)', f.read_text(encoding='utf-8'), re.S)
        if not m:
            continue
        fm, body = m.groups()
        kind, topics = field(fm, 'kind'), words(fm, 'theme')
        text = shorten(first_text(body, kind))
        if not topics or not text:
            continue
        cover = field(fm, 'cover_image')
        out.append({
            'path': f'wiki/{rel.as_posix()}',
            'title': re.sub(r'^Myth: *', '', field(fm, 'title') or f.stem),
            'kind': kind, 'topics': topics, 'subjects': words(fm, 'subject'), 'places': words(fm, 'place'), 'for': field(fm, 'for'),
            'added': field(fm, 'created'), 'updated': field(fm, 'updated') or field(fm, 'created'),
            'minutes': max(1, round(len(body.split()) / 200)), 'text': text,
            'cover': cover if cover.startswith('https://') else '',
            'credit': field(fm, 'cover_credit') if cover else '',
        })
    return out


if __name__ == '__main__':
    items = build()
    (WIKI_DIR / 'feed.json').write_text('[\n' + ',\n'.join(json.dumps(i, ensure_ascii=False) for i in items) + '\n]\n', encoding='utf-8')
    print(f'feed.json written: {len(items)} articles, {sum(bool(i["cover"]) for i in items)} with a picture.')
