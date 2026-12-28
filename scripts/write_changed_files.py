"""Write an original-vs-working-copy file manifest outside the public package."""
from pathlib import Path
import hashlib

phase = Path(__file__).resolve().parents[2]
working = phase / 'site'
original = Path('/mnt/c/Users/Lenovo/OneDrive/Desktop/muftai-seo-fixed')
report = phase.parent / 'CHANGED-FILES.md'

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def files(root):
    return {
        p.relative_to(root).as_posix(): digest(p)
        for p in root.rglob('*')
        if p.is_file() and '_handover' not in p.relative_to(root).parts
    }

old, new = files(original), files(working)
rows = []

def reason(path):
    parts = path.split('/')
    if path in {'_headers', '_redirects', 'robots.txt', 'sitemap.xml'}:
        return 'Technical crawlability, cache, redirect, preview-host or sitemap handling.'
    if path.startswith('content/'):
        return 'Added dated evidence/source records used by the generator; excluded from release static output.'
    if path.startswith('scripts/'):
        return 'Generator, publisher, packaging, validation, or source-level implementation change.'
    if path.startswith('assets/'):
        return 'Shared UI, search index, chatbot context, schema, or versioned asset change.'
    if path.startswith('functions/'):
        return 'Chatbot reference or Pages Function support change.'
    if path.startswith('cv-builder/'):
        return 'CV workflow, Hindi/PDF evidence, print styling, or claim qualification change.'
    if path.startswith('tools/'):
        return 'Tool listing facts, evidence status, schema, source links, or shared UI change.'
    if path.startswith('pages/blog/') or path == 'pages/blog.html':
        return 'Guide/article title, claim qualification, source links, schema, language metadata, or internal-link change.'
    if path.startswith('pages/') or path.startswith('author/') or path == 'index.html':
        return 'Shared trust, navigation, metadata, schema, content, or accessibility change.'
    if path.startswith('images/'):
        return 'Generated editorial/social image associated with changed page content.'
    return 'Build output or site configuration change required by the Days 1–30 implementation.'

for path in sorted(set(old) | set(new)):
    if path not in old:
        status = 'Added'
    elif path not in new:
        status = 'Removed'
    elif old[path] != new[path]:
        status = 'Changed'
    else:
        continue
    rows.append(f'| `{path}` | {status} | {reason(path)} |')

content = '''# MuftAI changed-file manifest

Compared with the original project at `/mnt/c/Users/Lenovo/OneDrive/Desktop/muftai-seo-fixed`.

The working tree compared here is `_handover/muftai-phase3-days1-30-2026-10-08/site`.
Unchanged files are intentionally omitted. `_handover` is temporary and is not part of the release allowlist.

| File | Status | Reason |
|---|---|---|
''' + '\n'.join(rows) + f'\n\n**Total changed/added/removed files:** {len(rows)}\n'
report.write_text(content, encoding='utf8')
print(f'Wrote {report} with {len(rows)} entries.')
