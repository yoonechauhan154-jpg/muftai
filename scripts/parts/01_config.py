#!/usr/bin/env python3
"""MuftAI Site Generator v2.0 — Production-grade SEO architecture."""
import json, os, re, html as html_mod
from datetime import datetime, timezone

# ─── Domain ───────────────────────────────────────────────────────────────────
# Keep pages.dev as the primary canonical host, as chosen by the owner.
BASE_URL = 'https://muftai.pages.dev'

SITE_NAME = 'MuftAI'
SITE_AUTHOR = 'MuftAI Editorial Team'
SITE_LANGUAGE = 'en'
HINDI_LANGUAGE = 'hi'
THEME_COLOR = '#0f172a'
OG_IMAGE_PATH = 'images/fable5-og.png'

# ─── E-E-A-T: named author ───────────────────────────────────────────────────
# A directory publishing pricing and free-tier facts needs a human on the page.
# Replace these with the real person before publishing.
AUTHOR_NAME = 'MuftAI Editorial Team'
AUTHOR_SLUG = 'muftai-editorial-team'
AUTHOR_JOB_TITLE = 'AI Tools Research Desk'
AUTHOR_DESCRIPTION = ('MuftAI Editorial Team is the provisional publishing identity. '
'Provider-documented information is labelled separately from hands-on testing; '
'no personal credentials or unperformed tests are claimed.')
AUTHOR_SAMEAS = []

# Organisation social profiles — populate to strengthen entity understanding.
ORG_SAMEAS = []

# ─── Trust / freshness ────────────────────────────────────────────────────────
LAST_VERIFIED = 'September 2026'
CONTACT_EMAIL = 'hello@muftai.com'

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.abspath(os.path.join(BASE_DIR, '..'))
ASSETS_DIR = os.path.join(ROOT_DIR, 'assets')
TOOLS_DIR = os.path.join(ROOT_DIR, 'tools')
PAGES_DIR = os.path.join(ROOT_DIR, 'pages')
BLOG_DIR = os.path.join(PAGES_DIR, 'blog')

# This is the real Phase 3 material revision date. Keep it fixed so a repeat
# build does not change generated freshness text merely because the build ran
# on a different day. It is separate from LAST_VERIFIED: older tool claims
# must not inherit a new provider-verification date automatically.
NOW = datetime(2026, 10, 8, tzinfo=timezone.utc)
ISO_DATE = NOW.strftime('%Y-%m-%dT%H:%M:%S+00:00')
DISPLAY_DATE = NOW.strftime('%B %d, %Y')
UPDATED_MONTH = NOW.strftime('%B %Y')
# Offers must declare how long a stated price is valid; 12 months from now.
NEXT_YEAR = NOW.replace(year=NOW.year + 1).strftime('%Y-%m-%d')
ALL_PAGES = []

# Only pages with a documented material source/content revision receive a
# sitemap lastmod. A generated build date is not evidence that every page was
# substantively reviewed.
SITEMAP_LASTMOD = {
    '': '2026-10-08',
    'pages/about.html': '2026-10-08',
    'author/muftai-editorial-team.html': '2026-10-08',
    'pages/editorial-policy.html': '2026-10-08',
    'pages/ai-content-disclosure.html': '2026-10-08',
    'pages/cookie-policy.html': '2026-10-08',
    'pages/privacy-policy.html': '2026-10-08',
    'cv-builder/index.html': '2026-10-08',
    'cv-builder/resume-tips-hindi.html': '2026-10-08',
    'cv-builder/ats-resume-guide.html': '2026-10-08',
    'cv-builder/templates.html': '2026-10-08',
    'cv-builder/sample-resumes.html': '2026-10-08',
}

# ─── Thin-content policy ──────────────────────────────────────────────────────
# Every tool guide now carries an original, tool-specific long-form body
# (see 06b_expanded_guides.py plus the four modules in scripts/guide_content/).
# The old shared ~190-word skeleton that 23 of these pages used to run is gone,
# which is what removed the "scaled content abuse" pattern.
# A new tool lands noindex automatically until its guide body is written; add
# its slug to INDEXED_GUIDES only once EXPANDED_GUIDES really covers it.
INDEXED_GUIDES = {'kling-ai-guide', 'veo-3-guide', 'chatgpt-guide', 'claude-guide'}

# Non-indexable utility pages. /pages/search renders client-side and has no
# meaningful server HTML. It stays reachable and is still referenced by the
# WebSite SearchAction, which is what drives the Google sitelinks searchbox.
NOINDEX_PATHS = {'pages/search.html', 'pages/feedback.html'}

# Extra social cards for hand-written pages (about, author, CV builder).
CUSTOM_SITE_IMAGES = [
    ('page-about', 'About', 'About MuftAI: how we pick, test and date every AI tool listing.',
     'Our editorial process, verification standard and corrections policy.'),
    (f'author-{AUTHOR_SLUG}', 'Author', f'{AUTHOR_NAME} — {AUTHOR_JOB_TITLE}',
     'Research desk profile and verification method.'),
    ('page-cv-builder', 'Free Tool', 'Free CV Builder — ATS-friendly resume maker',
     'Hindi and English, live preview, PDF export. No signup.'),
]

CATEGORIES = [
    {'slug': 'video-tools', 'name': 'Video Tools', 'emoji': '🎬',
     'description': 'Best free AI video generators and motion tools.',
     'long_desc': 'Compare free AI video generators, motion tools and editors for short-form video, marketing clips and creative projects.'},
    {'slug': 'image-tools', 'name': 'Image Tools', 'emoji': '🎨',
     'description': 'Top AI image generators for creative visuals.',
     'long_desc': 'Compare free AI image generators for concept art, product visuals, social graphics and marketing assets.'},
    {'slug': 'text-tools', 'name': 'Text Tools', 'emoji': '✍️',
     'description': 'Leading AI chatbots and writing assistants.',
     'long_desc': 'Compare AI chatbots and writing assistants for drafting, research, brainstorming and coding help, with access limits clearly labelled.'},
    {'slug': 'audio-tools', 'name': 'Audio Tools', 'emoji': '🎵',
     'description': 'AI audio, voice and music generation tools.',
     'long_desc': 'Compare free AI audio tools for music generation, text-to-speech, voice work and podcast production.'},
    {'slug': 'code-tools', 'name': 'Coding Tools', 'emoji': '💻',
     'description': 'AI programming assistants and code editors.',
     'long_desc': 'Compare AI coding assistants, IDE extensions and cloud editors for writing, debugging and deploying software.'},
    {'slug': 'models-tools', 'name': 'Open Models', 'emoji': '🔓',
     'description': 'Open AI models for local and cloud use.',
     'long_desc': 'Compare open AI models that can run locally or through compatible hosted services for language, image and speech tasks.'},
]

# Days 1–30 reviewed and rewritten in English. The other 21 listings remain
# in their existing mixed-language state until the next content phase.
ENGLISH_PRIORITY_TOOL_SLUGS = {
    'runway', 'capcut', 'veo-3', 'huggingchat', 'replit-ai', 'heygen',
}

def category_tool_text(tool, field):
    """Keep category/homepage summaries English without rewriting unreviewed facts."""
    if tool['slug'] in ENGLISH_PRIORITY_TOOL_SLUGS:
        if field == 'use_case':
            return {
                'runway': 'Short video concept tests', 'capcut': 'Video-editing export checks',
                'veo-3': 'Video-generation eligibility checks', 'huggingchat': 'Model comparisons with tracked costs',
                'replit-ai': 'Small app prototypes', 'heygen': 'Short avatar-presenter scripts',
            }[tool['slug']]
        if field == 'cons':
            return (tool.get('cons') or ['Current limitations require a provider-specific check.'])[0]
        return tool.get(field, '')
    if field == 'tagline':
        return 'See the listing for the current provider source, access conditions and limits.'
    if field == 'free':
        return 'Current free access requires a provider-specific check.'
    if field == 'paid':
        return 'Paid plans and upgrades require a provider-specific check.'
    if field == 'use_case':
        return 'Review the listing and provider terms for the current best-fit use case.'
    if field == 'cons':
        return 'Current limitations remain under review.'
    return tool.get(field, '')
