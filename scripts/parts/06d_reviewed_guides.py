for _blog in BLOGS:
    _record = TOOL_EVIDENCE.get(_blog['tool_slug'])
    if not _record:
        continue
    _blog['title'] = _record['guide_title']
    _blog['description'] = _record['description']
    _blog['modified'] = _record['checked']
    _blog['reading_time'] = '3 min read'
    def _source_line(source):
        detail = source.get('supports', '')
        if source.get('status') != 'resolved':
            detail = f'<strong>UNVERIFIED:</strong> {source.get("status_detail", "Source check failed.")} {detail}'
        return f'<li><a href="{source["url"]}" rel="noopener noreferrer">{source["label"]}</a>: {detail}</li>'
    _sources = ''.join(_source_line(s) for s in _record['sources'])
    EXPANDED_GUIDES[_blog['slug']] = {
        'intro': f'<p>{_record["status"]} Sources checked {_record["checked"]}.</p><p>Use the checklist below to plan your own test. No successful output is claimed.</p>',
        'sections': [
            ('Before you start', f'<p>{_record["free"]}</p><p>{_record["paid"]}</p>'),
            ('Suggested workflow', '<ol class="list-panel">' + ''.join(f'<li>{s}</li>' for s in _record['workflow']) + '</ol>'),
            ('Example input — not a tested result', f'<blockquote>{_record["sample"]}</blockquote>'),
            ('What to record', f'<p>{_record["evaluation"]}</p>'),
            ('Limits and unresolved questions', '<ul class="list-panel">' + ''.join(f'<li>{s}</li>' for s in _record['limitations']) + '</ul>'),
            ('Official sources', f'<ul class="list-panel">{_sources}</ul>'),
        ],
        'verdict': f'<p>{_record["decision"]}</p>',
        'faqs': [('Was this a hands-on test?', _record['status'])],
    }
