"""Write the HTTP status audit for all source URLs used by the reviewed records."""
from pathlib import Path
import json

phase = Path(__file__).resolve().parents[2]
content = phase / 'site' / 'content'
report = phase.parent / 'SOURCE-URL-STATUS.md'

records = json.loads((content / 'hindi-source-records.json').read_text(encoding='utf8'))
tools = json.loads((content / 'tool-evidence.json').read_text(encoding='utf8'))
sources = {}
for slug, record in records['records'].items():
    for source in record['sources']:
        sources.setdefault(source['url'], {'uses': [], 'status': source})['uses'].append(f'Hindi post: `{slug}`')
for slug, record in tools.items():
    for source in record.get('sources', []):
        sources.setdefault(source['url'], {'uses': [], 'status': source})['uses'].append(f'Reviewed tool: `{slug}`')

rows = []
for url in sorted(sources):
    source = sources[url]['status']
    rows.append(
        f'| `{url}` | {source.get("http_status", "unknown")} | {source.get("status", "unknown")} | '
        f'{"; ".join(sources[url]["uses"])} |'
    )
resolved = sum(1 for item in sources.values() if item['status'].get('status') == 'resolved')
failed = len(sources) - resolved
text = f'''# Source URL HTTP audit

Checked 8 October 2026 with redirected GET requests. A resolved URL means the final response was HTTP 200; it does not mean the page supports every claim made around it.

**Unique URLs:** {len(sources)}  
**HTTP 200 after redirects:** {resolved}  
**Blocked, timed out or otherwise unresolved:** {failed}

Failed or blocked sources are rendered on the affected pages with **UNVERIFIED** status. The source link remains visible so the attempted check is auditable.

| URL | HTTP | Result | Used by |
|---|---:|---|---|
''' + '\n'.join(rows) + '\n'
report.write_text(text, encoding='utf8')
print(f'Wrote {report}: {len(sources)} URLs, {resolved} resolved, {failed} unresolved.')
