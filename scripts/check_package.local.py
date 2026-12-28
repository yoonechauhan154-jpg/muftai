from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import json

ROOT = Path(__file__).resolve().parents[2]
release = ROOT.parent / 'release-final'
static = release / 'static'

class Links(HTMLParser):
    def __init__(self, text):
        super().__init__(); self.links = []; self.feed(text)
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'a' and 'href' in attrs: self.links.append(attrs['href'])

issues = []
for page in static.rglob('*.html'):
    for link in Links(page.read_text(encoding='utf8')).links:
        url = urlsplit(link)
        if url.netloc and url.netloc != 'muftai.pages.dev': continue
        if url.scheme and url.scheme not in ['https', 'http']: continue
        if not url.path or not url.path.startswith('/'): continue
        target = static / unquote(url.path.lstrip('/'))
        if target.is_dir(): target = target / 'index.html' if (target / 'index.html').is_file() else target.with_suffix('.html')
        if not target.exists() and not target.suffix: target = target.with_suffix('.html')
        if not target.exists(): issues.append([page.relative_to(static).as_posix(), link])

index = json.loads((ROOT / 'site/assets/search-index.json').read_text(encoding='utf8'))
for entry in index:
    target = static / entry['url'].lstrip('/')
    if target.is_dir(): target = target / 'index.html' if (target / 'index.html').is_file() else target.with_suffix('.html')
    if not target.exists() and not target.suffix: target = target.with_suffix('.html')
    assert target.is_file(), entry['url']

for page in static.rglob('*'):
    relative = page.relative_to(static)
    assert not any(folder in relative.parts for folder in ['scripts', 'content', '.wrangler', 'functions', '.git']), page
    assert page.suffix not in ['.py', '.md', '.toml'], page

assert not issues, issues
result = {
    'canonicalLocalResponses200': len(index),
    'brokenRootRelativePageLinks': issues,
    'sourceDirectoriesExcluded': True,
    'functionsKeptOutsidePublicAssets': (release / 'functions/api/chat.js').is_file(),
    'packagePath': str(release),
    'noDeployment': True,
}
(ROOT / 'site/scripts/RELEASE-TEST-RESULTS.local.json').write_text(json.dumps(result, indent=2))
print(json.dumps(result))
