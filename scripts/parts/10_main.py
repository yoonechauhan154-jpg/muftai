
# ─── Main ────────────────────────────────────────────────────────────────────
def main():
    print(f'MuftAI Site Generator v2.0')
    print(f'Root: {ROOT_DIR}')
    print(f'Canonical base: {BASE_URL}')
    ALL_PAGES.clear()

    # Social cards first, so every page has a real PNG to reference.
    n_images = generate_sitewide_og_images()
    print(f'  ✓ {n_images} PNG social cards (images/og/)')
    for line in font_report():
        print(f'  · card font {line}')

    # Generate all pages
    generate_tool_pages()
    print(f'  ✓ {len(TOOLS)} tool pages')

    generate_blog_pages()
    indexed = len([b for b in BLOGS if b['slug'] not in NOINDEX_GUIDES])
    print(f'  ✓ {len(BLOGS)} guide pages ({indexed} indexed, {len(BLOGS) - indexed} noindex pending rewrite)')

    generate_custom_blog_pages()
    print(f'  ✓ {len(CUSTOM_BLOGS)} custom blog pages')

    generate_category_pages()
    print(f'  ✓ {len(CATEGORIES)} category pages')

    generate_policy_pages()
    print(f'  ✓ {len(POLICY_PAGES)} policy pages')

    generate_extra_pages()
    print(f'  ✓ {len(EXTRA_PAGES)} extra pages')

    generate_cv_guide_pages()
    print(f'  ✓ {len(CV_GUIDE_PAGES)} CV builder guides (OG tags, schema, cluster links)')

    if patch_cv_builder_index():
        print(f'  ✓ CV builder app page — SVG og:image replaced with PNG')
    else:
        print(f'  · CV builder app page already up to date')

    generate_about_page()
    print(f'  ✓ About page')

    generate_author_page()
    print(f'  ✓ Author profile (/{AUTHOR_SLUG})')

    generate_blog_index()
    print(f'  ✓ Blog index')

    generate_search_page()
    print(f'  ✓ Search page (noindex)')

    generate_feedback_page()
    print(f'  ✓ Feedback page (noindex, out of sitemap)')

    generate_error_pages()
    print(f'  ✓ Error pages — root 404.html for real 404 status')

    register_custom_app_pages()
    print(f'  ✓ {len(CUSTOM_APP_PAGES)} custom app pages registered')

    generate_index()
    print(f'  ✓ Homepage')

    # Infrastructure
    generate_sitemap()
    print(f'  ✓ sitemap.xml ({len(ALL_PAGES)} URLs)')

    generate_robots()
    print(f'  ✓ robots.txt')

    generate_llms_txt()
    print(f'  ✓ llms.txt')

    generate_headers_file()
    print(f'  ✓ _headers')

    generate_redirects_file()
    print(f'  ✓ _redirects')

    generate_manifest()
    print(f'  ✓ manifest.webmanifest')

    generate_ads_txt()
    print(f'  ✓ ads.txt')

    generate_chat_function()
    print(f'  ✓ functions/api/chat.js (hand-maintained, checked not regenerated)')

    generate_schema_json()
    print(f'  ✓ assets/schema.json')

    generate_og_image()
    print(f'  ✓ assets/og-image.svg (vector fallback)')

    print(f'\n✅ Done! {len(ALL_PAGES)} indexable pages generated.')
    validate()


def validate():
    """Post-generation checks for the defects this build set out to fix."""
    issues = []
    seen_urls = set()
    for page in ALL_PAGES:
        u = url_for(page['path'])
        if u in seen_urls:
            issues.append(f'  DUPLICATE URL: {u}')
        seen_urls.add(u)

    root = ROOT_DIR

    # 1. Root 404.html must exist, or Cloudflare serves index.html with HTTP 200
    if not os.path.exists(os.path.join(root, '404.html')):
        issues.append('  MISSING root 404.html — unknown URLs will soft-404 as 200 OK')
    else:
        with open(os.path.join(root, '404.html'), 'r', encoding='utf-8') as f:
            if 'noindex' not in f.read():
                issues.append('  root 404.html is indexable — it must be noindex, follow')

    # 2. robots.txt must have User-agent and a Sitemap directive
    rp = os.path.join(root, 'robots.txt')
    if not os.path.exists(rp):
        issues.append('  MISSING robots.txt')
    else:
        with open(rp, 'r', encoding='utf-8') as f:
            rb = f.read()
        for needle in ('User-agent:', 'Sitemap:', 'Disallow:'):
            if needle not in rb:
                issues.append(f'  robots.txt missing "{needle}"')

    # 3. Sitemap must not contain noindex or error URLs
    sm_path = os.path.join(root, 'sitemap.xml')
    if not os.path.exists(sm_path):
        issues.append('  MISSING: sitemap.xml')
    else:
        with open(sm_path, 'r', encoding='utf-8') as f:
            sm = f.read()
        for bad in ('/pages/404', '/pages/500', '/pages/search'):
            if bad in sm:
                issues.append(f'  NOINDEX URL IN SITEMAP: {bad}')

    # 4. No SVG og:image anywhere (does not render on social platforms)
    svg_og = []
    for dirpath, _dirs, files in os.walk(root):
        if any(seg in dirpath for seg in ('.wrangler', 'scripts', 'assets')):
            continue
        for fn in files:
            if not fn.endswith('.html'):
                continue
            fp = os.path.join(dirpath, fn)
            try:
                with open(fp, 'r', encoding='utf-8') as f:
                    head = f.read(6000)
            except OSError:
                continue
            if 'og:image' in head and '.svg' in head.split('og:image')[1][:200]:
                svg_og.append(os.path.relpath(fp, root))
    if svg_og:
        issues.append(f'  SVG og:image still used in {len(svg_og)} page(s): {svg_og[:3]}')

    # 5. No visible TODO placeholder text left in content
    todo = []
    for dirpath, _dirs, files in os.walk(os.path.join(root, 'pages')):
        for fn in files:
            if not fn.endswith('.html'):
                continue
            fp = os.path.join(dirpath, fn)
            try:
                with open(fp, 'r', encoding='utf-8') as f:
                    if 'TODO internal link' in f.read():
                        todo.append(os.path.relpath(fp, root))
            except OSError:
                continue
    if todo:
        issues.append(f'  visible "TODO internal link" text in {len(todo)} page(s): {todo[:3]}')

    # 6. SoftwareApplication applicationCategory must be a real enum value
    bad_cat = []
    for fn in os.listdir(os.path.join(root, 'tools')):
        if not fn.endswith('.html'):
            continue
        with open(os.path.join(root, 'tools', fn), 'r', encoding='utf-8') as f:
            if '"applicationCategory": "AI Tool"' in f.read():
                bad_cat.append(fn)
    if bad_cat:
        issues.append(f'  invalid applicationCategory in {len(bad_cat)} tool page(s)')

    # 7. Every page should carry at least one <img> (image-search eligibility)
    no_img = []
    for dirpath, dirnames, files in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in ('.wrangler', 'scripts', 'assets', 'images')]
        for fn in files:
            # google*.html is the AdSense site-verification stub, not content
            if not fn.endswith('.html') or fn.startswith('google'):
                continue
            fp = os.path.join(dirpath, fn)
            try:
                with open(fp, 'r', encoding='utf-8') as f:
                    if '<img' not in f.read():
                        no_img.append(os.path.relpath(fp, root))
            except OSError:
                continue
    if no_img:
        issues.append(f'  {len(no_img)} page(s) still have no <img> tag: {no_img[:4]}')

    if issues:
        print('\n⚠️  Validation issues:')
        for i in issues:
            print(i)
    else:
        print('\n✅ Validation passed — robots.txt, 404 status, og:image format, '
              'schema categories, placeholders and images all check out.')


if __name__ == '__main__':
    main()
