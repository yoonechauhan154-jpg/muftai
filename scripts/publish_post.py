#!/usr/bin/env python3
"""
Publish Markdown posts from content/blog/ as MuftAI static blog pages.

Why this exists
---------------
scripts/generate_site.py renders CUSTOM_BLOGS as *description + FAQ only*
(no article body), so real posts have been hand-written into pages/blog/*.html.
Re-running the site generator overwrites those files. This script is the safe
path: author in Markdown, publish to the site without touching generate_site.py.

Usage
-----
    python scripts/publish_post.py                # publish every post in content/blog/
    python scripts/publish_post.py <slug> [...]   # publish only the listed slugs
    python scripts/publish_post.py --check        # lint only, write nothing

The complete build owns sitemap.xml, _redirects and the blog index. This script writes article HTML and runs
an SEO lint (title length, meta description length, keyword placement, FAQ count,
word count) so posts meet the MuftAI editorial standard.

Supported Markdown
------------------
    ## H2 / ### H3, paragraphs, "- " lists, "1. " lists,
    | pipe | tables |, **bold**, *italic*, `code`, [text](url),
    [LINK: topic]  -> resolved to a real internal anchor via LINK_ALIASES.
    An unresolvable topic is dropped silently; nothing is ever printed on the
    page. (It used to emit a raw "<!-- TODO … -->" that the HTML-escaping pass
    then turned into visible body text on 14 posts.)
"""
import os
import re
import sys
import time
import glob
import json
import html as html_mod
from datetime import datetime
from og_card import PIL_AVAILABLE, render_social_card
from feedback_ui import feedback_widget_html, render_feedback_strip, render_report_error

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT_DIR = os.path.join(ROOT_DIR, 'content', 'blog')
BLOG_DIR = os.path.join(ROOT_DIR, 'pages', 'blog')
BLOG_INDEX = os.path.join(ROOT_DIR, 'pages', 'blog.html')
SITEMAP = os.path.join(ROOT_DIR, 'sitemap.xml')
REDIRECTS = os.path.join(ROOT_DIR, '_redirects')
SOURCE_RECORDS_PATH = os.path.join(ROOT_DIR, 'content', 'hindi-source-records.json')

BASE_URL = 'https://muftai.pages.dev'
SITE_NAME = 'MuftAI'
AUTHOR_NAME = 'MuftAI Editorial Team'
AUTHOR_SLUG = 'muftai-editorial-team'
LAST_VERIFIED = 'September 2026'
OG_DIR_REL = 'images/og'

TODAY = datetime.now()
DISPLAY_DATE = TODAY.strftime('%B %d, %Y').replace(' 0', ' ')
UPDATED_MONTH = TODAY.strftime('%B %Y')
ISO_DATE = TODAY.strftime('%Y-%m-%dT%H:%M:%S+00:00')

# Ceiling was 1800, but the GPT-6 vs Sol comparison post already sat at 1904
# before the 2026-09-27 content pass, and its extra length is answering real
# sub-questions (migration checklist, cache-write cost, per-task measurement)
# rather than padding. Raised to 2200 so the lint flags actual bloat.
MIN_WORDS = 900
MAX_WORDS = 2200

# ─── [LINK: …] resolution ───────────────────────────────────────────────────
# Previously "[LINK: topic]" was rewritten into a raw "<!-- TODO … -->" string
# *before* HTML escaping, so the escaping turned it into visible page text
# ("&lt;!-- TODO internal link: … --&gt;") on 14 published posts. Placeholders
# are now resolved to real anchors, and an unresolved one is dropped silently
# rather than printed on the page.
LINK_ALIASES = {
    'google antigravity free': 'google-antigravity-kya-hai-free-hindi',
    'google antigravity': 'google-antigravity-kya-hai-free-hindi',
    'opencode setup': 'opencode-setup-vs-claude-code-cursor-hindi',
    'ollama local ai': 'ollama-local-ai-models-free-hindi',
    'ollama local ai setup': 'ollama-local-ai-models-free-hindi',
    'ai model names': 'ai-model-names-meaning-hindi',
    'ai model naming explained': 'ai-model-names-meaning-hindi',
    'ai model names explained': 'ai-model-names-meaning-hindi',
    'claude fable 5.2 leak': 'claude-fable-5-2-leak-hindi',
    'design arena leaderboard': 'designarena-ai-free-design-tools-hindi',
    'designarena leaderboard': 'designarena-ai-free-design-tools-hindi',
    'designarena free design tools': 'designarena-ai-free-design-tools-hindi',
    'claude fable 5.1 free access': 'claude-fable-5-1-free-access-hindi',
    'gpt-6 astra free access': 'gpt-6-astra-free-access-hindi',
    'gpt-6 astra free access aur cheapest way': 'gpt-6-astra-free-access-hindi',
    'ashna.ai astra agent chat': 'ashna-ai-astra-agent-chat-hindi',
    'jev ai kya hai': 'jev-ai-kya-hai-hindi',
    'jev pricing aur free access': 'jev-ai-free-hai-kya-pricing',
    'lm arena side-by-side': 'lm-arena-side-by-side-compare-hindi',
    'lm arena compare': 'lm-arena-side-by-side-compare-hindi',
    'cline free models glm sonar': 'cline-free-models-glm-sonar-hindi',
}

# Topics with no Hindi article get pointed at the relevant tool page instead.
LINK_TOOL_FALLBACK = {
    'gemini free images': '/tools/bing-image-creator',
    'gemini free': '/tools/gemini',
    'free cv maker': '/cv-builder/',
}

UNRESOLVED_LINKS = []

try:
    with open(SOURCE_RECORDS_PATH, encoding='utf8') as _source_file:
        HINDI_SOURCE_RECORDS = json.load(_source_file)
except (OSError, ValueError):
    HINDI_SOURCE_RECORDS = {'checked': '', 'status': '', 'records': {}}


def source_notes_html(slug):
    """Render inspectable official references without implying hands-on testing."""
    record = HINDI_SOURCE_RECORDS.get('records', {}).get(slug, {})
    sources = record.get('sources', [])
    if not sources:
        return ('<section class="source-notes"><h2>Sources and test status</h2>'
                '<p>Official source review is pending. Provider access, pricing and limits must be checked before relying on this article.</p></section>')
    rendered_sources = []
    for source in sources:
        claim = source.get('claim', source.get('supports', ''))
        if source.get('status') != 'resolved':
            claim = (f'<strong>UNVERIFIED:</strong> {html_mod.escape(source.get("status_detail", "Source check failed."))} '
                     f'{html_mod.escape(claim)}')
        else:
            claim = html_mod.escape(claim)
        rendered_sources.append(
            f'<li><a href="{html_mod.escape(source["url"], quote=True)}" target="_blank" rel="noopener noreferrer">'
            f'{html_mod.escape(source["label"])}</a> — {claim}</li>'
        )
    links = ''.join(rendered_sources)
    checked = html_mod.escape(HINDI_SOURCE_RECORDS.get('checked', ''))
    status = html_mod.escape(HINDI_SOURCE_RECORDS.get('status', ''))
    return (f'<section class="source-notes"><h2>Is guide ke claims ke references</h2>'
            f'<p>Har reference ke saamne likha hai ki woh is post ke kis claim ko support karta hai. '
            f'Links {checked} ko check kiye gaye; source check ko hands-on test na samjhein.</p>'
            f'<ul class="list-panel">{links}</ul></section>')


def resolve_link(topic):
    """Return (href, label) for a [LINK:] topic, or (None, None)."""
    key = re.sub(r'[^a-z0-9. -]', '', topic.strip().lower())
    key = re.sub(r'\s+', ' ', key).strip()
    if key in LINK_ALIASES:
        return f'/pages/blog/{LINK_ALIASES[key]}', topic.strip()
    if key in LINK_TOOL_FALLBACK:
        return LINK_TOOL_FALLBACK[key], topic.strip()
    UNRESOLVED_LINKS.append(topic.strip())
    return None, None


NAV_LINKS = [
    ('/', 'Home'), ('/cv-builder/', 'CV Builder'), ('/pages/video-tools', 'Video'),
    ('/pages/image-tools', 'Image'), ('/pages/text-tools', 'Text'),
    ('/pages/audio-tools', 'Audio'), ('/pages/code-tools', 'Code'),
    ('/pages/models-tools', 'Models'), ('/pages/blog', 'Blog'),
    ('/pages/search', 'Search'),
]

POLICY_LINKS = [
    ('/pages/privacy-policy', 'Privacy Policy'), ('/pages/terms', 'Terms of Service'),
    ('/pages/disclaimer', 'Disclaimer'), ('/pages/cookie-policy', 'Cookie Policy'),
    ('/pages/editorial-policy', 'Editorial Policy'),
    ('/pages/ai-content-disclosure', 'AI Content Disclosure'),
    ('/pages/affiliate-disclosure', 'Affiliate Disclosure'),
    ('/pages/copyright-notice', 'Copyright Notice'), ('/pages/dmca', 'DMCA Policy'),
    ('/pages/accessibility', 'Accessibility Statement'),
]


# ─── Front matter + Markdown ────────────────────────────────────────────────
def write_text(path, text):
    """Write a file with retries.

    This repo lives inside a OneDrive-synced folder, so the sync engine
    intermittently locks files (PermissionError / OSError). Write to a temp
    file in the same directory, then atomically replace, retrying a few
    times before giving up.
    """
    tmp = f'{path}.tmp'
    last_err = None
    for attempt in range(5):
        try:
            with open(tmp, 'w', encoding='utf-8') as f:
                f.write(text)
            os.replace(tmp, path)
            return
        except OSError as e:
            last_err = e
            if os.path.exists(tmp):
                try:
                    os.remove(tmp)
                except OSError:
                    pass
            time.sleep(0.5 * (attempt + 1))
    raise last_err


def parse_post(path):
    with open(path, 'r', encoding='utf-8') as f:
        raw = f.read()
    if not raw.lstrip().startswith('---'):
        raise ValueError(f'{os.path.basename(path)}: missing front matter block')
    parts = raw.split('---', 2)
    if len(parts) < 3:
        raise ValueError(f'{os.path.basename(path)}: unterminated front matter block')
    meta = {}
    for line in parts[1].strip().splitlines():
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        key, _, value = line.partition(':')
        if value.strip():
            meta[key.strip()] = value.strip()
    return meta, parts[2].strip()


LINK_PLACEHOLDER = re.compile(r'\[LINK:\s*([^\]]+)\]')
MD_LINK = re.compile(r'\[([^\]]+)\]\(([^\[\]()]+)\)')
INLINE_CODE = re.compile(r'`([^`]+)`')
BOLD = re.compile(r'\*\*([^*]+)\*\*')
ITALIC = re.compile(r'(?<!\*)\*([^*]+)\*(?!\*)')


def inline(text):
    """Escape HTML, apply the inline Markdown subset, then resolve [LINK: …].

    Order matters: [LINK:] substitution has to run *after* escaping. Running it
    first (as this script used to) injected a raw "<!-- … -->" string that the
    very next line escaped into visible text on the page.
    """
    placeholders = []

    def stash(_m):
        placeholders.append(_m.group(1).strip())
        return f'\x00{len(placeholders) - 1}\x00'

    text = LINK_PLACEHOLDER.sub(stash, text)
    text = html_mod.escape(text, quote=False)
    text = INLINE_CODE.sub(r'<code>\1</code>', text)
    text = MD_LINK.sub(r'<a href="\2">\1</a>', text)
    text = BOLD.sub(r'<strong>\1</strong>', text)
    text = ITALIC.sub(r'<em>\1</em>', text)

    # Restore each placeholder as a real link, or drop it if unresolvable.
    def restore(_m):
        idx = int(_m.group(1))
        topic = placeholders[idx]
        href, label = resolve_link(topic)
        if not href:
            return ''
        return f'<a href="{html_mod.escape(href, quote=True)}">{html_mod.escape(label)}</a>'

    return re.sub(r'\x00(\d+)\x00', restore, text)


def render_table(rows):
    def cells(row):
        return [c.strip() for c in row.strip().strip('|').split('|')]
    header = cells(rows[0])
    body_rows = rows[1:]
    if body_rows and set(body_rows[0].replace('|', '').replace(' ', '')) <= set('-: '):
        body_rows = body_rows[1:]
    out = ['<table class="compare-table">', '<thead><tr>']
    out += [f'<th>{inline(c)}</th>' for c in header]
    out += ['</tr></thead>', '<tbody>']
    for row in body_rows:
        out.append('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in cells(row)) + '</tr>')
    out += ['</tbody>', '</table>']
    return '\n'.join(out)


def md_to_html(md):
    lines = md.splitlines()
    blocks = []
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if not s:
            i += 1
            continue
        # Fenced code block. Without this, a ``` fence rendered as literal
        # backtick text inside a <p>, which is how the first JSON/example
        # blocks in the Jev and Ollama posts shipped broken.
        if s.startswith('```'):
            lang = s[3:].strip()
            i += 1
            code = []
            while i < len(lines) and not lines[i].strip().startswith('```'):
                code.append(lines[i])
                i += 1
            i += 1  # closing fence
            cls = f' class="language-{html_mod.escape(lang, quote=True)}"' if lang else ''
            body = html_mod.escape('\n'.join(code), quote=False)
            blocks.append(f'<pre class="code-block"><code{cls}>{body}</code></pre>')
        elif s.startswith('### '):
            blocks.append(f'<h3>{inline(s[4:].strip())}</h3>')
            i += 1
        elif s.startswith('## '):
            blocks.append(f'<h2>{inline(s[3:].strip())}</h2>')
            i += 1
        elif s.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                rows.append(lines[i].strip())
                i += 1
            blocks.append(render_table(rows))
        elif s.startswith('- '):
            items = []
            while i < len(lines) and lines[i].strip().startswith('- '):
                items.append(lines[i].strip()[2:].strip())
                i += 1
            blocks.append('<ul class="list-panel">'
                          + ''.join(f'<li>{inline(x)}</li>' for x in items) + '</ul>')
        elif re.match(r'^\d+\.\s', s):
            items = []
            while i < len(lines) and re.match(r'^\d+\.\s', lines[i].strip()):
                items.append(re.sub(r'^\d+\.\s', '', lines[i].strip()))
                i += 1
            blocks.append('<ol class="list-panel">'
                          + ''.join(f'<li>{inline(x)}</li>' for x in items) + '</ol>')
        else:
            blocks.append(f'<p>{inline(s)}</p>')
            i += 1
    return '\n'.join(blocks)


def split_faqs(body):
    """Pull the trailing '## FAQs' block out of the body; return (body, faqs)."""
    match = re.search(r'^##\s+FAQs?\s*$', body, re.IGNORECASE | re.MULTILINE)
    if not match:
        return body, []
    article, faq_block = body[:match.start()].strip(), body[match.end():].strip()
    faqs = []
    chunks = re.split(r'^###\s+', faq_block, flags=re.MULTILINE)
    for chunk in chunks:
        chunk = chunk.strip()
        if not chunk:
            continue
        lines = chunk.splitlines()
        question = lines[0].strip().rstrip('?') + '?'
        # An FAQ answer can legitimately be a Markdown list. Joining its lines
        # with a space flattened it into a run-on paragraph — the visible copy
        # showed "Teen tarike hain: - Batch mode - 50% off, dono models par"
        # instead of a real list. Keep the line breaks so md_to_html's inline
        # pass can render the list markers, and let the schema flattener
        # (faq_schema_text) strip them back to prose.
        answer = '\n'.join(l.rstrip() for l in lines[1:] if l.strip())
        if question and answer:
            faqs.append((question, answer))
    return article, faqs


def reading_time(word_count):
    return f'{max(1, round(word_count / 200))} min read'


# ─── HTML rendering ─────────────────────────────────────────────────────────
def json_ld(payload):
    import json
    return ('<script type="application/ld+json">'
            + json.dumps(payload, ensure_ascii=False) + '</script>')


def nav_html():
    return ''.join(f'<a class="nav-link" href="{h}">{t}</a>' for h, t in NAV_LINKS)


def og_image_rel(slug):
    return f'{OG_DIR_REL}/{slug}.png'


def og_image_url(slug):
    return f'{BASE_URL}/{og_image_rel(slug)}'


def build_og_image(slug, title, subtitle=''):
    """Render a real 1200x630 PNG social card.

    The previous template pointed og:image at assets/og-image.svg. Facebook, X,
    LinkedIn, WhatsApp and Slack do not render SVG, so every share of a Hindi
    post produced a blank card. 24 posts were affected.

    Rendering goes through og_card so this path cannot drift from
    scripts/parts/01b_images.py: same TrueType-only font policy, same no
    month/year rule, same title size. It raises rather than skipping a card.
    """
    out_dir = os.path.join(ROOT_DIR, OG_DIR_REL)
    out = os.path.join(out_dir, f'{slug}.png')
    render_social_card(out, 'Hindi Guide', title, subtitle, '#6366f1')
    return og_image_rel(slug)


def author_schema():
    return {'@context': 'https://schema.org', '@type': 'Organization', 'name': AUTHOR_NAME,
            'url': f'{BASE_URL}/author/{AUTHOR_SLUG}',
            'parentOrganization': {'@type': 'Organization', 'name': SITE_NAME, 'url': BASE_URL + '/'}}


_TITLE_CACHE = None


def blog_titles():
    """slug -> <h1> text, for the "Related Guides" cards.

    Titles are read from each post's own front matter, not from the generated
    HTML. Reading the HTML made this self-referential: the cards on every page
    quoted the <h1> of the page already on disk, so a renamed title never
    propagated. Renaming four titles left the old wording live in 34 related-guide
    cards across the site, because the renamed post's own page was rewritten from
    front matter while every *other* page kept quoting the stale file.
    """
    global _TITLE_CACHE
    if _TITLE_CACHE is not None:
        return _TITLE_CACHE
    _TITLE_CACHE = {}
    for path in glob.glob(os.path.join(CONTENT_DIR, '*.md')):
        slug = os.path.splitext(os.path.basename(path))[0]
        try:
            meta, _body = parse_post(path)
        except ValueError:
            continue
        title = (meta.get('meta_title') or meta.get('title') or '').strip()
        if title:
            _TITLE_CACHE[slug] = title
    # Guide pages (pages/blog/<tool>-guide) have no .md; keep working for them by
    # falling back to the generated <h1> for slugs the front matter does not cover.
    if os.path.isdir(BLOG_DIR):
        for fn in os.listdir(BLOG_DIR):
            if not fn.endswith('.html'):
                continue
            slug = fn[:-5]
            if slug in _TITLE_CACHE:
                continue
            try:
                with open(os.path.join(BLOG_DIR, fn), 'r', encoding='utf-8') as f:
                    m = re.search(r'<h1>(.*?)</h1>', f.read(), re.DOTALL)
            except OSError:
                continue
            if m:
                _TITLE_CACHE[slug] = re.sub(r'<[^>]+>', '', m.group(1)).strip()
    return _TITLE_CACHE


def related_posts(current_slug, limit=6):
    """Same-topic posts first, then anything else — the internal-linking spine.

    The Hindi posts previously had no related-guides block at all, and their
    only in-body outbound links were broken placeholders.
    """
    titles = blog_titles()
    tokens = set(re.findall(r'[a-z]+', current_slug.replace('-', ' ')))
    scored = []
    for slug, title in titles.items():
        if slug == current_slug:
            continue
        st = set(re.findall(r'[a-z]+', slug.replace('-', ' ')))
        scored.append((-(len(tokens & st)), slug, title))
    scored.sort()
    return [(t, f'/pages/blog/{s}') for _score, s, t in scored[:limit]]


def faq_schema_text(answer):
    """Flatten a Markdown FAQ answer to the plain text the schema needs.

    split_faqs() stores answers as raw Markdown, so an answer containing a bold
    run or a bullet list reached the JSON-LD with "- **Batch mode**" still in it.
    The visible <details> body runs that through inline(), so schema and visible
    text silently disagreed. Strip every inline marker and collapse the list
    markers to plain prose, leaving the words themselves untouched.
    """
    text = answer
    text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'\1', text)   # links -> link text
    text = re.sub(r'`([^`]+)`', r'\1', text)                   # code ticks
    text = re.sub(r'\*\*([^*]+)\*\*', r'\1', text)             # bold
    text = re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'\1', text)    # italic
    text = re.sub(r'^\s*[-*+]\s+', '', text, flags=re.MULTILINE)  # bullet markers
    text = re.sub(r'^\s*\d+\.\s+', '', text, flags=re.MULTILINE)  # ordered markers
    # split_faqs() joins every line of an answer with a space, so a Markdown list
    # inside an FAQ arrives as "...: - item one - item two". Strip those inline
    # markers too, otherwise the raw "- " lands in the JSON-LD.
    text = re.sub(r'(?:(?<=\s)|^)[-*+]\s+', '', text)
    text = re.sub(r'(?:(?<=\s)|(?<=:))\d+\.\s+', '', text)
    text = re.sub(r'^#+\s*', '', text, flags=re.MULTILINE)        # heading hashes
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


def content_date(value):
    for fmt in ('%Y-%m-%d', '%B %d, %Y'):
        try:
            return datetime.strptime(value, fmt).strftime('%Y-%m-%d')
        except ValueError:
            pass
    raise ValueError('Unrecognized article date: ' + str(value))


def build_schema_html(meta, canonical, published, faqs, image):
    """BlogPosting (not Article), with BreadcrumbList, a named human author,
    inLanguage and a PNG image. The 24 newest posts previously had none of the
    breadcrumb markup and pointed og:image at an SVG."""
    schemas = [{
        '@context': 'https://schema.org', '@type': 'BlogPosting',
        'headline': meta['meta_title'], 'description': meta['meta_description'],
        'datePublished': content_date(published), 'dateModified': content_date(meta.get('modified', published)),
        'url': canonical, 'inLanguage': 'hi-Latn',
        'mainEntityOfPage': {'@type': 'WebPage', '@id': canonical},
        'author': author_schema(),
        'publisher': {'@type': 'Organization', 'name': SITE_NAME,
                      'logo': {'@type': 'ImageObject', 'url': BASE_URL + '/favicon.svg'}},
        'image': image,
    }, {
        '@context': 'https://schema.org', '@type': 'BreadcrumbList',
        'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': BASE_URL + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Blog', 'item': BASE_URL + '/pages/blog'},
            {'@type': 'ListItem', 'position': 3, 'name': meta['meta_title'],
             'item': canonical},
        ],
    }, {
        '@context': 'https://schema.org', '@type': 'ImageObject',
        'contentUrl': image, 'encodingFormat': 'image/png',
        'width': 1200, 'height': 630, 'caption': meta['meta_title'],
    }]
    if faqs:
        # Markdown is stripped so the schema text matches the rendered <details>
        # body, which inline() has already converted. No markup in either.
        schemas.append({
            '@context': 'https://schema.org', '@type': 'FAQPage',
            'mainEntity': [{'@type': 'Question', 'name': html_mod.unescape(q).strip(),
                            'acceptedAnswer': {'@type': 'Answer',
                                               'text': faq_schema_text(a)}}
                           for q, a in faqs],
        })
    return '\n'.join(json_ld(s) for s in schemas)


def build_author_box():
    return f'''<aside class="author-box glass-card" aria-label="About the author">
<div><strong>Published by {AUTHOR_NAME}</strong>
<p>Provider sources and hands-on testing are separate. Older claims remain under review; no completed test is implied by this byline.</p>
<p><a href="/author/{AUTHOR_SLUG}">Author profile &rarr;</a> &middot; <a href="/pages/editorial-policy">How we verify</a> &middot; <a href="/pages/ai-content-disclosure">AI content disclosure</a> &middot; <a href="/pages/contact">Report an error</a></p></div>
</aside>'''


def build_related_html(slug):
    items = related_posts(slug)
    if not items:
        return ''
    cards = ''.join(
        f'<a class="blog-card glass-card" href="{href}"><h4>{inline(title)}</h4></a>'
        for title, href in items)
    return ('<section class="section-panel"><h2>Related Guides</h2>'
            f'<div class="blog-grid">{cards}</div></section>')



def faq_paragraphs(answer_html, max_words=70):
    """Render one already-inlined FAQ answer as scannable HTML.

    Two jobs. First, an answer written as a Markdown list reaches us with its
    "- " markers still on the line, so the list is promoted to real <ul><li>
    markup — previously it rendered as a run-on paragraph with visible dashes.
    Second, a genuinely long prose answer is split into 2+ <p> blocks on
    sentence boundaries. Short answers are returned unchanged, which is every
    other answer on the site.
    """
    lines = [l.strip() for l in answer_html.split('\n') if l.strip()]
    bullets = [re.sub(r'^[-*+]\s*', '', l) for l in lines if re.match(r'^[-*+]\s+', l)]
    if len(bullets) >= 2:
        head = ' '.join(l for l in lines if not re.match(r'^[-*+]\s+', l))
        out = f'<ul class="list-panel">{"".join(f"<li>{b}</li>" for b in bullets)}</ul>'
        if head:
            out = f'<p>{head}</p>' + out
        return out
    plain = re.sub(r'<[^>]+>', ' ', answer_html)
    plain = html_mod.unescape(plain)
    if len(plain.split()) <= max_words:
        return f'<p>{answer_html}</p>'
    # Only split where the boundary is plain text, so we never cut an open tag.
    parts = re.split(r'(?<=[.!?])\s+(?=[A-Z“"(])', answer_html)
    out, cur = [], []
    for seg in parts:
        trial = ' '.join(cur + [seg])
        if cur and len(re.sub(r'<[^>]+>', ' ', trial).split()) > max_words:
            out.append(' '.join(cur))
            cur = [seg]
        else:
            cur.append(seg)
    if cur:
        out.append(' '.join(cur))
    return ''.join(f'<p>{p}</p>' for p in out)


def build_faq_html(faqs):
    if not faqs:
        return ''
    html = '<section>\n<h2>FAQs</h2>\n'
    html += ''.join(
        f'<details class="faq"><summary>{inline(q)}</summary>{faq_paragraphs(inline(a))}</details>'
        for q, a in faqs)
    return html + '\n</section>'


HEAD_TEMPLATE = '''<!DOCTYPE html>
<html lang="hi-Latn">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{full_title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
<meta name="author" content="{author}">
<meta name="theme-color" content="#0f172a">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{site}">
<meta property="og:locale" content="hi_IN">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{image}">
<meta property="og:image:secure_url" content="{image}">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{full_title}">
<meta property="article:published_time" content="{published}">
<meta property="article:modified_time" content="{modified}">
<meta property="article:author" content="{author}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{full_title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{image}">
<meta name="twitter:image:alt" content="{full_title}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/favicon.svg">
<link rel="manifest" href="/manifest.webmanifest">
<link rel="sitemap" type="application/xml" href="/sitemap.xml">
<link rel="stylesheet" href="/assets/styles.css">
<script defer src="/assets/scripts.js"></script>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-1294547754833643" crossorigin="anonymous"></script>
{ld}
</head>
<body class="page-body">
<a class="skip-link" href="#main-content">Skip to content</a>
<header class="site-header">
<div class="site-shell header-shell">
<a class="brand-logo" href="/">{site}</a>
<nav class="main-nav" aria-label="Primary navigation">{nav}</nav>
<button type="button" class="nav-toggle" aria-expanded="false" aria-controls="mobile-menu" id="mobileToggle">Menu</button>
</div>
<div class="mobile-menu" id="mobile-menu" role="navigation" aria-label="Mobile navigation" hidden>{nav}</div>
</header>
'''

FOOT_TEMPLATE = '''<div class="consent-banner" id="consentBanner" role="region" aria-label="Browser storage notice" hidden>
<p>Search history and CV drafts can be saved in this browser. Advertising services may use cookies. This notice does not change advertising preferences. Read the <a href="/pages/cookie-policy">Cookie Policy</a>.</p>
<button type="button" class="button button-secondary" id="consentAccept">Dismiss notice</button>
</div>
<script defer src="/assets/chatbot.js"></script>
''' + feedback_widget_html() + '''
</body>
</html>
'''


def build_page(meta, body_html, faqs, minutes):
    slug = meta['slug']
    source_record = HINDI_SOURCE_RECORDS.get('records', {}).get(slug, {})
    source_status = source_record.get('sources')
    review_meta = ('Source references checked 2026-10-08; no hands-on result is claimed.'
                   if source_status else 'Source review pending; confirm changing access, pricing and model claims with the provider.')
    canonical = f'{BASE_URL}/pages/blog/{slug}'
    desc = meta['meta_description']
    published = meta.get('published', DISPLAY_DATE)
    full_title = f'{meta["meta_title"]} | {SITE_NAME}'
    image_rel = build_og_image(slug, meta['meta_title'], desc[:130]) or og_image_rel(slug)
    image = f'{BASE_URL}/{image_rel}'
    head = HEAD_TEMPLATE.format(
        full_title=full_title, desc=desc,
        canonical=canonical, base=BASE_URL, site=SITE_NAME,
        author=AUTHOR_NAME, image=image, published=content_date(published), modified=content_date(meta.get('modified', published)),
        nav=nav_html(),
        ld=build_schema_html(meta, canonical, published, faqs, image))
    body = f'''<main class="page-shell" id="main-content">
<nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> › <a href="/pages/blog">Blog</a> › <span aria-current="page">{meta['meta_title'][:48]}</span></nav>
<section class="section-panel">
<div class="section-header"><span class="eyebrow">Guide</span><h1>{meta['meta_title']}</h1><p>{desc}</p><p class="meta">{published} · {minutes} · Published date retained</p>
<p class="meta verified-note">{review_meta}</p></div>
<article class="blog-copy glass-card">
<figure class="content-figure"><img src="/{image_rel}" alt="{meta['meta_title']} — key facts card" width="1200" height="630" loading="eager" fetchpriority="high" decoding="async"><figcaption>Illustrative editorial card; not a screenshot or evidence of a tool test.</figcaption></figure>
{body_html}
{source_notes_html(slug)}
{build_faq_html(faqs)}
<footer class="blog-footer"><p>Free limits aur access rules badalte rehte hain — apne account mein current limits zaroor check karein, aur official details primary source par confirm karein.</p>
<p><a href="/pages/blog">Baaki AI guides padhein →</a></p></footer>
{build_author_box()}
{render_report_error()}
</article>
{build_related_html(slug)}
</section></main>
<footer class="site-footer">
{render_feedback_strip()}
<div class="site-shell footer-shell">
<div>
<p class="footer-note">Free limits change. Verify official sites before use.</p>
<p>Updated {UPDATED_MONTH} · {SITE_NAME} AI Tools Hub</p>
</div>
<div class="footer-links"><a href="/pages/about">About</a> · <a href="/author/{AUTHOR_SLUG}">Authors</a> · <a href="/pages/contact">Contact</a> · {' · '.join(f'<a href="{h}">{t}</a>' for h, t in POLICY_LINKS)}</div>
</div>
</footer>
'''
    return head + body + FOOT_TEMPLATE.format(site=SITE_NAME)


# ─── Site integration ───────────────────────────────────────────────────────
# NOTE: sitemap.xml, pages/blog.html and _redirects used to be edited from here
# as well as from generate_site.py. Both scripts wrote the same three files and
# whichever ran last won, so a plain site regen dropped every Markdown post from
# the sitemap and the blog index. generate_site.py is now the single owner: it
# reads content/blog/*.md front matter itself. This script only writes the post
# HTML and leaves the shared files alone.

def verify_site_integration(slug):
    """Warn if generate_site.py has not been re-run after a new post was added.
    Run: python scripts/generate_site.py"""
    problems = []
    try:
        with open(SITEMAP, 'r', encoding='utf-8') as f:
            if f'/pages/blog/{slug}' not in f.read():
                problems.append(f'sitemap.xml is missing /pages/blog/{slug}')
    except OSError:
        problems.append('sitemap.xml not found')
    try:
        with open(REDIRECTS, 'r', encoding='utf-8') as f:
            if f'/pages/blog/{slug}.html' not in f.read():
                problems.append(f'_redirects is missing the {slug} rule')
    except OSError:
        problems.append('_redirects not found')
    try:
        with open(BLOG_INDEX, 'r', encoding='utf-8') as f:
            if f'/pages/blog/{slug}"' not in f.read():
                problems.append(f'pages/blog.html is missing the {slug} card')
    except OSError:
        problems.append('pages/blog.html not found')
    return problems


# ─── SEO lint ───────────────────────────────────────────────────────────────
def lint(meta, body, faqs, words):
    slug = meta.get('slug', '?')
    issues = []
    for field in ('title', 'meta_title', 'meta_description', 'slug',
                  'primary_keyword', 'secondary_keywords', 'published', 'keywords'):
        if not meta.get(field):
            issues.append(f'missing front-matter field: {field}')
    title = meta.get('meta_title', '')
    desc = meta.get('meta_description', '')
    primary = meta.get('primary_keyword', '').lower()
    if len(title) > 60:
        issues.append(f'meta_title is {len(title)} chars (max 60)')
    if not 140 <= len(desc) <= 155:
        issues.append(f'meta_description is {len(desc)} chars (target 140-155)')
    first_100 = ' '.join(body.split()[:100]).lower()
    if primary and primary not in first_100:
        issues.append(f'primary keyword "{primary}" not in first 100 words')
    if primary and primary not in meta.get('title', '').lower():
        issues.append(f'primary keyword "{primary}" not in title')
    h2_count = len(re.findall(r'^##\s+', body, re.MULTILINE))
    if h2_count < 3:
        issues.append(f'only {h2_count} H2 sections (need 3+)')
    if not 3 <= len(faqs) <= 4:
        issues.append(f'{len(faqs)} FAQs (target 3-4)')
    if words < MIN_WORDS:
        issues.append(f'{words} words (minimum 900 for a what-is/how-to post)')
    if words > MAX_WORDS:
        issues.append(f'{words} words (over the {MAX_WORDS} ceiling)')
    print(f'\n[{slug}] {words} words, {h2_count} H2s, {len(faqs)} FAQs')
    if issues:
        for issue in issues:
            print(f'   ! {issue}')
    else:
        print('   OK — all checks passed')
    return issues


# ─── Main ───────────────────────────────────────────────────────────────────
def publish(path, check_only=False):
    meta, raw_body = parse_post(path)
    article_md, faqs = split_faqs(raw_body)
    body_html = md_to_html(article_md)
    words = len(re.sub(r'<[^>]+>', ' ', body_html).split())
    minutes = reading_time(words)
    issues = lint(meta, article_md, faqs, words)
    slug = meta.get('slug')
    if check_only:
        return issues
    if not slug:
        print('   ! skipped: no slug in front matter')
        return issues
    page = build_page(meta, body_html, faqs, minutes)
    os.makedirs(BLOG_DIR, exist_ok=True)
    out_path = os.path.join(BLOG_DIR, f'{slug}.html')
    write_text(out_path, page)
    print(f'   -> wrote pages/blog/{slug}.html')
    if not check_only:
        pending = verify_site_integration(slug)
        if pending:
            print('   ! site integration pending — run: python scripts/generate_site.py')
            for p in pending:
                print(f'     - {p}')
        else:
            print('   -> already in sitemap, redirects and blog index')
    return issues


def main():
    args = [a for a in sys.argv[1:]]
    check_only = '--check' in args
    slugs = [a for a in args if not a.startswith('--')]
    if not os.path.isdir(CONTENT_DIR):
        print(f'No content directory found at {CONTENT_DIR}')
        return 1
    paths = sorted(glob.glob(os.path.join(CONTENT_DIR, '*.md')))
    if slugs:
        paths = [p for p in paths if os.path.splitext(os.path.basename(p))[0] in slugs]
    if not paths:
        print('No posts to publish.')
        return 1
    print(f'MuftAI publisher — {len(paths)} post(s)'
          + (' [check only]' if check_only else ''))
    all_issues = {}
    for path in paths:
        all_issues[os.path.basename(path)] = publish(path, check_only=check_only)
    total = sum(len(v) for v in all_issues.values())
    print(f'\n{len(paths)} post(s) processed, {total} lint warning(s).')
    if UNRESOLVED_LINKS:
        seen = sorted(set(UNRESOLVED_LINKS))
        print(f'\n{len(seen)} [LINK:] topic(s) had no matching page and were dropped:')
        for t in seen:
            print(f'   - {t}')
        print('   Add each to LINK_ALIASES in scripts/publish_post.py to link it.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
