# ─── About ───────────────────────────────────────────────────────────────────
def generate_about_page():
    """E-E-A-T anchor. Previously /pages/about returned a soft 404 and there was
    no page anywhere describing who publishes this directory or how claims are
    verified. It also gives Person/Organization schema a real target."""
    title = f'About {SITE_NAME} — How We Research Free AI Tools | {SITE_NAME}'
    desc = (f'{SITE_NAME} is an independent directory of free AI tools. Read who researches '
            f'each listing, how free-tier claims are verified, and how to report an error.')
    bc = [('Home', '/'), ('About', '/pages/about')]
    image = og_image_url('page-about')
    extra = (render_json_ld(ORG_SCHEMA) + render_json_ld(AUTHOR_SCHEMA)
             + render_json_ld({'@context': 'https://schema.org', '@type': 'AboutPage',
                               'name': f'About {SITE_NAME}', 'url': url_for('pages/about.html'),
                               'mainEntity': {'@id': f'{BASE_URL}/author/{AUTHOR_SLUG}'}})
             + render_json_ld(image_object_schema(image, 'About MuftAI')))
    body = f'''<section class="section-panel">
<div class="section-header"><h1>{SITE_NAME} ke baare me</h1><p>{SITE_NAME} free AI tools ki ek independent directory hai. Hum koi AI tool nahi bechte, aur listing ki jagah ke paise bhi nahi lete.
Har page par ek figure likha hota hai, aur uske saath us date bhi jab humne use check kiya tha.</p>
{render_verified_note()}</div>
{render_figure('/' + og_image_path('page-about'), f'{SITE_NAME} research desk aur editorial process', f"{SITE_NAME} kaise har AI tool listing chunta, verify karta aur date lagata hai. Aakhri update: {UPDATED_MONTH}.")}
<div class="glass-card policy-copy">
<h2>{SITE_NAME} karta kya hai</h2>
<p>{SITE_NAME} chhe categories me free AI tools track karta hai &mdash; video, image, text, audio, code aur open models &mdash; aur har ek ka ek factual page publish karta hai. Har page par ye saaf likha hota hai ki sach me kya free hai, kya nahi, aur information aakhri baar kab check ki gayi.</p>
<h2>Hum sirf free tools par kyun hain</h2>
<p>Zyadatar AI tool ka ek paid plan hota hai. Asli sawaal yeh nahi hai. Asli sawaal yeh hai ki aap <em>aaj, bina card ke</em> kya haasil kar sakte hain &mdash; aur seedha jawab har do-teen hafte me badal jaata hai.</p>
<p>Isliye hum bas yahi sawaal hal karne ki koshish karte hain. Agar kisi tool ka free tier aisa trial hai jisme card chahiye aur chhote print me auto-renewal chhupa hua hai, toh hum use page par "free" likh kar chhapte nahi, saaf-saaf likh dete hain.</p>
<h2>Tool list kaise hota hai</h2>
<p>Hum shuruwat provider ke apne documentation se karte hain, marketing claims se nahi. Tool ka free tier aisa hona chahiye jo reader aaj sach me use kar sake, aur uski limitation ek seedhi saaf sentence me bayan ho jaaye. Jiska free tier chalau hi na ho, use hum list nahi karte &mdash; kitna bada kyun na ho. Poori shartein <a href="/pages/editorial-policy">editorial policy</a> me hain.</p>
<h2>Free-tier claim verify kaise hota hai</h2>
<p>Har listing ke liye hum provider ke apne pricing aur help pages par uska current free allowance padhte hain, us figure ko likhte hain, aur us par date daalte hain.</p>
<p>Jahan koi number provider ke apne marketing se aata hai, aur humari independent testing se nahi, wahan hum use credit karke likhte hain, verified fact ki tarah pesh karte hue nahi. Aur jahan hum kuch confirm nahi kar paye, wahan page saaf-saaf yeh bol deta hai.</p>
<p>Is category me free tiers baar baar badalti hain. Date ke saath likha hua figure ek snapshot hai, guarantee nahi &mdash; us par bharosa karne se pehle official site par confirm kar lijiye.</p>
<h2>"Last verified" ka matlab</h2>
<p>Har listing par ek <strong>Last verified</strong> date hoti hai. Uska matlab yeh hai aur bahut seedha:</p>
<table class="compare-table">
<thead><tr><th>Date ka matlab kya hai</th><th>Date ka matlab yeh NAHI hai</th></tr></thead>
<tbody>
<tr><td>Humne us date par provider ki public information check ki thi</td>
    <td>Ki figure agle din bhi guaranteed rahegi</td></tr>
<tr><td>Figure provider ke apne pricing page se aaya hai</td>
    <td>Ki humne free tier ki khud testing ki hai</td></tr>
<tr><td>Marketing claims ko hum credit karke likhte hain, assert nahi karte</td>
    <td>Ki free allowance kabhi nahi badlegi</td></tr>
</tbody></table>
<h2>Editorial independence</h2>
<p>Ads aur affiliate rishte yeh nahi decide karte ki hum kya list karte hain ya kya natee jaan karte hain. Kuch outbound links se hume commission milta hai, aur hamari <a href="/pages/affiliate-disclosure">affiliate disclosure</a> poori detail me batata hai ki yeh kaise hota hai. Koi paid plan sirf isliye "free" listing nahi ban jaata kyunki woh hume paisa deta hai.</p>
<h2>Hum AI kaise use karte hain</h2>
<p>AI drafting, formatting aur structure me madad karta hai. Editorial faisla lena, claims verify karna, aur yeh decide karna ki kaunsa tool recommend karein &mdash; yeh teenon kaam AI nahi karta. Hamari <a href="/pages/ai-content-disclosure">AI content disclosure</a> me poora detail hai, hamari <a href="/pages/editorial-policy">editorial policy</a> me poora process, aur har page par ek naam diya hua author aur ek verification date.</p>
<h2>Corrections</h2>
<p>Koi listing galat ya purani ho gayi hai toh humein bataiye, hum theek kar denge. <a href="/pages/contact">Humein contact kijiye</a> aur page ka URL bhej dijiye, saath me yeh bhi ki official site par aapko kya dikha. Pricing ki galti ko hum priority dete hain, kyunki galat price ki wajah se reader ka asal paisa nuksaan hota hai.</p>
<h2>Related pages</h2>
<ul class="list-panel">
<li><a href="/author/{AUTHOR_SLUG}">Author profile</a> &mdash; content kaun likhta aur check karta hai</li>
<li><a href="/pages/editorial-policy">Editorial policy</a> &mdash; poora selection aur review process</li>
<li><a href="/pages/affiliate-disclosure">Affiliate disclosure</a> &mdash; commission kaise milta hai</li>
<li><a href="/pages/ai-content-disclosure">AI content disclosure</a> &mdash; AI kahan kahan kaam karta hai</li>
<li><a href="/pages/contact">Contact aur correction requests</a> &mdash; galti report karna</li>
</ul>
</div>
</section>'''
    content = render_head(title, desc, 'pages/about.html', extra_links=extra,
                          breadcrumbs=bc, og_image=image)
    content += body + render_footer()
    write_file(os.path.join(PAGES_DIR, 'about.html'), content)
    ALL_PAGES.append({'path': 'pages/about.html', 'title': 'About', 'priority': '0.5', 'lastmod': ISO_DATE})


# ─── Author profile ──────────────────────────────────────────────────────────
def generate_author_page():
    """Person schema needs a real page behind it. This is the page the
    Organization 'author' field in every article points to."""
    title = f'{AUTHOR_NAME} — {AUTHOR_JOB_TITLE} | {SITE_NAME}'
    desc = (f'{AUTHOR_NAME} is the {SITE_NAME} research desk: {AUTHOR_JOB_TITLE[0].lower()}'
            f'{AUTHOR_JOB_TITLE[1:]}, verifying free-tier limits and pricing for every AI tool listed.')
    bc = [('Home', '/'), (AUTHOR_NAME, f'/author/{AUTHOR_SLUG}')]
    image = og_image_url(f'author-{AUTHOR_SLUG}')
    extra = (render_json_ld(AUTHOR_SCHEMA)
             + render_json_ld({'@context': 'https://schema.org', '@type': 'ProfilePage',
                               'mainEntity': {'@id': f'{BASE_URL}/author/{AUTHOR_SLUG}'}})
             + render_json_ld(image_object_schema(image, AUTHOR_NAME)))
    sameas_html = ''
    if AUTHOR_SAMEAS:
        links = ' · '.join(f'<a href="{u}" rel="me noopener" target="_blank">{u}</a>'
                           for u in AUTHOR_SAMEAS)
        sameas_html = f'<p><strong>Elsewhere:</strong> {links}</p>'
    recent = ''.join(
        f'<li><a href="/pages/blog/{b["slug"]}">{truncate_title(b["title"], 58)}</a></li>'
        for b in (BLOGS + CUSTOM_BLOGS)[:8])
    body = f'''<section class="section-panel">
<div class="section-header"><h1>{AUTHOR_NAME}</h1><p>{AUTHOR_JOB_TITLE} — yahi {SITE_NAME} ki research desk hai. Har tool ki free-tier limit, pricing aur access rules check karna, aur har claim ke saath uski date daalna, hamara kaam hai.</p>
{render_verified_note()}</div>
{render_author_box()}
<div class="glass-card policy-copy">
<h2>Kaam kya hai</h2>
<p>Hum AI tools ki <em>free</em> limits par khaas dhyaan dete hain. Kyunki ek tool ki asli value uske
free tier mein hai — paid features toh har kisi ke paas hain. Isi liye har listing par hum ye
batate hain:</p>
<ul class="list-panel">
<li>Free allowance abhi kitni hai, provider ke apne pricing page se</li>
<li>Kya pehli free output se pehle credit ya signup lagta hai</li>
<li>Free tier par commercial use ki ijazat hai ya nahi, aur kis shart ke saath</li>
<li>Speed aur quality ka claim provider ka apna hai ya independent testing ka</li>
</ul>
<h2>Kaise check karte hain</h2>
<p>Process boring hai, aur boring hi reliable hota hai. Hum provider ke apne pricing aur help
pages padhte hain, third-party summaries nahi. Jahan marketing copy aur pricing page alag hote
hain, hum pricing page maante hain. Jo figure milta hai, wo likhte hain aur uski date daalte hain.</p>
<p>Jahan figure provider ke marketing se aaya hai, wo humne attribute karke likha hai — assert
nahi kiya. Jahan verify nahi kar paye, wo page saaf-saaf bol deta hai, chupchaap drop nahi kiya.</p>
<h2>"Last verified" ka matlab</h2>
<p>Har page par <strong>Last verified</strong> date hai. Iska matlab hai ki humne us date par
provider ki public information check ki thi. Iska ye matlab <em>nahi</em> hai ki figure agle din
bhi wahi rahega, ya ki allowance waisa hi rahega.</p>
<p>Is category mein free tiers baar baar badalti hain, kabhi chupchaap bhi. Har figure ko
snapshot samjhiye, aur paisa lagane se pehle official site par zaroor confirm kijiye.</p>
<h2>Hum kya nahi karte</h2>
<ul class="list-panel">
<li>Hum wo tool nahi list karte jiska free tier sirf ek expiring trial ho</li>
<li>Hum wo nahi list karte jahan free output ke liye card zaroori ho aur ye baat provider ke apne page par saaf na ho</li>
<li>Hum koi aisa claim nahi likhte jiska official source na mil sake — chhoti directory lambi hone se behtar hai</li>
</ul>
<p>Aap yeh poora standard <a href="/pages/editorial-policy">editorial policy</a> me bhi padh sakte hain.</p>
{sameas_html}
<h2>Haal me ki gayi activity</h2>
<ul class="list-panel">{recent}</ul>
<h2>Correction ya sawal</h2>
<p>Koi galti mili to <a href="/pages/contact">bataiye</a> — page URL aur official site par jo dikha
wo saath me bhej dijiye. Pricing ki galti ko hum priority dete hain, kyunki galat price se reader
ka asal paisa nuksaan hota hai. Detail <a href="/pages/editorial-policy">editorial policy</a> me hai.</p>
</div>
</section>'''
    content = render_head(title, desc, f'author/{AUTHOR_SLUG}.html', extra_links=extra,
                          breadcrumbs=bc, og_image=image)
    content += body + render_footer()
    write_file(os.path.join(ROOT_DIR, 'author', f'{AUTHOR_SLUG}.html'), content)
    ALL_PAGES.append({'path': f'author/{AUTHOR_SLUG}.html', 'title': AUTHOR_NAME,
                      'priority': '0.5', 'lastmod': ISO_DATE})


# ─── Index (Homepage) ────────────────────────────────────────────────────────
def generate_index():
    category_cards = ''.join(f'<a class="category-card glass-card" href="/pages/{c["slug"]}"><span>{c["emoji"]}</span><h3>{c["name"]}</h3><p>{c["long_desc"]}</p></a>' for c in CATEGORIES)
    cv_card = render_card('Free CV Builder', '/cv-builder/', 'Create a clean resume with Hindi support, live preview and browser-based PDF export.', '📄', badges=['Free tool', 'Hindi + English'])
    featured = cv_card + ''.join(render_card(t['name'], f"/tools/{t['slug']}", category_tool_text(t, 'tagline'), t['emoji'], badges=[t['category'].split('-')[0].capitalize()]) for t in TOOLS[:5])
    blog_cards = ''.join(f'<article class="blog-card glass-card"><a href="/pages/blog/{b["slug"]}"><h3>{b["title"]}</h3><p>{b["description"]}</p><span>{b["reading_time"]}</span></a></article>' for b in BLOGS[:4])
    faq_items = [
        ('Are these tools really free?',
         'Each listing separates provider-documented access from paid upgrades and account-specific limits. Confirm current terms before relying on a free allowance.'),
        ('Can I use these tools commercially?',
         'Check the provider licence and commercial-use terms for the exact tool and plan. A free tier does not automatically grant commercial permission.'),
        ('What does MuftAI provide?',
         'MuftAI brings together tool listings, dated provider references, comparisons and practical guides so you can check access before starting a project.'),
        ('How do you decide what is free?',
         'Reviewed pages link to dated provider sources. Older listings remain under review; a publication date is not proof of a hands-on test.'),
        ('Who publishes these guides?',
         f'{AUTHOR_NAME} is the provisional publishing identity. No individual qualifications or unperformed tests are claimed.'),
    ]
    faq_html = '<div class="faq-grid">' + ''.join(f'<div class="faq-item"><h3>{q}</h3><p>{a}</p></div>' for q, a in faq_items) + '</div>'
    home_schema = [
        {'@context': 'https://schema.org', '@type': 'WebSite', 'name': SITE_NAME, 'url': BASE_URL + '/',
         'description': 'Discover the best free AI tools for video, image, text, audio, code, and open models in 2026.',
         'inLanguage': SITE_LANGUAGE,
         'potentialAction': {'@type': 'SearchAction', 'target': {'@type': 'EntryPoint', 'urlTemplate': BASE_URL + '/pages/search?q={search_term_string}'}, 'query-input': 'required name=search_term_string'}},
        ORG_SCHEMA,
        AUTHOR_SCHEMA,
        {'@context': 'https://schema.org', '@type': 'WebPage', 'name': f'{SITE_NAME} — Free AI Tools Directory',
         'url': BASE_URL + '/', 'isPartOf': {'@id': BASE_URL + '/'},
         'about': {'@id': BASE_URL + '/'}, 'inLanguage': SITE_LANGUAGE,
         'dateModified': ISO_DATE},
        faq_schema(faq_items),
    ]
    extra = ''.join(render_json_ld(s) for s in home_schema)
    title = f'{SITE_NAME} — Free AI Tools Directory 2026'
    desc = 'Discover 27+ best free AI tools for video, image, text, audio, code, and open models. Curated guides, comparisons, and reviews for 2026.'
    site_image = og_image_url('site')
    extra += render_json_ld(image_object_schema(site_image, f'{SITE_NAME} free AI tools directory'))

    # Category snapshot table. The homepage was six card links with no data at
    # all — a reader could not tell what was actually inside each category.
    cat_rows = ['<tr><th>Category</th><th>Tools</th><th>What you can compare</th></tr>']
    for c in CATEGORIES:
        n = len([t for t in TOOLS if t['category'] == c['slug']])
        cat_rows.append(f'<tr><td><a href="/pages/{c["slug"]}">{c["emoji"]} {c["name"]}</a></td>'
                        f'<td>{n}</td><td>{c["long_desc"]}</td></tr>')
    cat_table = ('<table class="compare-table"><thead>' + ''.join(cat_rows[:1])
                 + '</thead><tbody>' + ''.join(cat_rows[1:]) + '</tbody></table>')

    content = render_head(title, desc, '', extra_links=extra, og_image=site_image)
    content += f'''<section class="hero-panel"><div class="hero-copy"><span class="eyebrow">AI Tools Directory</span><h1>Free AI tools for creators, developers and teams.</h1><p>{SITE_NAME} covers {len(TOOLS)} AI tool listings with access limits across video, image, text, audio, code and open models.</p>{render_verified_note()}<div class="hero-actions">{render_button('Search tools', href='/pages/search', button_type='primary')} {render_button('Browse guides', href='/pages/blog', button_type='secondary')}</div></div><div class="hero-visual"><div class="hero-card"><h2>Choose a category</h2><p>Start with the type of work you need to do, then compare the relevant tools.</p></div></div></section>
<section class="section-panel"><div class="section-header"><h2>Browse categories</h2><p>Compare each category by tool count, access conditions and best-fit use cases.</p></div>{cat_table}<div class="category-grid">{category_cards}</div></section>
<section class="section-panel"><div class="section-header"><h2>Featured tools</h2><p>Selected tools for current creative, development and research workflows.</p></div><div class="cards-grid">{featured}</div></section>
<section class="section-panel"><div class="section-header"><h2>Latest guides</h2><p>Practical walkthroughs for choosing and checking AI tools.</p></div><div class="blog-grid">{blog_cards}</div></section>
<section class="section-panel"><div class="section-header"><h2>Hindi and Hinglish guides</h2><p>{SITE_NAME} also publishes {len(MARKDOWN_BLOGS)} Roman-script Hindi guides covering pricing, free limits and India-specific questions.</p></div>
{render_figure('/' + og_image_path('site'), f'{SITE_NAME} Hindi guides', f"{len(MARKDOWN_BLOGS)} guides about free AI tools, pricing and access in India.")}
<div class="category-links">{''.join(f'<a class="related-link" lang="hi-Latn" href="/pages/blog/{b["slug"]}">{truncate_title(b["title"], 58)}</a>' for b in MARKDOWN_BLOGS[:8])}</div>
<p class="section-intro">Find all {len(MARKDOWN_BLOGS)} guides in the <a href="/pages/blog">blog index</a>.</p></section>
<section class="section-panel"><div class="section-header"><h2>How we research</h2><p>{SITE_NAME} is an independent directory. We separate provider documentation from hands-on testing and show the review date where available.</p></div>{render_figure('/' + og_image_path('site'), f'{SITE_NAME} free AI tools directory, updated {UPDATED_MONTH}', f"Six categories and {len(TOOLS)} tool listings with source coverage under active review.")}<div class="glass-card policy-copy"><p>Reviewed listings include dated provider sources. Other content remains under review. Suggested prompts are not test results, and generated overview images are not evidence of product use. <a href="/pages/about">About the directory</a> &middot; <a href="/author/{AUTHOR_SLUG}">Author profile</a> &middot; <a href="/pages/editorial-policy">Editorial policy</a> &middot; <a href="/pages/contact">Report an error</a></p></div></section>
<section class="section-panel"><div class="section-header"><h2>Quick answers</h2><p>Common questions about free access, sources and commercial use.</p></div>{faq_html}</section>'''
    content += render_footer()
    write_file(os.path.join(ROOT_DIR, 'index.html'), content)
    ALL_PAGES.append({'path': '', 'title': 'Home', 'priority': '1.0', 'lastmod': ISO_DATE})


# ─── Sitemap ─────────────────────────────────────────────────────────────────
def generate_sitemap():
    """Includes xhtml:link hreflang alternates for the bilingual content."""
    entries = []
    for page in ALL_PAGES:
        loc = url_for(page['path'])
        priority = page.get('priority', '0.5')
        key = page['path'].split('/')[-1].replace('.html', '').removesuffix('-guide')
        checked = (SITEMAP_LASTMOD.get(page['path']) or
                   page.get('sitemap_lastmod') or
                   TOOL_EVIDENCE.get(key, {}).get('checked'))
        lastmod_xml = f'<lastmod>{checked}</lastmod>' if checked else ''
        alts = page.get('alternates')
        alt_html = ''
        if alts:
            links = '\n'.join(
                f'    <xhtml:link rel="alternate" hreflang="{lang}" href="{url_for(p)}"/>'
                for lang, p in alts)
            alt_html = '\n' + links
        entries.append(f'  <url>\n    <loc>{loc}</loc>\n    {lastmod_xml}{alt_html}\n    <changefreq>weekly</changefreq>\n    <priority>{priority}</priority>\n  </url>')
    content = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
               'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
               + '\n'.join(entries) + '\n</urlset>')
    write_file(os.path.join(ROOT_DIR, 'sitemap.xml'), content)


# ─── Robots.txt ──────────────────────────────────────────────────────────────
def generate_robots():
    """The deployed robots.txt was placeholder joke text with no User-agent,
    no Disallow and no Sitemap directive, which told crawlers nothing and hid
    the sitemap. Real directives, including the noindex search page."""
    content = f'''# {SITE_NAME} — https://{BASE_URL.split('//')[-1]}
# All content is public. Only the client-side search page and the error pages
# are excluded, so crawl budget stays on real pages.
# Note: /images/ is deliberately NOT disallowed — the PNG cards there are the
# og:image and in-content images, and a crawler must be able to fetch them.

User-agent: *
Allow: /
# Internal search exposes noindex in its HTML; allow crawling to read it.
Disallow: /pages/404
Disallow: /pages/500
# The feedback endpoint accepts POSTs only; nothing here is a document.
Disallow: /api/

# AI / answer-engine crawlers are welcome. {SITE_NAME} publishes an AI content
# disclosure and an editorial policy, and its content is licensed for citation
# with attribution.
User-agent: GPTBot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Google-Extended
Allow: /

Sitemap: {BASE_URL}/sitemap.xml
'''
    write_file(os.path.join(ROOT_DIR, 'robots.txt'), content)


# ─── llms.txt ────────────────────────────────────────────────────────────────
def generate_llms_txt():
    """Machine-readable summary for LLM crawlers. Ad complements llms.txt and
    the AI content disclosure; it does not replace either."""
    lines = [
        f'# {SITE_NAME}',
        '',
        f'> {SITE_NAME} is an independent directory of free AI tools across video, image,',
        f'> text, audio, code and open models. Every listing states what is free, what is',
        f'> not, and when the information was last verified against the provider own',
        f'> pricing page. Last verified: {LAST_VERIFIED}.',
        '',
        'Content is original and may be cited with attribution and a link back.',
        'Pricing and free-tier figures are snapshots and change frequently — always',
        'confirm on the official provider site before relying on them.',
        '',
        '## Categories',
        '',
    ]
    for c in CATEGORIES:
        lines.append(f'- [{c["name"]}]({BASE_URL}/pages/{c["slug"]}): {c["long_desc"]}')
    lines += [
        '',
        '## Selected tools',
        '',
    ]
    for t in TOOLS[:10]:
        lines.append(f'- [{t["name"]}]({BASE_URL}/tools/{t["slug"]}): {t["description"]}')
    lines += [
        '',
        '## Guides',
        '',
    ]
    for b in (BLOGS + CUSTOM_BLOGS)[:15]:
        lines.append(f'- [{b["title"]}]({BASE_URL}/pages/blog/{b["slug"]}): {b["description"]}')
    lines += [
        '',
        '## Policies',
        '',
        f'- [About]({BASE_URL}/pages/about): who we are and how we verify',
        f'- [Editorial policy]({BASE_URL}/pages/editorial-policy): how tools are selected and reviewed',
        f'- [AI content disclosure]({BASE_URL}/pages/ai-content-disclosure): how AI is used in our content',
        f'- [Affiliate disclosure]({BASE_URL}/pages/affiliate-disclosure): how affiliate links work',
        f'- [Corrections / contact]({BASE_URL}/pages/contact): how to report an error',
        '',
    ]
    write_file(os.path.join(ROOT_DIR, 'llms.txt'), '\n'.join(lines))


# ─── _headers (Cloudflare Pages) ─────────────────────────────────────────────
def generate_headers_file():
    content = '''/*
  X-Content-Type-Options: nosniff
  X-Frame-Options: DENY
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=(), interest-cohort=()
  Strict-Transport-Security: max-age=31536000; includeSubDomains; preload

/assets/:file
  Cache-Control: public, max-age=0, must-revalidate

/assets/build/*
  Cache-Control: public, max-age=31536000, immutable

/cv-builder/assets/*
  Cache-Control: public, max-age=0, must-revalidate

https://:version.muftai.pages.dev/*
  X-Robots-Tag: noindex, nofollow

/images/*
  Cache-Control: public, max-age=86400, must-revalidate

/favicon.svg
  Cache-Control: public, max-age=604800

/manifest.webmanifest
  Cache-Control: public, max-age=604800
  Content-Type: application/manifest+json

/llms.txt
  Cache-Control: public, max-age=3600
  Content-Type: text/plain; charset=utf-8

# Pages Functions (chat and feedback) set their own headers too. Nothing under
# /api/ may ever be cached, redirected or indexed.
/api/*
  Cache-Control: no-store, no-cache, must-revalidate, private
  X-Robots-Tag: noindex, nofollow
'''
    write_file(os.path.join(ROOT_DIR, '_headers'), content)


# ─── _redirects (Cloudflare Pages) ───────────────────────────────────────────
def generate_redirects_file():
    """Redirect .html URLs to clean URLs to prevent duplicates."""
    lines = []
    # Redirect any .html access to the clean URL
    lines.append('/index.html / 301')
    lines.append('/pages/blog.html /pages/blog 301')
    lines.append('/pages/search.html /pages/search 301')
    for cat in CATEGORIES:
        lines.append(f'/pages/{cat["slug"]}.html /pages/{cat["slug"]} 301')
    for tool in TOOLS:
        lines.append(f'/tools/{tool["slug"]}.html /tools/{tool["slug"]} 301')
    for blog in BLOGS:
        lines.append(f'/pages/blog/{blog["slug"]}.html /pages/blog/{blog["slug"]} 301')
    for blog in CUSTOM_BLOGS:
        lines.append(f'/pages/blog/{blog["slug"]}.html /pages/blog/{blog["slug"]} 301')
    for blog in MARKDOWN_BLOGS:
        lines.append(f'/pages/blog/{blog["slug"]}.html /pages/blog/{blog["slug"]} 301')
    for page in POLICY_PAGES:
        lines.append(f'/pages/{page["filename"]} /pages/{page["slug"]} 301')
    for page in EXTRA_PAGES:
        slug = page['path'].replace('.html', '')
        lines.append(f'/{page["path"]} /{slug} 301')
    lines.append(f'/author/{AUTHOR_SLUG}.html /author/{AUTHOR_SLUG} 301')
    lines.append('/pages/about.html /pages/about 301')
    lines.append('/pages/feedback.html /pages/feedback 301')
    lines.append('/404.html /  302')
    content = '\n'.join(lines) + '\n'
    write_file(os.path.join(ROOT_DIR, '_redirects'), content)


# ─── Manifest ────────────────────────────────────────────────────────────────
def generate_manifest():
    manifest = {
        'name': f'{SITE_NAME} AI Tools Hub',
        'short_name': SITE_NAME,
        'start_url': '/',
        'display': 'standalone',
        'background_color': '#070e28',
        'theme_color': THEME_COLOR,
        'description': 'A curated directory of free AI tools with guides and reviews.',
        'icons': [
            {'src': '/favicon.svg', 'sizes': 'any', 'type': 'image/svg+xml', 'purpose': 'any maskable'},
            {'src': '/images/og/site.png', 'sizes': '1200x630', 'type': 'image/png', 'purpose': 'any'},
        ]
    }
    write_file(os.path.join(ROOT_DIR, 'manifest.webmanifest'), json.dumps(manifest, indent=2))


# ─── ads.txt ─────────────────────────────────────────────────────────────────
def generate_ads_txt():
    write_file(os.path.join(ROOT_DIR, 'ads.txt'), 'google.com, pub-1294547754833643, DIRECT, f08c47fec0942fa0\n')


# ─── Chat function ───────────────────────────────────────────────────────────
def generate_chat_function():
    """functions/api/chat.js is a hand-maintained source file and must NOT be
    rewritten by the generator.

    It used to be emitted from here as a string literal, which meant every
    `python scripts/build_site.py` silently restored the old broken handler --
    the one that called gemini-2.5-flash and answered "AI service busy hai" for
    every upstream error. Edits to the Function were undone by the next build,
    which is why the defect survived months of deployments.

    The other Functions (_middleware.js, api/feedback.js) are hand-written too,
    so chat.js now follows the same rule: the generator only checks that it is
    present and fails the build if someone deletes it.
    """
    path = os.path.join(ROOT_DIR, 'functions', 'api', 'chat.js')
    if not os.path.isfile(path):
        raise FileNotFoundError(
            'functions/api/chat.js is missing. The Pages Function is a hand-'
            'maintained source file and is never regenerated by the build.')
    with open(path, 'r', encoding='utf-8') as f:
        source = f.read()
    if 'export async function onRequestPost' not in source:
        raise ValueError('functions/api/chat.js does not export onRequestPost.')


# ─── Schema JSON ─────────────────────────────────────────────────────────────
def generate_schema_json():
    payload = {
        '@context': 'https://schema.org', '@type': 'WebSite',
        'name': f'{SITE_NAME} AI Tools Hub', 'url': BASE_URL + '/',
        'description': 'A curated directory of free AI tools with guides, policies, and search-ready navigation.',
        'inLanguage': SITE_LANGUAGE,
        'potentialAction': {'@type': 'SearchAction', 'target': {'@type': 'EntryPoint', 'urlTemplate': f'{BASE_URL}/pages/search?q={{search_term_string}}'}, 'query-input': 'required name=search_term_string'},
    }
    write_file(os.path.join(ASSETS_DIR, 'schema.json'), json.dumps(payload, indent=2))


# ─── Favicon-embedded SVG fallback (PNGs are generated by 01b_images.py) ──────
def generate_og_image():
    svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630"><defs><linearGradient id="g" x1="0" x2="1" y1="0" y2="1"><stop offset="0%" stop-color="#3730a3"/><stop offset="100%" stop-color="#0f172a"/></linearGradient></defs><rect width="1200" height="630" fill="url(#g)"/><text x="50" y="220" font-family="Inter,system-ui,sans-serif" font-size="72" fill="#fff">MuftAI — Free AI Tools</text><text x="50" y="320" font-family="Inter,system-ui,sans-serif" font-size="38" fill="#c7d2fe">27+ tools · Guides · Search-ready AI directory</text></svg>'''
    write_file(os.path.join(ASSETS_DIR, 'og-image.svg'), svg)

