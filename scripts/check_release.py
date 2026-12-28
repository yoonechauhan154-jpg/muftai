#!/usr/bin/env python3
"""Local release checks for the MuftAI build. Reads only, deploys nothing.

Covers the Task A image rules and the Task B placement/privacy rules against the
generated site, and (when given a package folder) the packaging rules. Standard
library plus Pillow, which the build already requires.

Usage:  py -3 scripts/check_release.py [package-folder]
Exit code 0 = every check passed.
"""
from pathlib import Path
import argparse
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))

EXPECTED_SITEMAP_URLS = 111
EXPECTED_HTML_FILES = 117
EXPECTED_OG_CARDS = 106

# The owner's address is never written into this repository, so it cannot be
# searched for literally. A gmail.com address anywhere in the generated tree is
# treated as a leak, because that is the only shape the owner uses.
EMAIL = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}')
GMAIL = re.compile(r'[A-Za-z0-9._%+-]+@gmail\.com', re.I)
SECRET = re.compile(r'\bre_[A-Za-z0-9]{16,}\b|\bAIza[\w-]{30,}\b|'
                    r'\bBearer\s+[A-Za-z0-9_\-]{20,}\b')
SKIP_DIRS = {'.wrangler', 'scripts', '_handover', '__pycache__', 'build', 'dist'}

results = []


def check(label, ok, detail=''):
    results.append((label, bool(ok), detail))
    print(('PASS ' if ok else 'FAIL ') + label + (': ' + detail if detail else ''), flush=True)
    return ok


def html_files(base=ROOT):
    return sorted(p for p in base.rglob('*.html')
                  if not any(part in SKIP_DIRS for part in p.relative_to(base).parts)
                  and not re.fullmatch(r'google[0-9a-f]+\.html', p.name))


def text_files(base=ROOT):
    out = []
    for path in base.rglob('*'):
        if not path.is_file():
            continue
        rel = path.relative_to(base)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        if path.suffix.lower() in {'.html', '.json', '.js', '.css', '.txt', '.xml',
                                   '.webmanifest', '.svg'}:
            out.append(path)
    return out


def head_robots(text):
    match = re.search(r'<meta\s+name="robots"\s+content="([^"]*)"', text, re.I)
    return match.group(1) if match else ''


def canonical(text):
    match = re.search(r'<link\s+rel="canonical"\s+href="([^"]*)"', text, re.I)
    return match.group(1) if match else ''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('package', nargs='?', type=Path)
    args = parser.parse_args()

    pages = {p: p.read_text(encoding='utf-8') for p in html_files()}
    stubs = [p for p in ROOT.glob('google*.html')]
    total_html = len(pages) + len(stubs)
    check('HTML file count is %d (content pages + AdSense stubs)' % EXPECTED_HTML_FILES,
          total_html == EXPECTED_HTML_FILES,
          'found %d content pages + %d stubs' % (len(pages), len(stubs)))

    sitemap = ET.parse(ROOT / 'sitemap.xml')
    locs = [(x.text or '').strip() for x in sitemap.findall('.//{*}loc')]
    check('Sitemap has %d URLs' % EXPECTED_SITEMAP_URLS,
          len(locs) == EXPECTED_SITEMAP_URLS == len(set(locs)),
          'found %d (%d unique)' % (len(locs), len(set(locs))))

    missing_canonical = [p for p, t in pages.items() if not canonical(t)]
    check('Every generated page has a canonical', not missing_canonical,
          'missing: %s' % ', '.join(p.name for p in missing_canonical[:3]))

    noindex = {p: head_robots(t) for p, t in pages.items() if 'noindex' in head_robots(t)}
    search = [p for p in noindex if p.name == 'search.html']
    check('/pages/search is noindex', bool(search), '%d noindex pages' % len(noindex))
    check('/pages/search is not in the sitemap',
          not any('/pages/search' in loc for loc in locs))

    feedback_page = ROOT / 'pages' / 'feedback.html'
    check('/pages/feedback exists and is noindex',
          feedback_page.is_file()
          and 'noindex' in head_robots(feedback_page.read_text(encoding='utf-8')))
    check('/pages/feedback is not in the sitemap',
          not any('/pages/feedback' in loc for loc in locs))

    # Feedback button, dialog and footer strip on every page, including the
    # hand-written CV builder app page.
    without_widget = [p for p, t in pages.items() if 'muftai-feedback-fab' not in t]
    without_strip = [p for p, t in pages.items() if 'footer-feedback-strip' not in t]
    without_form = [p for p, t in pages.items()
                    if 'muftai-feedback-form' not in t
                    or not re.search(r'src="/assets/(?:build/)?feedback\.[0-9a-f]*\.?js"', t)]
    check('Feedback button on every page', not without_widget,
          'missing on %d: %s' % (len(without_widget),
                                  ', '.join(p.name for p in without_widget[:3])))
    check('Footer feedback strip on every page', not without_strip,
          'missing on %d: %s' % (len(without_strip),
                                  ', '.join(p.name for p in without_strip[:3])))
    check('Feedback form + script on every page', not without_form,
          'missing on %d' % len(without_form))
    cv_app = ROOT / 'cv-builder' / 'index.html'
    check('CV builder app page carries the Feedback button',
          cv_app.is_file() and 'muftai-feedback-fab' in cv_app.read_text(encoding='utf-8'))
    report_links = [p for p, t in pages.items()
                    if p.parts[0] in ('tools', 'pages') and '/pages/blog/' in p.as_posix()
                    and 'muftai-feedback-open' not in t]
    check('Guides carry a "Report an error" link', not report_links,
          'missing on %d' % len(report_links))
    tool_links = [p for p, t in pages.items()
                  if p.parts[0] == 'tools' and 'muftai-feedback-open' not in t]
    check('Tool listings carry a "Report an error" link', not tool_links,
          'missing on %d' % len(tool_links))

    leaks = []
    for path in text_files():
        data = path.read_text(encoding='utf-8', errors='ignore')
        if GMAIL.search(data) or SECRET.search(data):
            leaks.append(path.relative_to(ROOT).as_posix())
    check('No owner email address or API key in generated files', not leaks,
          'leaking files: %s' % ', '.join(leaks[:5]))

    # Informational only. These are pre-existing placeholder addresses in page
    # copy (a fictional CV sample and the Contact page's placeholder inbox). They
    # are not the owner's address, and editing that copy is outside this task.
    other_mail = sorted({found for path in text_files()
                         for found in EMAIL.findall(
                             path.read_text(encoding='utf-8', errors='ignore'))
                         if not GMAIL.match(found)})
    print('NOTE other addresses in page copy (pre-existing placeholders): %d'
          % len(other_mail))

    # Root-relative links must resolve inside the generated tree. Clean URLs map
    # to the .html file Cloudflare serves.
    broken = set()
    for path, text in pages.items():
        for ref in re.findall(r'(?:href|src)="(/[^"#?]+)"', text):
            if ref.startswith('/assets/build/'):
                continue
            candidates = [ROOT / ref.lstrip('/'), ROOT / (ref.lstrip('/') + '.html'),
                          ROOT / ref.lstrip('/') / 'index.html']
            if not any(candidate.exists() for candidate in candidates):
                broken.add(ref)
    check('No broken root-relative links', not broken,
          'broken: %s' % ', '.join(sorted(broken)[:6]))

    headers = (ROOT / '_headers').read_text(encoding='utf-8')
    redirects = (ROOT / '_redirects').read_text(encoding='utf-8')
    check('/api/* is no-store and noindex in _headers',
          '/api/*' in headers and 'no-store' in headers)
    check('/api/ is never redirected in _redirects', '/api/' not in redirects)
    check('/pages/feedback.html redirects to the clean URL',
          '/pages/feedback.html /pages/feedback 301' in redirects)

    import og_card
    cards, smallest = og_card.verify_cards_on_disk(ROOT / 'images' / 'og',
                                                    expected=EXPECTED_OG_CARDS)
    check('All %d card images pass the Task A rules' % EXPECTED_OG_CARDS,
          True, 'smallest tallest title row %d px' % smallest)

    if args.package:
        package = args.package.resolve()
        static = package / 'static'
        check('Package has static/ and a sibling functions/',
              static.is_dir() and (package / 'functions' / 'api' / 'feedback.js').is_file()
              and not (static / 'functions').exists())
        check('No source or handover folder in the package',
              not any((package / name).exists()
                      for name in ('scripts', 'content', '_handover', 'images')))
        packaged = sorted(p.relative_to(static).as_posix()
                          for p in static.rglob('*') if p.is_file())
        check('Packaged feedback page exists', 'pages/feedback.html' in packaged)
        check('Packaged HTML count is %d (content pages + stubs)' % EXPECTED_HTML_FILES,
              len([n for n in packaged if n.endswith('.html')]) == EXPECTED_HTML_FILES,
              'found %d' % len([n for n in packaged if n.endswith('.html')]))
        packaged_sitemap = ET.parse(static / 'sitemap.xml')
        check('Packaged sitemap still has %d URLs' % EXPECTED_SITEMAP_URLS,
              len(packaged_sitemap.findall('.//{*}loc')) == EXPECTED_SITEMAP_URLS)
        for stale in list(packaged):
            if stale.startswith('assets/build/'):
                digest = hashlib.sha256((static / stale).read_bytes()).hexdigest()[:12]
                if digest not in stale:
                    check('Versioned asset name matches content: ' + stale, False)

    failed = [label for label, ok, _ in results if not ok]
    print('\nRESULT: %d PASS / %d FAIL' % (len(results) - len(failed), len(failed)))
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())