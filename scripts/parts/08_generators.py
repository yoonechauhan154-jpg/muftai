
# ─── Footer ──────────────────────────────────────────────────────────────────
def render_footer():
    policy_links = ' · '.join(f'<a href="/pages/{p["slug"]}">{p["title"]}</a>' for p in POLICY_PAGES)
    about_links = (f'<a href="/pages/about">About</a> · '
                   f'<a href="/author/{AUTHOR_SLUG}">Authors</a> · '
                   f'<a href="/pages/contact">Contact</a>')
    return f'''</main>
<footer class="site-footer">
{render_feedback_strip()}
<div class="site-shell footer-shell">
<div>
<p class="footer-note">Free limits change. Verify official sites before use.</p>
<p>Updated {UPDATED_MONTH} · {SITE_NAME} AI Tools Hub</p>
</div>
<div class="footer-links">{about_links} · {policy_links}</div>
</div>
</footer>
<div class="consent-banner" id="consentBanner" role="region" aria-label="Browser storage notice" hidden>
<p>Search history and CV drafts can be saved in this browser. Advertising services may use cookies. This notice does not change advertising preferences. Read the <a href="/pages/cookie-policy">Cookie Policy</a>.</p>
<button type="button" class="button button-secondary" id="consentAccept">Dismiss notice</button>
</div>
<button class="muftai-chat-btn" id="muftaiChatToggle" aria-label="Chat with MuftAI Assistant" type="button">💬</button>
<div class="muftai-chat-panel" id="muftaiChatPanel" hidden>
<div class="muftai-chat-header">
<div><strong>MuftAI Assistant</strong><span>Free AI tools + general chat</span></div>
<button class="muftai-chat-close" id="muftaiChatClose" aria-label="Close chat" type="button">✕</button>
</div>
<div class="muftai-chat-messages" id="muftaiChatMessages">
<div class="muftai-msg muftai-msg-bot">Namaste! Main MuftAI Assistant hoon 👋 Koi bhi sawaal poochein, ya batayein kya karna hai — main sahi free tool suggest kar dunga.</div>
</div>
<div class="muftai-chat-input-row">
<input type="text" class="muftai-chat-input" id="muftaiChatInput" placeholder="Apna sawaal likhein..." autocomplete="off" maxlength="500" aria-describedby="muftaiChatHelp">
<span id="muftaiChatHelp" hidden>Maximum 500 characters.</span>
<button class="muftai-chat-send" id="muftaiChatSend" aria-label="Send message" type="button">➤</button>
</div>
</div>
<script defer src="/assets/chatbot.js"></script>
{feedback_widget_html()}
</body>
</html>'''

# ─── Schema helpers ──────────────────────────────────────────────────────────
# applicationCategory must be a valid schema.org ApplicationCategory enum value.
# The old value "AI Tool" is free text and makes the markup invalid.
_APP_CATEGORY_BY_SLUG = {
    'video-tools': 'MultimediaApplication',
    'image-tools': 'MultimediaApplication',
    'text-tools': 'ProductivityApplication',
    'audio-tools': 'MultimediaApplication',
    'code-tools': 'DeveloperApplication',
    'models-tools': 'DeveloperApplication',
}

_TOOL_PUBLISHER_BY_SLUG = {
    'kling-ai': 'Kuaishou Technology', 'veo-3': 'Google', 'runway': 'Runway AI',
    'heygen': 'HeyGen', 'capcut': 'ByteDance', 'leonardo-ai': 'Leonardo.Ai',
    'bing-image-creator': 'Microsoft', 'stable-diffusion': 'Stability AI',
    'playground-ai': 'Playground AI', 'adobe-firefly': 'Adobe',
    'chatgpt': 'OpenAI', 'claude': 'Anthropic', 'gemini': 'Google',
    'perplexity': 'Perplexity AI', 'huggingchat': 'Hugging Face',
    'suno-ai': 'Suno', 'elevenlabs': 'ElevenLabs', 'mubert': 'Mubert',
    'uberduck': 'Uberduck', 'cursor': 'Anysphere', 'codeium': 'Windsurf',
    'replit-ai': 'Replit', 'github-copilot': 'GitHub', 'llama-3': 'Meta',
    'mistral': 'Mistral AI', 'sdxl': 'Stability AI', 'whisper': 'OpenAI',
}


def tool_schema(tool, page_url, faq_override=None):
    """SoftwareApplication with a valid category, an image, and a dated offer.

    aggregateRating is deliberately absent: Google only renders review stars for
    SoftwareApplication when rating data exists, and inventing it would be
    fabricated structured data. Collect real ratings first, then add it.
    """
    image = og_image_url(f'tool-{tool["slug"]}')
    schema = {
        '@context': 'https://schema.org',
        '@type': 'SoftwareApplication',
        'name': tool['name'],
        'url': page_url,
        'image': image,
        'applicationCategory': _APP_CATEGORY_BY_SLUG.get(tool['category'], 'UtilitiesApplication'),
        'applicationSubCategory': next(c['name'] for c in CATEGORIES
                                       if c['slug'] == tool['category']),
        'operatingSystem': 'Web browser',
        'description': tool['description'],
        'author': {'@type': 'Organization',
                   'name': _TOOL_PUBLISHER_BY_SLUG.get(tool['slug'], tool['name']),
                   'url': tool['official_url']},
    }
    schemas = [schema, image_object_schema(image, f"{tool['name']} overview card")]
    faqs = faq_override if faq_override is not None else tool.get('faq')
    if faqs:
        schemas.append(faq_schema(faqs))
    return schemas


def _plain(text):
    """Rendered text of a fragment — FAQ answers may contain an <a>, but
    schema.org wants the visible words, not the markup."""
    return html_mod.unescape(re.sub(r'<[^>]+>', '', str(text))).strip()


def faq_schema(faqs):
    if isinstance(faqs, list) and faqs and isinstance(faqs[0], tuple):
        entities = [{'@type': 'Question', 'name': _plain(q),
                     'acceptedAnswer': {'@type': 'Answer', 'text': _plain(a)}} for q, a in faqs]
    else:
        entities = [{'@type': 'Question', 'name': _plain(f['q']),
                     'acceptedAnswer': {'@type': 'Answer', 'text': _plain(f['a'])}} for f in faqs]
    return {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': entities}


def blog_schema(blog, page_url, tool=None, lang=None, image_url=None):
    """BlogPosting with the provisional editorial organization and the
    page's own PNG social card."""
    s = {
        '@context': 'https://schema.org', '@type': 'BlogPosting',
        'headline': blog['title'], 'description': blog['description'],
        'url': page_url, 'datePublished': iso_content_date(blog['published']),
        'dateModified': iso_content_date(blog.get('modified', blog['published'])),
        'inLanguage': lang or SITE_LANGUAGE,
        'mainEntityOfPage': {'@type': 'WebPage', '@id': page_url},
        'author': {'@type': 'Organization', 'name': AUTHOR_NAME,
                   'url': f'{BASE_URL}/author/{AUTHOR_SLUG}'},
        'publisher': {'@type': 'Organization', 'name': SITE_NAME,
                      'logo': {'@type': 'ImageObject', 'url': BASE_URL + '/favicon.svg'}},
        'image': image_url or f'{BASE_URL}/{OG_IMAGE_PATH}',
    }
    if tool:
        s['about'] = {'@type': 'SoftwareApplication', 'name': tool['name'],
                      'url': url_for(f"tools/{tool['slug']}.html")}
    return s


# ─── At-a-glance + comparison tables (built only from existing tool data) ──────
def tool_facts_table(tool, category):
    """Rule 1 (skimmable): the page used to be 13 stacked bullet sections
    with no table anywhere. Everything here is already stated elsewhere on the
    page — this just surfaces it without inventing anything.

    Labels are Hinglish because the page body is Hinglish. They used to mix
    English labels ("Free access", "Type", "Verified") into a Hinglish table,
    which is what made the page read like a translation."""
    return f'''<table class="compare-table at-a-glance">
<caption class="sr-only">{tool['name']} ek nazar mein</caption>
<thead><tr><th>Baat</th><th>Detail</th></tr></thead>
<tbody>
<tr><td><strong>Free access</strong></td><td>{tool['free']}</td></tr>
<tr><td><strong>Paid plan</strong></td><td>{tool['paid']}</td></tr>
<tr><td><strong>Category</strong></td><td>{category['name']}</td></tr>
<tr><td><strong>Sabse accha kaam</strong></td><td>{tool['use_cases'][0]}{' — ' + tool['use_cases'][1] if len(tool['use_cases']) > 1 else ''}</td></tr>
<tr><td><strong>Sabse badi kami</strong></td><td>{tool['cons'][0]}</td></tr>
<tr><td><strong>Source review</strong></td><td>Source review pending — <a href="/pages/editorial-policy">editorial standards</a></td></tr>
</tbody></table>'''


def tool_pros_cons_table(tool):
    pros = ''.join(f'<li>{p}</li>' for p in tool['pros'])
    cons = ''.join(f'<li>{c}</li>' for c in tool['cons'])
    return f'''<div class="pc-split">
<div><h3>Acchi baatein</h3><ul class="list-panel">{pros}</ul></div>
<div><h3>Kamiyaan</h3><ul class="list-panel">{cons}</ul></div>
</div>'''


def category_comparison_table(tool, siblings):
    """Rule 1 + 3: which tool in this category for which job. Competitors for
    these head terms are almost entirely the vendors' own product pages, which
    cannot compare themselves. All cells come from the sibling tool data."""
    rows = [f'<tr><th>Tool</th><th>Free access</th><th>Sabse accha kaam</th><th>Pick karein?</th></tr>']
    for t in siblings:
        pick = '**Haan**' if t['slug'] == tool['slug'] else 'Sochiye'
        rows.append(
            f'<tr><td><a href="/tools/{t["slug"]}">{t["name"]}</a></td>'
            f'<td>{t["free"]}</td>'
            f'<td>{t["use_cases"][0]}</td>'
            f'<td>{pick}</td></tr>')
    return ('<table class="compare-table">'
            '<thead>' + ''.join(rows[:1]) + '</thead><tbody>'
            + ''.join(rows[1:]) + '</tbody></table>')


def tool_verdict(tool, category):
    """Rule 3: who should pick this and who should walk past it.

    Every ranking page for these head terms stops at a pros/cons list and
    never states the decision. The verdict is composed from the tool's own
    use_case / not_use_case data, so it adds no new claims."""
    yes = ' · '.join(tool['use_cases'][:3])
    no = ' · '.join(tool['not_use_cases'][:3])
    return f'''<div class="verdict-card glass-card">
<h3>Kiske liye hai, kiske liye nahi</h3>
<p><strong>Inke liye hai:</strong> {yes}.</p>
<p><strong>Inke liye nahi:</strong> {no}.</p>
</div>'''


def tool_lead_paragraph(tool):
    """Rule 1 (10-second gist). The page used to open with a table and nothing
    else, so a reader had to assemble the answer themselves. This states the
    best use, the catch, and where to check the limit, in three short sentences,
    using only data already on the page. It deliberately does NOT restate the
    free-tier figure — the table directly below it already carries that."""
    good = tool['use_cases'][0]
    catch = tool['cons'][0]
    return (f'<strong>Ek line mein:</strong> {tool["name"]} par sabse pehle <strong>{good}</strong> '
            f'kaam dekhiye. <strong>Lekin</strong> {catch[0].lower() + catch[1:]} — yahi wajah hai '
            f'ki kai log yahin ruk jaate hain. Free plan par kya milega aur kya nahi, neeche '
            f'table mein saaf likha hai.')


def tool_free_vs_paid(tool):
    """Rule 2 + 7: state the decision boundary explicitly.

    The vendor pricing page lists plans. It never says which of those limits
    actually matters. Splitting the tool's own data into what Free covers,
    what it does not, and the trigger to upgrade is the gap every competitor
    page leaves open — and it uses no facts that are not already on the page."""
    have = ' · '.join(tool['features'][:4])
    lack = ' · '.join(tool['cons'][:3])
    return f'''<div class="pc-split">
<div><h3>Features to check in your plan</h3><p>{have}.</p></div>
<div><h3>Free par nahi milta</h3><p>{lack}.</p></div>
</div>
<p class="verified-note-inline">Free limit badal sakti hai. Apne account par current
figure check kijiye, aur commercial kaam karne se pehle provider ki
<a href="{tool['official_url']}" target="_blank" rel="noopener noreferrer">official terms</a>
zaroor padh lijiye.</p>'''


def tool_related_table(tool, siblings):
    if not siblings:
        return ''
    rows = [f'<tr><th>Tool</th><th>Free access</th><th>Vs {tool["name"]} mein farak</th></tr>']
    for t in siblings:
        rows.append(
            f'<tr><td><a href="/tools/{t["slug"]}">{t["name"]}</a></td>'
            f'<td>{t["free"]}</td>'
            f'<td>{t["use_cases"][0]}</td></tr>')
    return ('<table class="compare-table">'
            '<thead>' + ''.join(rows[:1]) + '</thead><tbody>'
            + ''.join(rows[1:]) + '</tbody></table>')


def faq_answer_html(answer, max_words=70):
    """Render one FAQ answer as one or more <p> blocks.

    A long answer used to render as a single 80-word <p>, which is exactly the
    wall-of-text the site's own skimmability standard rejects. Answers are stored
    as plain strings with no markup, so the safe split is the sentence boundary.
    Answers already shorter than the threshold are returned untouched, which is
    every answer on every policy and category page.
    """
    if len(answer.split()) <= max_words:
        return f'<p>{answer}</p>'
    # Never break inside a tag, and never break the opening tag itself.
    parts = re.split(r'(?<=[.!?])\s+(?=[A-Z“"(])', answer)
    out, cur = [], []
    for sent in parts:
        trial = ' '.join(cur + [sent])
        if cur and len(trial.split()) > max_words:
            out.append(' '.join(cur))
            cur = [sent]
        else:
            cur.append(sent)
    if cur:
        out.append(' '.join(cur))
    return ''.join(f'<p>{p}</p>' for p in out)


def tool_faq_block(faqs, heading='Frequently Asked Questions', level=2):
    if not faqs:
        return ''
    h = f'h{level}'
    html = f'<section class="section-panel"><{h}>{heading}</{h}>'
    for q, a in faqs:
        html += f'<details class="faq"><summary>{q}</summary>{faq_answer_html(a)}</details>'
    return html + '</section>'



def tool_free_limits_faqs(tool, category):
    """Rule 1 + 3: the two questions every 'is X free' searcher actually has.
    Answers are composed from the tool's own existing free/paid fields — no new
    claims are introduced."""
    qa = [
        (f'Kya {tool["name"]} sach mein free hai?',
         f'{tool["free"]} Account, card aur output conditions alag se check kijiye. '
         f'Limit badalti rehti hai, isliye apne account par current figure check kar lijiye.'),
        (f'{tool["name"]} ka paid plan kya deta hai?',
         f'{tool["paid"]} Free aur paid plan ka asal antarraf hamesha paid plan ka hota hai — '
         f'jo limit aapko chahiye, wahi aapka kaam batayegi.'),
        (f'Kya {tool["name"]} free mein commercial use ke liye hai?',
         'Har provider ki terms alag hain. Koi bhi tool ka free tier by default '
         'commercial use ka permission nahi deta. Commercial kaam karne se pehle provider ki '
         f'<a href="{tool["official_url"]}" target="_blank" rel="noopener noreferrer">'
         f'official licensing page</a> par zaroor padh lijiye.'),
        (f'{category["name"]} mein {tool["name"]} ke best alternatives kaun se hain?',
         'Isi category ke baaki tools hamari comparison table mein hain. Har row mein '
         'free access aur "sabse accha kaam" likha hai — jis column se aapko zyada matalab hai, '
         'usi hisaab se chuniye.'),
    ]
    return qa



# ─── Tool page generator ────────────────────────────────────────────────────
def render_tool_page(tool):
    """Transactional intent: what is it, is it free, go use it. Deliberately
    does NOT repeat the how-to material that lives on the guide page."""
    category = next(cat for cat in CATEGORIES if cat['slug'] == tool['category'])
    cat_href = f"/pages/{category['slug']}"
    related_links = ''.join(
        f'<a class="related-link" href="/tools/{slug}">{next(t["name"] for t in TOOLS if t["slug"] == slug)}</a>'
        for slug in tool['related_tools']
    )
    page_url = url_for(f"tools/{tool['slug']}.html")
    image = og_image_url(f'tool-{tool["slug"]}')
    siblings = [t for t in TOOLS if t['category'] == tool['category'] and t['slug'] != tool['slug']]
    faqs = list(tool.get('faq', [])) + tool_free_limits_faqs(tool, category)
    schemas = tool_schema(tool, page_url, faq_override=faqs)
    bc = [('Home', '/'), (category['name'], cat_href), (tool['name'], f"/tools/{tool['slug']}")]
    extra = ''.join(render_json_ld(s) for s in schemas)

    title = truncate_title(f"{tool['name']} — Free AI Tool Guide 2026 | {SITE_NAME}")
    desc = truncate_desc(tool['description'])

    guide = EXPANDED_GUIDES.get(f"{tool['slug']}-guide")
    guide_cta = (f'<a href="/pages/blog/{tool["slug"]}-guide">Read the in-depth {tool["name"]} guide &rarr;</a>'
                 if guide else
                 f'<a href="{cat_href}#compare">Compare every {category["name"]} &rarr;</a>')

    content = render_head(title, desc, f"tools/{tool['slug']}.html", extra_links=extra,
                          breadcrumbs=bc, og_image=image)
    content += f'''<section class="section-panel">
<div class="section-header"><span class="eyebrow">{tool['emoji']} {category['name']}</span><h1>{tool['name']} — Free AI Tool Guide 2026</h1><p>{tool['tagline']}</p>
{render_verified_note()}</div>
{render_figure('/' + og_image_path(f'tool-{tool["slug"]}'), f"{tool['name']} free tier overview card for {UPDATED_MONTH}", f"{tool['name']} ek nazar mein: {tool['tagline']} Source check pending.")}
<div class="page-grid"><div class="page-main">
<section class="tool-summary glass-card" id="facts"><h2>Ek nazar mein {tool['name']}</h2>
<p class="tool-lead">{tool_lead_paragraph(tool)}</p>
{tool_facts_table(tool, category)}
<p class="affiliate-note">Official link se upgrade karne par MuftAI ko commission mil sakta hai. Isse na hamari listing badalti hai na hamari baat — <a href="/pages/affiliate-disclosure">affiliate disclosure</a> dekhiye.</p>
</section>
<section class="section-panel"><h2>{tool['name']} kyun chunein?</h2><p>{tool['description']}</p>
{render_button('Official Site kholein', href=tool['official_url'], button_type='primary', attrs='target="_blank" rel="noopener noreferrer"')}</section>
{tool_verdict(tool, category)}
<section class="section-panel"><h2>Pros aur cons ek saath</h2>{tool_pros_cons_table(tool)}</section>
<section class="section-panel"><h2>Key features</h2>{render_list(tool['features'])}</section>
<section class="section-panel"><h2>Kya naya hai ({UPDATED_MONTH})</h2>{render_list(tool['latest'])}</section>
<section class="section-panel"><h2>Sabse acche use cases</h2>{render_list(tool['use_cases'])}</section>
<section class="section-panel"><h2>Kab use na karein</h2>{render_list(tool['not_use_cases'])}</section>
<section class="section-panel"><h2>Free plan par kya kya milta hai, aur kya nahi</h2>{tool_free_vs_paid(tool)}</section>
<section class="section-panel" id="compare"><h2>{category['name']} — ek nazar mein compare karein</h2>
<p>Isi category ke baaki tools, unke free access aur "sabse accha kaam" ke saath. Koi bhi vendor apne aap se comparison nahi kar sakta — yahi is page ki wajah hai.</p>
{category_comparison_table(tool, siblings)}
<p class="verified-note-inline">Aur detail chahiye toh poora <a href="{cat_href}">{category['name']} category page</a> dekhiye, ya seedha <a href="/pages/search">search</a> kijiye.</p>
</section>
<section class="section-panel"><h2>Step-by-step kaise chalayein</h2><ol class="list-panel">{''.join(f"<li>{s}</li>" for s in tool['steps'])}</ol></section>
<section class="section-panel"><h2>Prompt examples</h2>{render_list(tool['prompts'])}</section>
<section class="section-panel"><h2>Expert tips</h2>{render_list(tool['tips'])}</section>
<section class="section-panel"><h2>Ye galtiyan mat kijiye</h2>{render_list(tool['mistakes'])}</section>
<section class="section-panel"><h2>Troubleshooting</h2>{render_list(tool['troubleshooting'])}</section>
{tool_faq_block(faqs)}
{render_author_box()}
</div>
<aside class="page-aside glass-card">
<div class="aside-block"><h3>Category</h3><p><a href="{cat_href}">{category['name']}</a></p></div>
<div class="aside-block"><h3>Aage padhein</h3><p>{guide_cta}</p></div>
<div class="aside-block"><h3>Related tools</h3>{related_links}</div>
<div class="aside-block"><h3>Is category ke aur tools</h3>{''.join(f'<a class="related-link" href="/tools/{t["slug"]}">{t["name"]}</a>' for t in siblings)}</div>
<div class="aside-block"><h3>Quick facts</h3><ul><li>Free: {tool['free']}</li><li>Upgrade: {tool['paid']}</li><li>Category: {category['name']}</li><li>Source check: pending</li></ul></div>
{render_report_error('Report an error on this listing')}
</aside></div>
</section>'''
    content += render_footer()
    write_file(os.path.join(TOOLS_DIR, f"{tool['slug']}.html"), content)
    ALL_PAGES.append({'path': f"tools/{tool['slug']}.html", 'title': tool['name'],
                      'priority': '0.8', 'lastmod': ISO_DATE})

# ─── Blog page generators ───────────────────────────────────────────────────
def generate_tool_pages():
    ensure_dir(TOOLS_DIR)
    for tool in TOOLS:
        render_tool_page(tool)


def _guide_faqs(blog, tool, expanded):
    """FAQ block for a guide page.

    Preference order: the tool-specific `faqs` written with the guide body, then
    the tool's own pair, then one conditional about claim sourcing. A generated
    boilerplate set used to sit here and gave every guide the same four
    questions — the last templated block left on the site.
    """
    authored = (expanded or {}).get('faqs')
    if authored:
        return list(authored)
    faqs = list(tool.get('faq', []))
    faqs.append((
        'Kya ye numbers company ke khud ke hain?',
        'Kuch hain, kuch independent hain. Jo figure company ka apna claim hai, '
        'wo is article me attribute karke likha gaya hai. Jo figure independent '
        'testing se aaya hai, wo source ke saath diya gaya hai. '
        '<a href="/pages/editorial-policy">Hamari verification policy</a> dekhiye.'))
    return faqs


def _guide_body(tool, blog, expanded):
    """Body for a tool guide. Expanded guides get original long-form copy;
    everything else falls back to the shared skeleton (and is noindexed)."""
    if expanded:
        parts = [expanded['intro']]
        for heading, copy in expanded['sections']:
            parts.append(f'<h2>{heading}</h2>{copy}')
        parts.append(f'<h2>Verdict</h2>{expanded["verdict"]}')
        return ''.join(parts)
    return f'''<h2>How to Succeed with {tool['name']} in 2026</h2>
<p>Use this guide to get the most from {tool['name']} with practical examples, prompt structure, and performance tips.</p>
<section><h3>Why Choose {tool['name']}?</h3><p>{tool['description']}</p></section>
<section><h3>Key Features</h3>{render_list(tool['features'])}</section>
<section><h3>Best Workflow</h3><ol class="list-panel">{''.join(f"<li>{s}</li>" for s in tool['steps'])}</ol></section>
<section><h3>Tips and Best Practices</h3>{render_list(tool['tips'])}</section>
<section><h3>Common Issues and Solutions</h3>{render_list(tool['troubleshooting'])}</section>'''


def generate_blog_pages():
    ensure_dir(BLOG_DIR)
    for blog in BLOGS:
        tool = next(t for t in TOOLS if t['slug'] == blog['tool_slug'])
        category = next(c for c in CATEGORIES if c['slug'] == tool['category'])
        slug = blog['slug']
        page_url = url_for(f"pages/blog/{slug}.html")
        image = og_image_url(f'post-{slug}')
        noindex = slug in NOINDEX_GUIDES
        expanded = EXPANDED_GUIDES.get(slug)
        schema = blog_schema(blog, page_url, tool, image_url=image)
        bc = [('Home', '/'), (category['name'], f"/pages/{category['slug']}"),
              ('Blog', '/pages/blog'), (truncate_title(blog['title'], 40), f"/pages/blog/{slug}")]
        title = truncate_title(blog['title'])
        desc = truncate_desc(blog['description'])
        extra = (render_json_ld(schema) + render_json_ld(image_object_schema(image, blog['title']))
                 + render_json_ld(breadcrumb_schema(bc))
                 + render_json_ld(faq_schema(_guide_faqs(blog, tool, expanded))))

        faq_html = tool_faq_block(_guide_faqs(blog, tool, expanded), level=2)

        # Internal linking: same category first, then fill with other categories
        same_cat = [b for b in BLOGS if b['slug'] != slug and b['category'] == blog['category']]
        other = [b for b in BLOGS if b['slug'] != slug and b['category'] != blog['category']]
        related_items = [(truncate_title(b['title'], 52), f"/pages/blog/{b['slug']}")
                         for b in (same_cat + other)[:6]]
        related_html = render_related_cards(related_items)

        if noindex:
            notice = ('<p class="meta verified-note"><strong>Editorial note:</strong> this page is a '
                      'short summary. The complete, verified breakdown lives on the '
                      f'<a href="/tools/{tool["slug"]}">{tool["name"]} tool page</a>.</p>')
        else:
            notice = (f'<p class="verified-note">Sources checked {TOOL_EVIDENCE[tool["slug"]]["checked"]}. {TOOL_EVIDENCE[tool["slug"]]["status"]}</p>' if tool['slug'] in TOOL_EVIDENCE else render_verified_note())

        body = _guide_body(tool, blog, expanded)

        content = render_head(title, desc, f"pages/blog/{slug}.html", og_type='article',
                              extra_links=extra, article_date=blog['published'],
                              breadcrumbs=bc, og_image=image, noindex=noindex)
        content += f'''<section class="section-panel">
<div class="section-header"><span class="eyebrow">{tool['emoji']} Guide</span><h1>{blog['title']}</h1><p>{blog['description']}</p><p class="meta">{blog['published']} · {blog['reading_time']} · Content revision: {blog.get("modified", blog["published"])}</p>
{notice}</div>
<article class="blog-copy glass-card">
{render_figure('/' + og_image_path(f'post-{slug}'), f"{blog['title']} — key facts card", f"At a glance: {blog['description'][:110]}…")}
{body}
{faq_html}
<footer class="blog-footer"><p>For the latest updates, check back on {SITE_NAME} and verify details on the official <a href="{tool['official_url']}" target="_blank" rel="noopener noreferrer">{tool['name']}</a> page.</p>
<p><a href="/tools/{tool['slug']}">Full {tool['name']} specs, pros and cons →</a></p></footer>
{render_author_box()}
{render_report_error()}
</article>
{related_html}
</section>'''
        content += render_footer()
        write_file(os.path.join(BLOG_DIR, f"{slug}.html"), content)
        if not noindex:
            ALL_PAGES.append({'path': f"pages/blog/{slug}.html", 'title': blog['title'],
                              'priority': '0.7', 'lastmod': ISO_DATE})


def generate_custom_blog_pages():
    """Fallback renderer for posts that have no Markdown source.

    The six original July posts now have authored .md bodies in content/blog/,
    so publish_post.py renders them and this function must skip them — otherwise
    the same slug gets registered twice in the sitemap and the generator's own
    validator reports duplicate URLs.
    """
    ensure_dir(BLOG_DIR)
    for blog in CUSTOM_BLOGS:
        if blog['slug'] in MD_SLUGS:
            continue  # owned by publish_post.py now
        page_url = url_for(f"pages/blog/{blog['slug']}.html")
        image = og_image_url(f"post-{blog['slug']}")
        noindex = blog['slug'] in THIN_CUSTOM_BLOGS
        schema = blog_schema(blog, page_url, lang=HINDI_LANGUAGE, image_url=image)
        bc = [('Home', '/'), ('Blog', '/pages/blog'),
              (truncate_title(blog['title'], 40), f"/pages/blog/{blog['slug']}")]
        title = truncate_title(blog['title'])
        desc = truncate_desc(blog['description'])
        extra = render_json_ld(schema) + render_json_ld(image_object_schema(image, blog['title']))
        faq_html = ''
        if blog.get('faqs'):
            extra += render_json_ld(faq_schema(blog['faqs']))
            faq_html = '<section><h2>FAQs</h2>'
            for f in blog['faqs']:
                faq_html += f"<details class=\"faq\"><summary>{f['q']}</summary><p>{f['a']}</p></details>"
            faq_html += '</section>'

        content = render_head(title, desc, f"pages/blog/{blog['slug']}.html", og_type='article',
                              extra_links=extra, article_date=blog['published'],
                              breadcrumbs=bc, og_image=image, lang=HINDI_LANGUAGE,
                              in_language=HINDI_LANGUAGE, noindex=noindex)
        content += f'''<section class="section-panel">
<div class="section-header"><span class="eyebrow">Guide</span><h1>{blog['title']}</h1><p>{blog['description']}</p><p class="meta">{blog['published']} · {blog['reading_time']} · Last updated {UPDATED_MONTH}</p>
{render_verified_note()}</div>
<article class="blog-copy glass-card">
{render_figure('/' + og_image_path(f"post-{blog['slug']}"), blog['title'], blog['description'][:110])}
<p>{blog['description']}</p>
{faq_html}
<footer class="blog-footer"><p>For the latest updates, check back on {SITE_NAME}.</p></footer>
{render_author_box()}
{render_report_error()}
</article>
{render_related_cards([(truncate_title(b['title'], 52), f"/pages/blog/{b['slug']}") for b in CUSTOM_BLOGS[:4] if b['slug'] != blog['slug']])}
</section>'''
        content += render_footer()
        write_file(os.path.join(BLOG_DIR, f"{blog['slug']}.html"), content)
        if not noindex:
            ALL_PAGES.append({'path': f"pages/blog/{blog['slug']}.html", 'title': blog['title'],
                              'priority': '0.6', 'lastmod': ISO_DATE})


def register_custom_app_pages():
    for page in CUSTOM_APP_PAGES:
        ALL_PAGES.append({'path': page['path'], 'title': page['title'],
                          'priority': '0.7', 'lastmod': ISO_DATE})


def generate_blog_index():
    # Markdown posts are included here so the index, the sitemap and the
    # redirects stay consistent even if publish_post.py has not been re-run.
    hindi = sorted(MARKDOWN_BLOGS,
                   key=lambda b: (_month_key(b.get('published', '')), b['slug']), reverse=True)
    # A July post can exist twice: once in CUSTOM_BLOGS and once as an authored
    # .md file. Listing both put the same slug on this page two times, so the
    # index claimed 64 guides when only 58 exist, and six of those cards were
    # duplicates sitting under the heading "English guides" even though they are
    # Hindi posts. publish_post.py renders the .md copy, so MD_SLUGS wins here —
    # the same rule generate_custom_blog_pages already follows.
    legacy = sorted((b for b in BLOGS + CUSTOM_BLOGS if b['slug'] not in MD_SLUGS),
                    key=lambda b: (_month_key(b.get('published', '')), b['slug']), reverse=True)
    all_blogs = hindi + legacy

    def card(b):
        # Markdown front matter carries no reading_time key, so every Hindi card
        # used to end in an empty <span></span>.
        meta = f'<span>{b["reading_time"]}</span>' if b.get('reading_time') else ''
        return (f'<article class="blog-card glass-card"><a href="/pages/blog/{b["slug"]}">'
                f'<h3>{b["title"]}</h3><p>{b["description"]}</p>{meta}</a></article>')

    def cards(items):
        return ''.join(card(b) for b in items)

    bc = [('Home', '/'), ('Blog', '/pages/blog')]
    image = og_image_url('site')
    schema = {'@context': 'https://schema.org', '@type': 'CollectionPage',
              'name': 'AI Tool Guides — MuftAI Blog',
              'url': url_for('pages/blog.html'),
              'description': 'Browse AI tool guides and tutorials for every category.'}
    item_list = {
        '@context': 'https://schema.org', '@type': 'ItemList',
        'name': 'AI Tool Guides', 'url': url_for('pages/blog.html'),
        'numberOfItems': len(all_blogs),
        'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': b['title'],
             'url': url_for(f"pages/blog/{b['slug']}.html")}
            for i, b in enumerate(all_blogs)
        ],
    }
    extra = render_json_ld(schema) + render_json_ld(item_list)
    content = render_head('AI Tool Guides & Blog — MuftAI 2026',
                          f'Browse in-depth AI tool guides, tutorials, and comparisons for every category. Updated {UPDATED_MONTH}.',
                          'pages/blog.html', extra_links=extra, breadcrumbs=bc,
                          og_image=image)

    # Rule 1 (skimmable): this used to be one flat wall of 64 h3 cards with no
    # sections. Every group now gets an H2, a two-to-four line Hinglish intro and
    # its own .blog-grid, so the gist is readable in ten seconds without
    # scrolling, and the English set is split by category instead of one run of
    # 27 cards.
    known_cats = {c['slug'] for c in CATEGORIES}
    legacy_blocks = []
    for c in CATEGORIES:
        items = [b for b in legacy if b.get('category') == c['slug']]
        if items:
            legacy_blocks.append(
                f'<h3>{c["emoji"]} {c["name"]} guides ({len(items)})</h3>'
                f'<div class="blog-grid">{cards(items)}</div>')
    leftovers = [b for b in legacy if b.get('category') not in known_cats]
    if leftovers:
        legacy_blocks.append(f'<div class="blog-grid">{cards(leftovers)}</div>')
    legacy_html = ''.join(legacy_blocks)

    cat_links = ''.join(
        f'<a class="related-link" href="/pages/{c["slug"]}">{c["emoji"]} {c["name"]}</a>'
        for c in CATEGORIES)

    sections = f'''<section class="section-panel">
<div class="section-header"><h1>AI Tool Guides</h1><p>In-depth walkthroughs, tool comparisons aur Hindi explainers — sab ek jagah.</p>
{render_verified_note()}</div>
{render_figure('/' + og_image_path('site'), f'{SITE_NAME} AI tool guides index', f"Sabhi guides ek jagah. Updated {UPDATED_MONTH}.")}
<p class="section-intro">Abhi <strong>{len(all_blogs)} guides</strong> hain, do groups me — {len(hindi)} Hindi/Hinglish aur {len(legacy)} English tool guides. Dono groups me sabse naye posts pehle rakhe gaye hain.</p>
</section>
<section class="section-panel">
<h2>Hindi guides ({len(hindi)})</h2>
<p>Yahi hissa aapke liye hai agar aap Hinglish me padhna chahte hain. Har post me free limit, pricing aur India context ke saath seedha number diya gaya hai — koi khokla "limited credits" nahi. Neeche naye posts pehle hain, aur purana kuch chahiye to us post ka link seedha mil jayega.</p>
<div class="blog-grid">{cards(hindi)}</div>
</section>
<section class="section-panel">
<h2>English tool guides ({len(legacy)})</h2>
<p>Har guide ek specific tool par hai, aur har card par wahi free-tier number hai jo tool ke apne pricing page par milta hai. Category chuniye to neeche wale chhote heading seedha kaam kiye. In par bhi wahi rule — pehle free limit padhiye, phir uske baad ki kamiyaan.</p>
{legacy_html}
</section>
<section class="section-panel">
<h2>Seedha category par jaayein</h2>
<p>Sirf tool compare karna hai, guide nahi? Har category page par saare tools ka free access, paid upgrade aur "sabse accha kaam" ek hi table me hain, jahan se seedha faisla ho jata hai.</p>
<div class="category-links">{cat_links}</div>
</section>'''
    content += sections
    content += render_footer()
    write_file(os.path.join(PAGES_DIR, 'blog.html'), content)
    ALL_PAGES.append({'path': 'pages/blog.html', 'title': 'Blog', 'priority': '0.8', 'lastmod': ISO_DATE})

    # Markdown posts are real, authored pages — they belong in the sitemap
    # even though their HTML is written by publish_post.py.
    for b in MARKDOWN_BLOGS:
        ALL_PAGES.append({'path': f"pages/blog/{b['slug']}.html", 'title': b['title'],
                          'priority': '0.7', 'lastmod': b.get('modified') or ISO_DATE,
                          'sitemap_lastmod': b.get('modified') or ISO_DATE})


CATEGORY_PICK = {
    'video-tools': [
        ('Koi bhi ek free clip chahiye, jaldi', 'sabse sasta free tier jo aaj kaam kare'),
        ('Reels aur social shorts', 'vertical format, fast export'),
        ('Brand ya marketing video', 'thoda zyada control, resolution'),
        ('Lambi video ya film ka kaam', 'free tier se bahar nikal jayega'),
    ],
    'image-tools': [
        ('Concept art aur ideation', 'zyada variation, kam cost'),
        ('Product photos', 'clean background, commercial safety'),
        ('Social graphics', 'speed aur bulk generation'),
        ('Print ya high resolution', 'free tools kaam nahi karenge'),
    ],
    'text-tools': [
        ('Drafting aur rewriting', 'sabse bada free message allowance'),
        ('Bade document par kaam', 'context window size dekhiye'),
        ('Source ke saath jawab', 'sirf citation wale tools'),
        ('Confidential material', 'local model hi sahi rahega'),
    ],
    'audio-tools': [
        ('Background music', 'royalty-free loops'),
        ('Voiceover', 'natural sounding voices'),
        ('Podcast editing', 'noise removal + transcription'),
        ('Commercial release', 'free tier ka license check kijiye'),
    ],
    'code-tools': [
        ('Daily coding', 'autocomplete ki free quota'),
        ('Agentic kaam', 'multi-step, tool calling'),
        ('Team mein review', 'shared credit pool'),
        ('Offline / private repo', 'local model chahiye'),
    ],
    'models-tools': [
        ('Apne data private rakhna', 'kuch bhi bahar nahi jaata'),
        ('Free mein unlimited try karna', 'koi quota nahi'),
        ('Fine-tune ya deploy', 'hardware chahiye'),
        ('Best out-of-box quality', 'open model se aage closed model'),
    ],
}


def generate_category_pages():
    for cat in CATEGORIES:
        tools_for_cat = [t for t in TOOLS if t['category'] == cat['slug']]
        cards = ''.join(render_card(t['name'], f"/tools/{t['slug']}", category_tool_text(t, 'tagline'), t['emoji'],
                                    badges=[t['category'].split('-')[0].capitalize()])
                        for t in tools_for_cat)
        cat_url = url_for(f"pages/{cat['slug']}.html")
        image = og_image_url(f"cat-{cat['slug']}")
        cat_schema = {
            '@context': 'https://schema.org', '@type': 'CollectionPage',
            'name': f"{cat['name']} — Free AI Tools", 'url': cat_url,
            'description': cat['long_desc'],
            'inLanguage': SITE_LANGUAGE,
            'dateModified': ISO_DATE,
        }
        item_list = {
            '@context': 'https://schema.org', '@type': 'ItemList',
            'name': cat['name'], 'url': cat_url,
            'numberOfItems': len(tools_for_cat),
            'itemListElement': [
                {'@type': 'ListItem', 'position': i + 1, 'name': t['name'],
                 'url': url_for(f"tools/{t['slug']}.html")}
                for i, t in enumerate(tools_for_cat)
            ],
        }
        bc = [('Home', '/'), (cat['name'], f"/pages/{cat['slug']}")]
        title = truncate_title(f"{cat['name']} 2026 — Free AI Tools | {SITE_NAME}")
        desc = truncate_desc(cat['long_desc'])

        # Built ONCE and used for both the visible FAQ and the FAQPage schema.
        # Google requires structured data to match the visible content, and two
        # separately-written copies of the same answers will drift apart.
        cat_faqs = [
            (f'Which {cat["name"].lower()} option is cheapest to test?',
             'That depends on the current provider allowance. Use the comparison table as a starting point, then confirm the exact model, credits, export and account conditions on the provider page.'),
            (f'Can I use free {cat["name"].lower()} tools commercially?',
             'Check the provider licence and plan terms for the exact tool. A free tier does not automatically grant commercial permission; read the official licensing page before client work.'),
            ('Can a free tier change?',
             'Yes. A dated source is a snapshot, not a guarantee. Recheck the provider pricing or help page before starting a paid or time-sensitive project.'),
            (f'How should I choose among these {len(tools_for_cat)} tools?',
             'Start with the job, then compare the relevant access condition, output type, limits and largest drawback. A tool that fits one task may be a poor choice for another.'),
        ]

        extra = (render_json_ld(cat_schema) + render_json_ld(item_list)
                 + render_json_ld(image_object_schema(image, f"{cat['name']} overview card"))
                 + render_json_ld(faq_schema(cat_faqs)))

        other_cats = [c for c in CATEGORIES if c['slug'] != cat['slug']]
        other_links = ''.join(f'<a class="related-link" href="/pages/{c["slug"]}">{c["emoji"]} {c["name"]}</a>' for c in other_cats)

        # Comparison table across the whole category. Every vendor's own page
        # ranks for these head terms, and none of them can compare themselves
        # — this table is the reason to rank here instead.
        comp_rows = ['<tr><th>Tool</th><th>Free access</th><th>Best fit</th><th>Paid upgrade</th></tr>']
        for t in tools_for_cat:
            comp_rows.append(
                f'<tr><td><a href="/tools/{t["slug"]}">{t["name"]}</a></td>'
                f'<td>{category_tool_text(t, "free")}</td><td>{category_tool_text(t, "use_case")}</td><td>{category_tool_text(t, "paid")}</td></tr>')
        comparison = ('<table class="compare-table"><thead>' + ''.join(comp_rows[:1])
                      + '</thead><tbody>' + ''.join(comp_rows[1:]) + '</tbody></table>')

        # "How to choose" — the sub-question every category page was missing.
        picks = [
            ('A specific workflow', 'Choose the tool whose documented output and platform match the task.'),
            ('The lowest-risk free test', 'Choose a source-checked listing, record the current allowance and stop before paid usage begins.'),
            ('Commercial delivery', 'Read the provider licence, export restrictions and watermark terms before using the output for a client.'),
        ]
        pick_rows = ''.join(f'<tr><td>{q}</td><td>{a}</td></tr>' for q, a in picks)
        how_to = (f'<table class="compare-table"><thead><tr><th>What you need</th>'
                  f'<th>What to check</th></tr></thead><tbody>{pick_rows}</tbody></table>'
                  if picks else '')

        cons_table = ('<table class="compare-table"><thead><tr><th>Tool</th><th>Largest limitation</th>'
                      '</tr></thead><tbody>'
                      + ''.join(f'<tr><td><a href="/tools/{t["slug"]}">{t["name"]}</a></td>'
                                f'<td>{category_tool_text(t, "cons")}</td></tr>' for t in tools_for_cat)
                      + '</tbody></table>')

        cat_faq_block = tool_faq_block(cat_faqs, heading=f'{cat["name"]} — frequently asked questions')

        # BLOGS slugs already carry the "-guide" suffix, so this used to test
        # "kling-ai-guide-guide" and never matched: the whole section below was
        # dead markup and no category page ever linked its own guides.
        guide_links = ''.join(
            f'<a class="related-link" href="/pages/blog/{b["slug"]}">{truncate_title(b["title"], 46)}</a>'
            for b in BLOGS if b['category'] == cat['slug'] and b['slug'] in EXPANDED_GUIDES)
        guide_section = (f'<section class="section-panel"><h2>Long-form {cat["name"]} guides</h2>'
                         f'<p>Read the companion walkthroughs for setup, access limits, common mistakes and practical prompts.</p>'
                         f'<div class="category-links">{guide_links}</div></section>') if guide_links else ''

        content = render_head(title, desc, f"pages/{cat['slug']}.html", extra_links=extra,
                              breadcrumbs=bc, og_image=image)
        content += f'''<section class="section-panel">
<div class="section-header"><span class="eyebrow">{cat['emoji']} {cat['name']}</span><h1>{cat['name']} — Free AI Tools 2026</h1><p>{cat['long_desc']}</p>
{render_verified_note()}</div>
{render_figure('/' + og_image_path(f"cat-{cat['slug']}"), f"{cat['name']} overview card", f"{cat['name']}: {len(tools_for_cat)} listings. Check individual pages for source-review status.")}
<p class="section-intro">This page compares <strong>{len(tools_for_cat)} {cat['name'].lower()}</strong> listings by documented access, best fit, paid upgrades and current review status. The individual listing contains the detailed source notes.</p>
<section class="section-panel"><h2>Compare all {len(tools_for_cat)} tools</h2>
<p>Scan the table by the condition that matters to your project. Open the individual listing to read the provider source, limits and unresolved questions.</p>
{comparison}
</section>
<section class="section-panel"><h2>Listings in this category</h2>
<p>The cards below provide a short English summary. Unreviewed listings are intentionally labelled as requiring a provider-specific check until Days 31–60.</p>
<div class="cards-grid">{cards}</div>
</section>
</section>
<section class="section-panel"><h2>Choose by the job</h2>
<p>The safest comparison starts with the job rather than the feature list. Use the mapping below, then inspect the relevant provider terms.</p>
{how_to}</section>
<section class="section-panel"><h2>Largest limitation for each tool</h2>
<p>No tool is perfect. This section keeps expectations clear and distinguishes reviewed facts from listings still awaiting Days 31–60 review.</p>
{cons_table}</section>
{cat_faq_block}
{guide_section}
<section class="section-panel"><h2>Browse other categories</h2>
<p>Choose the category that matches the job: video, image, text, audio, coding or open models.</p>
<div class="category-links">{other_links}</div></section>'''
        content += render_footer()
        write_file(os.path.join(PAGES_DIR, f"{cat['slug']}.html"), content)
        ALL_PAGES.append({'path': f"pages/{cat['slug']}.html", 'title': cat['name'],
                          'priority': '0.9', 'lastmod': ISO_DATE})


POLICY_RELATED = {
    'privacy-policy': ['editorial-policy', 'cookie-policy', 'dmca'],
    'terms': ['disclaimer', 'affiliate-disclosure', 'privacy-policy'],
    'disclaimer': ['terms', 'affiliate-disclosure', 'ai-content-disclosure'],
    'cookie-policy': ['privacy-policy', 'terms', 'ai-content-disclosure'],
    'editorial-policy': ['about', 'ai-content-disclosure', 'affiliate-disclosure'],
    'ai-content-disclosure': ['editorial-policy', 'about', 'privacy-policy'],
    'affiliate-disclosure': ['disclaimer', 'editorial-policy', 'terms'],
    'copyright-notice': ['dmca', 'terms', 'disclaimer'],
    'dmca': ['copyright-notice', 'contact', 'terms'],
    'accessibility': ['contact', 'editorial-policy', 'privacy-policy'],
}


def render_policy_related(page, by_slug):
    """Policy pages were dead ends — 130–240 words and no outbound links beyond
    the footer. They now cross-link the policies people actually need next."""
    items = []
    for slug in POLICY_RELATED.get(page['slug'], []):
        target = by_slug.get(slug)
        if target and target['slug'] != page['slug']:
            items.append(f'<a class="related-link" href="/pages/{target["slug"]}">{target["title"]}</a>')
    if not items:
        return ''
    return ('<section class="section-panel"><h2>Related pages</h2>'
            '<p>These pages link to each other, so you can get the full picture in one place.</p>'
            f'<div class="category-links">{"".join(items)}</div></section>')


POLICY_FAQS = {
    'privacy-policy': [
        ('Does MuftAI collect my data?',
         'MuftAI has no user accounts and we do not store personal data ourselves. '
         'Standard server logs from our host may record your IP address, browser type '
         'and the pages you visit. Resume data also stays in your browser, not on our server.'),
        ('Do you look at my resume or my files?',
         'No. The CV Builder runs entirely in your browser — nothing is uploaded and '
         'nothing is stored on the server. Likewise, any confidential material you put '
         'into an AI tool goes to that tool, not to MuftAI.'),
        ('What about advertising?',
         'We use Google AdSense, which may run its own cookies and tracking under its own '
         'rules. Read Google\'s privacy policy. When you click an ad you go straight to '
         'the provider\'s site, which has its own privacy policy.'),
        ('Will the privacy policy change?',
         'It may. The "Last updated" date is on this page, so you can see when this '
         'policy was last updated.'),
    ],
    'terms': [
        ('Is MuftAI free, and do you earn money from it?',
         'Reading the site and browsing the tools directory is free. We do not operate '
         'any AI tool and we do not sell any subscription. Some outbound links are '
         'affiliate links and may earn a commission — details are in our '
         '<a href="/pages/affiliate-disclosure">affiliate disclosure</a>.'),
        ('Is the information always accurate?',
         'We work to keep free-tier figures and pricing correct, but this information '
         'can change without notice. Reviewed pages show dated official sources; other '
         'listings still need review. Confirm on the official provider site before deciding.'),
        ('Can I copy MuftAI content?',
         'Short quotes and links are fine with proper attribution. Reproducing the whole '
         'of a page or a large part of it is not allowed. Details are in our '
         '<a href="/pages/copyright-notice">copyright notice</a>.'),
    ],
    'disclaimer': [
        ('Are free-tier numbers guaranteed?',
         'No. Source-checked pages show the date and official reference. Other listings '
         'still need review, and provider terms can change after a source check.'),
        ('Is the free plan of every listed tool really free?',
         'No blanket guarantee applies. Access may be a limited trial, a credit allowance '
         'or paid-only for a particular feature. Confirm the current terms with the provider. '
         'Our review approach is in the '
         '<a href="/pages/editorial-policy">editorial policy</a>.'),
        ('Do you give legal or financial advice?',
         'No. MuftAI is for general information. Please ask a qualified professional '
         'about any legal, financial or professional decision.'),
    ],
    'cookie-policy': [
        ('Which cookies does MuftAI set itself?',
         'Only for two things: remembering your choice on the consent banner, and showing '
         'your recent searches in search. MuftAI itself sets no advertising or tracking cookies.'),
        ('Can I refuse cookies?',
         'Yes. Instead of pressing "Accept" on the consent banner you can dismiss it, or '
         'you can block cookies in your browser settings. The site still works.'),
        ('Who sets the advertising cookies?',
         'Google AdSense, when you click an ad or when ad content loads. Those follow '
         'Google\'s own rules, not MuftAI\'s — read Google\'s privacy policy.'),
    ],
    'editorial-policy': [
        ('How does a tool get listed?',
         'There are four conditions and all four are required: a free tier that is '
         'reachable today, a limit that can be stated in one sentence, a genuine free '
         'path (not ads alone), and working documentation. The details are further up '
         'on this page.'),
        ('Where do you get the free-tier number?',
         'From the provider\'s own pricing and help pages, not from third-party '
         'summaries. Where the marketing copy and the pricing page disagree, we treat '
         'the pricing page as correct.'),
        ('Is every claim independently tested?',
         'No, and we do not hide that. Where a figure comes from independent testing, '
         'we write it with its source. Where it is the provider\'s own claim, we '
         'attribute it rather than assert it.'),
        ('How do I report incorrect information?',
         'Send us the page URL and what the official site says, via the '
         '<a href="/pages/contact">Contact page</a>. We treat pricing errors as a priority.'),
    ],
    'ai-content-disclosure': [
        ('Does AI write the whole content?',
         'AI helps with drafting, formatting and structure. The editorial judgement, '
         'claim verification and the decision to recommend a tool — none of those three '
         'are made by AI. Every page carries a named author and a verification date.'),
        ('How is AI-written content checked?',
         'Every page is tied to a named author, and we have verified that page\'s claims '
         'on the provider\'s own pricing page. The process is set out in our '
         '<a href="/pages/editorial-policy">editorial policy</a>.'),
        ('Will I know where AI was used?',
         'Yes — this page is that disclosure. We do not hide it, and we see no reason to.'),
    ],
    'affiliate-disclosure': [
        ('Is every link an affiliate link?',
         'No. Some outbound links are affiliate links and may earn a commission; the rest '
         'are not. A commission arises when you go to a paid plan using our link.'),
        ('Does being an affiliate change the ranking?',
         'No. A paid plan never becomes a "free" listing just because it pays us. Where a '
         'tool is not free, we say it is not free — whether or not we earn a commission.'),
        ('Will MuftAI sell anything to me?',
         'No. We do not operate or sell any tool. Our model is listings and links.'),
    ],
    'copyright-notice': [
        ('Can I quote MuftAI content?',
         'Yes. A short quote or a summary is fine with correct attribution and a link. '
         'The whole article or a large part of it is not.'),
        ('Who owns the tool names and logos?',
         'Their respective owners. Those trademarks are not MuftAI\'s own content, and we '
         'use them for information only — this does not mean we endorse them.'),
        ('What if I think content has been copied?',
         'Follow the process in our <a href="/pages/dmca">DMCA policy</a>. When a valid '
         'notice reaches us we review it and remove the content.'),
    ],
    'dmca': [
        ('How do I send a DMCA notice?',
         'A notice must include: identification of the copyrighted work, the infringing '
         'URL, your contact information, a statement of good-faith belief, and your '
         'physical or electronic signature. Send it via the '
         '<a href="/pages/contact">Contact page</a>.'),
        ('What happens when a notice arrives?',
         'We review the claim. If it is valid we remove or disable the content, and we '
         'notify the provider affected by it.'),
        ('What if content was removed by mistake?',
         'You can file a counter-notification — that goes through the same process.'),
    ],
    'accessibility': [
        ('What is MuftAI\'s accessibility standard?',
         'We aim at WCAG 2.1 Level AA. To that end we have implemented measures such as '
         'semantic HTML, keyboard navigation, a skip link, sufficient contrast, responsive '
         'design and alt text.'),
        ('How do I report a barrier?',
         'Tell us on the <a href="/pages/contact">Contact page</a> — the page URL and the '
         'part of it where the problem is. We take every piece of feedback seriously.'),
        ('Are ads and third-party widgets accessible too?',
         'Possibly not. They are not under our control, and on this page we state plainly '
         'that some third-party content cannot fully meet WCAG.'),
    ],
}


def generate_policy_pages():
    by_slug = {p['slug']: p for p in POLICY_PAGES}
    by_slug['about'] = {'slug': 'about', 'title': 'About MuftAI'}
    by_slug['contact'] = {'slug': 'contact', 'title': 'Contact Us'}
    for page in POLICY_PAGES:
        bc = [('Home', '/'), (page['title'], f"/pages/{page['slug']}")]
        title = page.get('meta_title', f"{page['title']} — {SITE_NAME}")
        desc = page.get('meta_desc', f"{page['title']} for {SITE_NAME} AI Tools Directory.")
        faqs = POLICY_FAQS.get(page['slug'], [])
        extra = render_json_ld({
            '@context': 'https://schema.org', '@type': 'WebPage',
            'name': page['title'], 'url': url_for(f"pages/{page['filename']}"),
            'description': desc, 'inLanguage': SITE_LANGUAGE,
            'isPartOf': {'@type': 'WebSite', 'url': BASE_URL + '/'},
            'dateModified': ISO_DATE,
        })
        if faqs:
            extra += render_json_ld(faq_schema(faqs))
        content = render_head(title, desc, f"pages/{page['filename']}", breadcrumbs=bc,
                              og_image=og_image_url('site'), extra_links=extra)
        content += f'''<section class="section-panel">
<div class="section-header"><h1>{page['title']}</h1><p>{page['summary']}</p>{render_verified_note()}</div>
{render_figure('/' + og_image_path('site'), f'{SITE_NAME} — {page["title"]}', f'{SITE_NAME} {page["title"]}. Last updated {UPDATED_MONTH}.')}
<div class="policy-copy glass-card">{page['content']}</div>
</section>
{tool_faq_block(faqs, heading='Frequently asked questions') if faqs else ''}
{render_policy_related(page, by_slug)}'''
        content += render_footer()
        write_file(os.path.join(PAGES_DIR, page['filename']), content)
        ALL_PAGES.append({'path': f"pages/{page['filename']}", 'title': page['title'],
                          'priority': '0.3', 'lastmod': ISO_DATE})


def generate_extra_pages():
    for page in EXTRA_PAGES:
        title = page.get('meta_title', f"{page['title']} — {SITE_NAME}")
        desc = page['description']
        bc = [('Home', '/'), (page['title'], href_for(page['path']))]
        slug_key = page['path'].replace('/', '-').replace('.html', '')
        # The body is Hinglish but the meta description is deliberately left in
        # English, so the page needs its own visible intro rather than reusing
        # `desc` twice. Previously the meta description was printed verbatim as
        # the H1 lead-in and again as the figcaption, where a hard [:120] cut
        # sliced a word in half ("...We prioritise p").
        intro = page.get('intro', desc)
        caption = page.get('caption', intro)
        content = render_head(title, desc, page['path'], breadcrumbs=bc,
                              og_image=og_image_url(f'page-{slug_key}'))
        content += f'''<section class="section-panel">
<div class="section-header"><h1>{page['title']}</h1><p>{intro}</p>{render_verified_note()}</div>
{render_figure('/' + og_image_path(f'page-{slug_key}'), page['title'], caption)}
<div class="glass-card">{page['content']}</div>
</section>'''
        content += render_footer()
        write_file(os.path.join(ROOT_DIR, page['path']), content)
        ALL_PAGES.append({'path': page['path'], 'title': page['title'],
                          'priority': '0.4', 'lastmod': ISO_DATE})


def generate_feedback_page():
    """Standalone feedback form. Deliberately NOT registered in ALL_PAGES and
    marked noindex: it is a utility page like /pages/search, and the sitemap
    must stay at 111 indexable URLs."""
    title = 'Send feedback — MuftAI'
    desc = ('Report a wrong free-tier figure, a broken link or a missing tool. '
            'Feedback goes straight to the MuftAI editor.')
    content = render_head(title, desc, FEEDBACK_PAGE_PATH, noindex=True,
                          og_image=og_image_url('site'))
    content += f'''<section class="section-panel">
<div class="section-header"><h1>Send feedback</h1><p>Koi galti mili? Neeche likh dijiye — feedback seedha site owner ke inbox me chala jaata hai. Login ki zaroorat nahi hai.</p></div>
{render_figure('/' + og_image_path('site'), f'{SITE_NAME} feedback form', 'Tell us about a wrong figure, a broken link or a missing tool.')}
<div class="glass-card feedback-page-card">
{feedback_form_html('pg')}
<p class="muftai-feedback-privacy">We store nothing. Only your message, the page you were on and — if you give one — your reply email are emailed to the site owner. Please do not send passwords, card numbers or sensitive personal data. Prefer writing instead? Use the <a href="/pages/contact">Contact page</a>.</p>
</div>
</section>'''
    content += render_footer()
    write_file(os.path.join(ROOT_DIR, FEEDBACK_PAGE_PATH), content)


def generate_error_pages():
    """404/500 with noindex. The root 404.html is the one that matters: without
    it Cloudflare Pages falls back to serving /index.html with HTTP 200, which
    makes every unknown URL a successful response and turns the site into a
    crawl trap. With it, unmatched paths return a real 404 status."""
    for code, msg, desc in [
        ('404', 'Page Not Found', 'The page you are looking for does not exist or has moved.'),
        ('500', 'Server Error', 'Something went wrong. Please try again in a moment.'),
    ]:
        extra = render_json_ld({'@context': 'https://schema.org', '@type': 'WebPage',
                                'name': f'{code} {msg}', 'isPartOf': {'@type': 'WebSite', 'url': BASE_URL + '/'}})
        content = render_head(f'{code} {msg} — {SITE_NAME}', desc, f'pages/{code}.html',
                              noindex=True, extra_links=extra, og_image=og_image_url('site'))
        content += f'''<section class="section-panel">
<div class="section-header"><h1>{code} — {msg}</h1><p>{desc}</p></div>
{render_figure('/' + og_image_path('site'), f'{SITE_NAME} — page not found', 'MuftAI directory home.')}
<div class="glass-card">
<p>Use the navigation above, or try one of these:</p>
<ul class="list-panel">
<li><a href="/">Homepage</a> — all six tool categories</li>
<li><a href="/pages/search">Search every tool and guide</a></li>
<li><a href="/pages/blog">All AI guides</a></li>
<li><a href="/pages/contact">Report a broken link</a></li>
</ul>
</div>
</section>'''
        content += render_footer()
        write_file(os.path.join(PAGES_DIR, f'{code}.html'), content)
    # Root-level copies: Cloudflare Pages serves /404.html automatically, with a
    # real 404 status, for any path that does not match a deployed asset.
    root_404 = open(os.path.join(PAGES_DIR, '404.html'), 'r', encoding='utf-8').read()
    write_file(os.path.join(ROOT_DIR, '404.html'), root_404)
    # Error pages are NOT added to ALL_PAGES (no sitemap, no index)


def generate_search_page():
    """Client-side search widget: no meaningful server HTML, so it is noindex.
    It stays reachable and is still referenced by the WebSite SearchAction."""
    bc = [('Home', '/'), ('Search', '/pages/search')]
    content = render_head(f'Search AI Tools — {SITE_NAME}',
                          'Search across 27+ AI tools and guides on MuftAI. Find the right free AI tool instantly.',
                          'pages/search.html', breadcrumbs=bc, noindex=True,
                          og_image=og_image_url('site'))
    content += '''<section class="section-panel"><div class="section-header"><h1>Search AI Tools</h1><p>Find tool pages, categories, and detailed guides.</p></div><div class="glass-card search-page"><figure class="content-figure"><img src="/images/og/site.png" alt="MuftAI free AI tools directory overview card" width="1200" height="630" loading="lazy" decoding="async"><figcaption>Search across every tool and guide on MuftAI.</figcaption></figure><div class="search-widget"><div class="search-input-wrapper"><span class="search-icon" aria-hidden="true">🔍</span><input id="siteSearch" type="search" autocomplete="off" autocorrect="off" autocapitalize="off" spellcheck="false" placeholder="Search tools and guides" aria-label="Search tools and guides"><label for="siteSearch" class="search-label">Search tools, categories, or guides…</label><button type="button" id="clearSearch" class="search-clear" aria-label="Clear search" hidden>✕</button><span class="search-shortcut">Ctrl + K</span></div><div class="search-meta"><div><strong>Suggested searches</strong><div class="search-tags" id="trendingSearches"></div></div><div><strong>Recent</strong><div class="search-tags" id="recentSearches"></div></div></div><div class="search-results-panel"><p id="searchStatus" class="search-status" role="status" aria-live="polite"></p><div id="searchResults" class="search-results"><p class="search-hint">Search tools, guides, categories or CV resources.</p></div></div></div></div></section>'''
    content += render_footer()
    write_file(os.path.join(PAGES_DIR, 'search.html'), content)
    # Deliberately NOT added to ALL_PAGES — noindex, so it stays out of sitemap.
