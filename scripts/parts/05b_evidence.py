# Reviewed facts have one source record, shared by listings/categories/chat context.
with open(os.path.join(ROOT_DIR, 'content', 'tool-evidence.json'), encoding='utf-8') as _evidence_file:
    TOOL_EVIDENCE = json.load(_evidence_file)
for _tool in TOOLS:
    _record = TOOL_EVIDENCE.get(_tool['slug'])
    if not _record:
        continue
    for _field in ('description', 'free', 'paid'):
        _tool[_field] = _record[_field]
    _tool['tagline'] = _record['title']
    _tool['features'] = [_record['free']]
    _tool['latest'] = []
    _tool['pros'] = [_record['decision']]
    _tool['cons'] = _record['limitations']
    _tool['steps'] = _record['workflow']
    _tool['prompts'] = [_record['sample']]
    _tool['tips'] = [_record['evaluation']]
    _tool['faq'] = [(f"What is free in {_tool['name']}?", _record['free']),
                    ('Has MuftAI tested this workflow?', _record['status'])]
