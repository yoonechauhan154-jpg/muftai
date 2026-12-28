from pathlib import Path
import json, hashlib, re, sys, subprocess
import xml.etree.ElementTree as ET
from urllib.parse import urlsplit

root = Path(__file__).resolve().parents[2]
site = root / 'site'
original = Path('/mnt/c/Users/Lenovo/OneDrive/Desktop/muftai-seo-fixed')
sys.path.insert(0, str(site / 'scripts'))
from build_site import Page, html_files

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def snapshot():
    return {
        p.relative_to(site).as_posix(): digest(p)
        for p in site.rglob('*')
        if p.is_file() and '__pycache__' not in p.parts and '.wrangler' not in p.parts
    }

before = snapshot()
with (root / 'repeat-build.local.log').open('w', encoding='utf8') as log:
    subprocess.run([sys.executable, str(site / 'scripts/build_site.py')], cwd=site, stdout=log, stderr=log, check=True)
after = snapshot()
assert before == after, [x for x in before.keys() | after.keys() if before.get(x) != after.get(x)]

baseline = json.loads((root / 'ORIGINAL-HASHES.json').read_text(encoding='utf8'))
assert all((original / p).is_file() and digest(original / p) == h for p, h in baseline.items()), 'Original changed'

pages = html_files()
urls, schema_count = set(), 0
for path in pages:
    text = path.read_text(encoding='utf8')
    page = Page(text)
    if page.canonical and 'noindex' not in page.robots:
        assert page.canonical.startswith('https://muftai.pages.dev/')
        assert page.canonical not in urls
        urls.add(page.canonical)
    if '<head>' not in text:
        continue
    assert 'priceValidUntil' not in text, path
    assert not re.search(r'(src|href)="/(assets/(scripts\.js|styles\.css|site-ui\.css|chatbot\.js)|cv-builder/assets/styles\.css)"', text), path
    for match in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', text, re.S):
        data = json.loads(match[1])
        schema_count += 1
        def check(value):
            if isinstance(value, dict):
                for key in ['datePublished', 'dateModified']:
                    if key in value:
                        assert re.fullmatch(r'\d{4}-\d{2}-\d{2}(T.*)?', value[key]), (path, key, value[key])
                if value.get('name') == 'MuftAI Editorial Team':
                    assert value.get('@type') != 'Person', path
                for child in value.values():
                    check(child)
            elif isinstance(value, list):
                for child in value:
                    check(child)
        check(data)
    for asset in re.findall(r'(?:src|href|data-search-index)="(/assets/build/[^"#?]+)"', text):
        assert (site / asset.lstrip('/')).is_file(), (path, asset)

index = json.loads((site / 'assets/search-index.json').read_text(encoding='utf8'))
assert {'https://muftai.pages.dev' + x['url'] for x in index} == urls
sitemap = ET.parse(site / 'sitemap.xml')
sitemap_urls = {x.text for x in sitemap.findall('.//{*}loc')}
assert sitemap_urls == urls, (sitemap_urls - urls, urls - sitemap_urls)
search = (site / 'pages/search.html').read_text(encoding='utf8')
assert 'noindex' in Page(search).robots and 'Disallow: /pages/search' not in (site / 'robots.txt').read_text()
headers = (site / '_headers').read_text()
assert '! X-Robots-Tag' not in headers and '!X-Robots-Tag' not in headers
assert 'https://:version.muftai.pages.dev/*\n  X-Robots-Tag: noindex, nofollow' in headers

result = {
    'htmlFiles': len(pages),
    'indexableAndSearchablePages': len(urls),
    'schemaBlocksParsed': schema_count,
    'repeatBuildIdentical': True,
    'originalFilesUnchanged': len(baseline),
    'sitemapMatchesCanonicals': True,
    'searchCrawlAndNoindex': True,
    'versionedAssetsResolve': True,
    'deploymentPerformed': False,
}
(root / 'BUILD-TEST-RESULTS.local.json').write_text(json.dumps(result, indent=2), encoding='utf8')
print(json.dumps(result))
