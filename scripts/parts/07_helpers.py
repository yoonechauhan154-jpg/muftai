
# ─── Helpers ─────────────────────────────────────────────────────────────────
def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def write_file(path, content):
    ensure_dir(os.path.dirname(path))
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

def url_for(path):
    """Return canonical URL. Strips .html extension (Cloudflare auto-serves)."""
    path = path.lstrip('/')
    if path.endswith('.html'):
        path = path[:-5]
    if path.endswith('/index'):
        path = path[:-6]
    return f"{BASE_URL}/{path}" if path else BASE_URL + '/'

def href_for(path):
    """Return site-relative href. Strips .html for clean URLs."""
    path = path.lstrip('/')
    if path.endswith('.html'):
        path = '/' + path[:-5]
    elif path:
        path = '/' + path
    else:
        path = '/'
    return path

def make_link(href, label):
    return f'<a class="nav-link" href="{href}">{label}</a>'

def render_json_ld(data):
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>'

def render_list(items):
    return '<ul class="list-panel">' + ''.join(f'<li>{item}</li>' for item in items) + '</ul>'

def render_button(label, href=None, button_type='primary', id_attr=None, extra_classes='', attrs=''):
    classes = f"button button-{button_type}" + (f" {extra_classes}" if extra_classes else "")
    attr_parts = []
    if id_attr:
        attr_parts.append(f'id="{id_attr}"')
    if attrs:
        attr_parts.append(attrs)
    attr_string = ' ' + ' '.join(attr_parts) if attr_parts else ''
    if href:
        return f'<a class="{classes}" href="{href}"{attr_string}>{label}</a>'
    return f'<button type="button" class="{classes}"{attr_string}>{label}</button>'

def render_card(title, href, description, emoji, badges=None):
    badge_html = ''
    if badges:
        badge_html = ' '.join(f'<span class="tag">{b}</span>' for b in badges)
    return f'''<article class="tool-card glass-card">
<div class="tool-card-header"><div class="tool-emoji">{emoji}</div><div><h3>{title}</h3><p>{description}</p></div></div>
<div class="tool-card-meta">{badge_html}</div>
{render_button('Open Guide', href=href, button_type='secondary')}
</article>'''

def truncate_title(title, max_len=60):
    if len(title) <= max_len:
        return title
    return title[:max_len-1].rsplit(' ', 1)[0] + '\u2026'

def truncate_desc(desc, min_len=120, max_len=155):
    if len(desc) <= max_len:
        return desc.rstrip()
    # Cut back to the last word boundary, then drop any sentence punctuation
    # already sitting there. Without the rstrip, a description whose final word
    # ended a sentence produced "ideal hai.." in the meta description on
    # /tools/veo-3 and /tools/bing-image-creator.
    head = desc[:max_len - 1].rsplit(' ', 1)[0].rstrip(' .,;:!?-—')
    return head + '.'

# ─── Trust blocks ────────────────────────────────────────────────────────────
def render_verified_note(extra=''):
    return ('<p class="meta verified-note">Source checks and hands-on tests are different. '
            'Use dated source links where provided; older claims still need review. '
            '<a href="/pages/editorial-policy">Editorial standards</a>.' + extra + '</p>')

def render_author_box(include_photo=False):
    return f'<aside class="author-box glass-card"><strong>Published by {AUTHOR_NAME}</strong><p>{AUTHOR_DESCRIPTION}</p><p><a href="/author/{AUTHOR_SLUG}">Editorial team</a> · <a href="/pages/editorial-policy">Sources and testing</a></p></aside>'

def iso_content_date(value):
    for fmt in ('%Y-%m-%d', '%B %d, %Y', '%Y-%m-%dT%H:%M:%S+00:00'):
        try:
            return datetime.strptime(str(value), fmt).strftime('%Y-%m-%d')
        except ValueError:
            pass
    raise ValueError('Unrecognized content date: ' + str(value))

def render_figure(src, alt, caption):
    """A real in-content image with alt text. The site previously had zero
    <img> tags sitewide, which blocked image-search visibility entirely."""
    return (f'<figure class="content-figure">'
            f'<img src="{src}" alt="{alt}" width="1200" height="630" '
            f'loading="lazy" decoding="async">'
            f'<figcaption>{caption}</figcaption></figure>')

def render_related_cards(items, heading='Related Guides'):
    """items = [(title, href)] — the internal-linking backbone between posts."""
    if not items:
        return ''
    cards = ''.join(
        f'<a class="blog-card glass-card" href="{href}"><h4>{title}</h4></a>'
        for title, href in items)
    return (f'<section class="section-panel"><h2>{heading}</h2>'
            f'<div class="blog-grid">{cards}</div></section>')

def image_object_schema(url, alt):
    """ImageObject for a page's hero image, so it can surface in Google Images."""
    return {'@context': 'https://schema.org', '@type': 'ImageObject',
            'contentUrl': url, 'encodingFormat': 'image/png',
            'width': 1200, 'height': 630, 'caption': alt}

# ─── Breadcrumb ──────────────────────────────────────────────────────────────
def breadcrumb_schema(items):
    """items = [('Home', '/'), ('Category', '/pages/video-tools'), ...]"""
    return {
        '@context': 'https://schema.org',
        '@type': 'BreadcrumbList',
        'itemListElement': [
            {'@type': 'ListItem', 'position': i+1, 'name': name,
             'item': BASE_URL + href if not href.startswith('http') else href}
            for i, (name, href) in enumerate(items)
        ]
    }

def breadcrumb_html(items):
    parts = []
    for i, (name, href) in enumerate(items):
        if i == len(items) - 1:
            parts.append(f'<span aria-current="page">{name}</span>')
        else:
            parts.append(f'<a href="{href}">{name}</a>')
    return '<nav class="breadcrumb" aria-label="Breadcrumb">' + ' › '.join(parts) + '</nav>'

# ─── Feedback (shared form, button and dialog) ───────────────────────────────
# Markup lives in scripts/feedback_ui.py so scripts/publish_post.py, which builds
# the Markdown guides outside this generator, emits exactly the same thing.
from feedback_ui import (FEEDBACK_PAGE_PATH, FEEDBACK_TYPES, FEEDBACK_UNAVAILABLE,
                         FEEDBACK_WIDGET_MARKER, feedback_form_html,
                         feedback_widget_html, render_feedback_strip,
                         render_report_error)


# ─── Person schema (named author — E-E-A-T) ─────────────────────────────────
AUTHOR_SCHEMA = {
    '@context': 'https://schema.org',
    '@type': 'Organization',
    'name': AUTHOR_NAME,
    'url': f'{BASE_URL}/author/{AUTHOR_SLUG}',
    'description': AUTHOR_DESCRIPTION,
    'parentOrganization': {'@type': 'Organization', 'name': SITE_NAME, 'url': BASE_URL + '/'},
    'knowsAbout': ['Free AI tools', 'AI pricing and free tiers', 'AI model comparisons'],
    'sameAs': AUTHOR_SAMEAS,
}

# ─── Organization Schema ─────────────────────────────────────────────────────
ORG_SCHEMA = {
    '@context': 'https://schema.org',
    '@type': 'Organization',
    'name': SITE_NAME,
    'url': BASE_URL + '/',
    'logo': BASE_URL + '/favicon.svg',
    'image': BASE_URL + '/' + OG_IMAGE_PATH,
    'description': 'A curated directory of free AI tools with guides, comparisons, and reviews.',
    'knowsAbout': ['Free AI tools', 'AI video generators', 'AI image generators',
                   'AI chatbots', 'AI coding assistants', 'Open-source AI models'],
    'sameAs': ORG_SAMEAS,
}


def hreflang_tags(alternates):
    """alternates = [(lang_code, path), ...] -> link hreflang set incl. x-default."""
    if not alternates:
        return ''
    out = []
    for lang, p in alternates:
        out.append(f'<link rel="alternate" hreflang="{lang}" href="{url_for(p)}">')
    default = next((p for lang, p in alternates if lang == 'en'), alternates[0][1])
    out.append(f'<link rel="alternate" hreflang="x-default" href="{url_for(default)}">')
    return '\n'.join(out)


# ─── render_head — complete SEO metadata ──────────────────────────────────────
def render_head(title, description, path, og_type='website', canonical=None,
                 extra_links='', noindex=False, article_date=None, breadcrumbs=None,
                 lang=None, og_image=None, alternates=None, in_language=None,
                 extra_meta=''):
    canonical_url = canonical or url_for(path)
    og_image_url_ = og_image or f"{BASE_URL}/{OG_IMAGE_PATH}"
    if og_image_url_.startswith('/'):
        og_image_url_ = BASE_URL + og_image_url_
    robots = 'noindex, follow' if noindex else 'index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1'
    lang = lang or SITE_LANGUAGE
    in_language = in_language or lang

    bc_html = ''
    bc_schema = ''
    if breadcrumbs:
        bc_html = breadcrumb_html(breadcrumbs)
        bc_schema = render_json_ld(breadcrumb_schema(breadcrumbs))

    article_meta = ''
    if article_date:
        article_meta = f'''<meta property="article:published_time" content="{iso_content_date(article_date)}">
<meta property="article:author" content="{SITE_AUTHOR}">'''

    alternates_html = hreflang_tags(alternates)

    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canonical_url}">
{alternates_html}
<meta name="robots" content="{robots}">
<meta name="author" content="{SITE_AUTHOR}">
<meta name="theme-color" content="{THEME_COLOR}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{canonical_url}">
<meta property="og:locale" content="en_US">
<meta property="og:image" content="{og_image_url_}">
<meta property="og:image:secure_url" content="{og_image_url_}">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{title}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{description}">
<meta name="twitter:image" content="{og_image_url_}">
<meta name="twitter:image:alt" content="{title}">
{article_meta}
{extra_meta}
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/favicon.svg">
<link rel="manifest" href="/manifest.webmanifest">
<link rel="sitemap" type="application/xml" href="/sitemap.xml">
<link rel="stylesheet" href="/assets/styles.css">
<script defer src="/assets/scripts.js"></script>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-1294547754833643" crossorigin="anonymous"></script>
{bc_schema}
{extra_links}
</head>
<body class="page-body">
<a class="skip-link" href="#main-content">Skip to content</a>
<header class="site-header">
<div class="site-shell header-shell">
<a class="brand-logo" href="/">{SITE_NAME}</a>
<nav class="main-nav" aria-label="Primary navigation">{''.join(make_link(l['href'], l['label']) for l in COMMON_NAV_LINKS)}</nav>
<button type="button" class="nav-toggle" aria-expanded="false" aria-controls="mobile-menu" id="mobileToggle">Menu</button>
</div>
<div class="mobile-menu" id="mobile-menu" role="navigation" aria-label="Mobile navigation" hidden>{''.join(make_link(l['href'], l['label']) for l in COMMON_NAV_LINKS)}</div>
</header>
<main class="page-shell" id="main-content">
{bc_html}
'''
