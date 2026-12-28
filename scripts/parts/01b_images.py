
from og_card import PIL_AVAILABLE, font_report, render_social_card

OG_DIR = os.path.join(ROOT_DIR, 'images', 'og')


def og_image_path(slug):
    """Site-relative path of the generated PNG for a slug."""
    return f'images/og/{slug}.png'


def og_image_url(slug):
    return f'{BASE_URL}/{og_image_path(slug)}'


def build_og_image(slug, eyebrow, title, subtitle='', accent='#6366f1'):
    """Render a 1200x630 social card to images/og/<slug>.png. Returns the path.

    og_card.render_social_card raises CardFontError when no real, covering
    TrueType face exists and ValueError when the rendered card breaks a quality
    rule, so a broken card stops the build instead of shipping.
    """
    out = os.path.join(OG_DIR, f'{slug}.png')
    render_social_card(out, eyebrow, title, subtitle, accent)
    return og_image_path(slug)


def generate_sitewide_og_images():
    """One social card per page type. Returns the number written."""
    n = 0
    build_og_image('site', 'AI Tools Directory',
                   f'{SITE_NAME} — Free AI Tools',
                   'Video, image, text, audio, code and open models, curated free.')
    n += 1
    for cat in CATEGORIES:
        build_og_image(f'cat-{cat["slug"]}', cat['name'],
                       f'Free {cat["name"]}',
                       cat['long_desc'], accent=CATEGORY_ACCENTS[cat['slug']])
        n += 1
    for tool in TOOLS:
        build_og_image(f'tool-{tool["slug"]}',
                       next(c['name'] for c in CATEGORIES if c['slug'] == tool['category']),
                       tool['name'], tool['tagline'],
                       accent=CATEGORY_ACCENTS[tool['category']])
        n += 1
    for blog in BLOGS:
        build_og_image(f'post-{blog["slug"]}', 'Guide', blog['title'],
                       blog['description'][:150])
        n += 1
    for blog in CUSTOM_BLOGS:
        build_og_image(f'post-{blog["slug"]}', 'Hindi Guide', blog['title'],
                       blog['description'][:150])
        n += 1
    for blog in MARKDOWN_BLOGS:
        build_og_image(blog['slug'], 'Hindi Guide', blog['title'],
                       blog['description'][:150])
        n += 1
    for page in EXTRA_PAGES:
        build_og_image(f'page-{page["path"].replace("/", "-").replace(".html", "")}',
                       'MuftAI', page['title'], page.get('description', '')[:150])
        n += 1
    for slug, eyebrow, title, desc in CUSTOM_SITE_IMAGES:
        build_og_image(slug, eyebrow, title, desc[:150])
        n += 1
    return n


CATEGORY_ACCENTS = {
    'video-tools': '#f43f5e',
    'image-tools': '#ec4899',
    'text-tools': '#6366f1',
    'audio-tools': '#f59e0b',
    'code-tools': '#10b981',
    'models-tools': '#0ea5e9',
}
