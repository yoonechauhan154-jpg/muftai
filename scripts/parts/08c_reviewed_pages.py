# A concise listing for checked records; avoids repeating the same facts in 14 sections.
_legacy_render_tool_page = render_tool_page
def render_tool_page(tool):
    record = TOOL_EVIDENCE.get(tool['slug'])
    if not record:
        return _legacy_render_tool_page(tool)
    category = next(c for c in CATEGORIES if c['slug'] == tool['category'])
    path = f'tools/{tool["slug"]}.html'
    bc = [('Home', '/'), (category['name'], '/pages/' + category['slug']), (tool['name'], '/tools/' + tool['slug'])]
    schema = {'@context':'https://schema.org', '@type':'Article', 'headline':record['title'],
              'url':url_for(path), 'dateModified':record['checked'], 'inLanguage': SITE_LANGUAGE,
              'author':AUTHOR_SCHEMA,
              'about':{'@type':'SoftwareApplication','name':tool['name'],'url':tool['official_url'],
                       'author':{'@type':'Organization','name':_TOOL_PUBLISHER_BY_SLUG.get(tool['slug'], tool['name']),
                                 'url':tool['official_url']}}}
    content = render_head(truncate_title(record['title'] + ' | MuftAI'), truncate_desc(record['description']), path,
                          breadcrumbs=bc, og_image=og_image_url('tool-' + tool['slug']), extra_links=render_json_ld(schema))
    content += f'<section class="section-panel"><h1>{record["title"]}</h1><p>{record["description"]}</p>'
    content += f'<p class="verified-note"><strong>Sources checked {record["checked"]}.</strong> {record["status"]}</p>'
    content += render_figure('/' + og_image_path('tool-' + tool['slug']), tool['name'] + ' editorial overview', 'Illustrative overview card; not a screenshot or test output.')
    content += '<div class="glass-card"><h2>Free access and paid limits</h2>'
    content += f'<p><strong>Free:</strong> {record["free"]}</p><p><strong>Paid:</strong> {record["paid"]}</p><h3>Claim checks for this listing</h3><ul class="list-panel">'
    def _source_line(source):
        detail = source.get('supports', '')
        if source.get('status') != 'resolved':
            detail = f'<strong>UNVERIFIED:</strong> {source.get("status_detail", "Source check failed.")} {detail}'
        return f'<li><a href="{source["url"]}" rel="noopener noreferrer">{source["label"]}</a> — {detail}</li>'
    content += ''.join(_source_line(s) for s in record['sources'])
    content += '</ul></div><h2>Before choosing this tool</h2>' + render_list(record['limitations'])
    content += f'<p>{record["decision"]}</p><p><a class="button button-primary" href="{tool["official_url"]}" rel="noopener noreferrer">Open official site</a></p>'
    content += f'<h2>Plan your own test</h2><p>{record["evaluation"]}</p><p><a href="/pages/blog/{tool["slug"]}-guide">{record["guide_title"]}</a></p>'
    content += f'<p><a href="/pages/{category["slug"]}">Browse {category["name"]}</a> · <a href="/pages/search">Search tools and guides</a></p>'
    content += render_author_box() + '</section>' + render_footer()
    write_file(os.path.join(ROOT_DIR, path), content)
    ALL_PAGES.append({'path':path,'title':record['title'],'priority':'0.8','lastmod':record['checked']})
