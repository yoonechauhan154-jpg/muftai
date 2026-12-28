#!/usr/bin/env python3
"""Build all generator/Markdown pages, search data and versioned assets. No deploy."""
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from feedback_ui import (FEEDBACK_WIDGET_MARKER, feedback_widget_html,  # noqa: E402
                         render_feedback_strip)

def reviewed_dates():
    evidence = json.loads((ROOT / 'content/tool-evidence.json').read_text(encoding='utf-8'))
    dates = {}
    for slug, record in evidence.items():
        dates['tools/' + slug + '.html'] = record['checked']
        dates['pages/blog/' + slug + '-guide.html'] = record['checked']
    hindi = json.loads((ROOT / 'content/hindi-source-records.json').read_text(encoding='utf-8'))
    for slug in hindi.get('records', {}):
        dates['pages/blog/' + slug + '.html'] = hindi.get('checked', '')
    for relative in ['index.html', 'pages/about.html', 'author/muftai-editorial-team.html',
                     'pages/editorial-policy.html', 'pages/ai-content-disclosure.html',
                     'pages/cookie-policy.html', 'pages/privacy-policy.html',
                     'cv-builder/index.html', 'cv-builder/resume-tips-hindi.html',
                     'cv-builder/ats-resume-guide.html', 'cv-builder/templates.html']:
        dates[relative] = '2026-10-08'
    return dates

class Page(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.canonical = self.description = self.robots = ''
        self.title, self.h1 = [], []
        self.tag = ''
        self.feed(source)
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ('title', 'h1'): self.tag = tag
        if tag == 'link' and attrs.get('rel') == 'canonical': self.canonical = attrs.get('href', '')
        if tag == 'meta':
            if attrs.get('name') == 'description': self.description = attrs.get('content', '')
            if attrs.get('name') == 'robots': self.robots = attrs.get('content', '')
    def handle_endtag(self, tag):
        if tag == self.tag: self.tag = ''
    def handle_data(self, data):
        if self.tag == 'title': self.title.append(data)
        if self.tag == 'h1': self.h1.append(data)

def html_files():
    return sorted(p for p in ROOT.rglob('*.html') if not any(
        x in p.relative_to(ROOT).parts for x in (
            '.wrangler', 'scripts', 'dist', '.git', '_handover', '__pycache__')))

def category(url):
    if url.startswith('/tools/'): return 'Tool'
    if url.startswith('/pages/blog/'): return 'Guide'
    if url.startswith('/cv-builder'): return 'CV resource'
    if url.endswith('-tools'): return 'Category'
    return 'Site information'

def finalize():
    pages = html_files()
    entries = []
    for path in pages:
        page = Page(path.read_text(encoding='utf-8'))
        if not page.canonical or 'noindex' in page.robots: continue
        url = urlsplit(page.canonical).path
        entries.append(dict(url=url, name=' '.join(page.h1 or page.title).strip(),
                            description=page.description, category=category(url)))
    entries.sort(key=lambda entry: entry['url'])
    if len({entry['url'] for entry in entries}) != len(entries):
        raise ValueError('Duplicate canonicals in search index')
    index_path = ROOT / 'assets/search-index.json'
    index_path.write_text(json.dumps(entries, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    evidence = json.loads((ROOT / 'content/tool-evidence.json').read_text(encoding='utf-8'))
    context = []
    for entry in entries:
        if entry['category'] != 'Tool': continue
        slug = entry['url'].rsplit('/', 1)[-1].removesuffix('.html')
        record = evidence.get(slug)
        description = 'Source review pending. Do not infer current price, free limits, watermark or login requirements.'
        if record:
            description = (record['description'] + ' Free: ' + record['free'] + ' Paid: ' + record['paid'] +
                           ' Sources checked ' + record['checked'] + '. ' + record['status'] +
                           ' Sources: ' + ', '.join(s['url'] for s in record['sources']))
        context.append(dict(name=entry['name'], category='Tool', description=description, url=entry['url']))
    chatbot = ROOT / 'assets/chatbot.js'
    source = chatbot.read_text(encoding='utf-8')
    source = re.sub(r'var TOOLS_CONTEXT = .*?;\n', lambda m: 'var TOOLS_CONTEXT = ' + json.dumps(context, ensure_ascii=False) + ';\n', source, count=1)
    chatbot.write_text(source, encoding='utf-8')
    mapping = {}
    assets = ['assets/styles.css', 'assets/scripts.js', 'assets/site-ui.css',
              'assets/chatbot.js', 'assets/feedback.js', 'assets/search-index.json',
              'cv-builder/assets/styles.css']
    for relative in assets:
        asset = ROOT / relative
        digest = hashlib.sha256(asset.read_bytes()).hexdigest()[:12]
        prefix = 'cv-' if relative.startswith('cv-builder/') else ''
        versioned = ROOT / 'assets/build' / f'{prefix}{asset.stem}.{digest}{asset.suffix}'
        versioned.parent.mkdir(parents=True, exist_ok=True)
        versioned.write_bytes(asset.read_bytes())
        mapping['/' + relative] = '/' + versioned.relative_to(ROOT).as_posix()
    for path in pages:
        text = path.read_text(encoding='utf-8')
        if '<head>' not in text: continue
        # Prioritize the first editorial figure on every page. On the homepage
        # the Hindi-guides figure is the first image and can become the LCP.
        text = re.sub(r'(<figure class="content-figure">\s*<img\b[^>]*?)loading="lazy"',
                      r'\1loading="eager" fetchpriority="high"', text, count=1)
        checked = reviewed_dates().get(path.relative_to(ROOT).as_posix())
        def normalize_schema(match):
            data = json.loads(match[1])
            def walk(value):
                if isinstance(value, dict):
                    value.pop('priceValidUntil', None)
                    if value.get('@type') in ('Article', 'BlogPosting', 'WebPage'):
                        value.pop('dateModified', None)
                        if checked: value['dateModified'] = checked
                    for child in value.values(): walk(child)
                elif isinstance(value, list):
                    for child in value: walk(child)
            walk(data)
            return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + '</script>'
        text = re.sub(r'<script type="application/ld\+json">(.*?)</script>', normalize_schema, text, flags=re.S)
        if not checked:
            text = re.sub(r'<meta property="article:modified_time"[^>]*>\n?', '', text)
        # The CV app is hand-authored and survives regeneration: normalize its old hashes.
        for old, new in mapping.items():
            prefix = 'cv-' if old.startswith('/cv-builder/') else ''
            stem, suffix = Path(old).stem, Path(old).suffix
            text = re.sub(r'/assets/build/' + re.escape(prefix + stem) + r'\.[a-f0-9]{12}' + re.escape(suffix), old, text)
        if '/assets/site-ui.css' not in text:
            text = text.replace('</head>', '<link rel="stylesheet" href="/assets/site-ui.css">\n</head>')
        # The hand-written CV builder app page bypasses render_footer(), so the
        # Feedback button and its dialog are injected here. Same markup, one
        # place to change it, and never two copies on a generated page.
        if FEEDBACK_WIDGET_MARKER not in text:
            text = text.replace('</body>', feedback_widget_html() + '\n</body>', 1)
        # ... and the same highlighted footer strip render_footer() emits.
        if 'footer-feedback-strip' not in text:
            text = text.replace('<footer class="site-footer">',
                                '<footer class="site-footer">\n' + render_feedback_strip(), 1)
        text = re.sub(r'(<script\b[^>]*src="/assets/scripts\.js")([^>]*)(>)',
                      lambda m: m[1] + re.sub(r'\s*data-search-index="[^"]*"', '', m[2]) +
                      ' data-search-index="/assets/search-index.json"' + m[3], text)
        for old, new in mapping.items(): text = text.replace('"' + old + '"', '"' + new + '"')
        path.write_text(text, encoding='utf-8')
    (ROOT / 'assets/asset-manifest.json').write_text(json.dumps(mapping, indent=2) + '\n', encoding='utf-8')
    print(f'Finalized {len(pages)} HTML files; {len(entries)} searchable pages; {len(mapping)} versioned assets.')

def main():
    for script in ['build_generator.py', 'generate_site.py', 'publish_post.py']:
        subprocess.run([sys.executable, str(ROOT / 'scripts' / script)], cwd=ROOT, check=True)
    import og_card
    count, smallest = og_card.verify_cards_on_disk(ROOT / 'images' / 'og', expected=106)
    print(f'Verified {count} social cards; smallest tallest title row = {smallest} px; '
          f'fonts: {"; ".join(og_card.font_report())}')
    finalize()

if __name__ == '__main__': main()
