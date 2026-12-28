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


TOOLS = [
    {'slug': 'kling-ai', 'name': 'Kling AI', 'category': 'video-tools', 'emoji': '🌊',
     'tagline': 'Roz 66 free credits wala AI video studio.',
     'description': 'Kling AI roz ke 66 free credits deta hai, aur wahi credits social clips aur branded videos ke liye kaafi hain. Free plan par bhi 5 second tak ka video mil jaata hai, bas ek limit hai: complex scene credits jaldi kha jaate hain.',
     'official_url': 'https://kling.ai/',
     'features': ['Roz 66 free credits, khud refresh hote hain', 'Achchi motion templates', 'Built-in audio generation', 'Reels aur ads ke liye fast export'],
     'latest': ['Actor-based scene prompts', 'Faster render caching', 'Better lip-sync', 'Updated landscape aur motion presets'],
     'free': 'Roz 66 credits milte hain, standard motion output ke saath.',
     'paid': 'Paid plan par credits zyada milte hain aur production export unlock hota hai.',
     'pros': ['Motion camera quality bahut achchi hai', 'Roz free credits milte hain', 'Text-to-video workflow simple hai', 'Built-in music aur audio'],
     'cons': ['Complex scene credits jaldi kha jaate hain', 'Custom animation tools kam hain', 'Kuch assets ke liye paid plan chahiye', 'Lambi video ke liye paid plan lagega'],
     'use_cases': ['Social media reels', 'Quick marketing clips', 'Product intro', 'AI-generated ads'],
     'not_use_cases': ['Feature film production', 'Advanced 3D animation', 'High-end VFX pipeline', 'Raw cinematic grading'],
     'steps': ['kling.ai kholein aur sign in kijiye', 'Video style chuniye', 'Apna scene prompt likhiye', 'Preview dekhein aur export kijiye'],
     'prompts': ['Neon cyberpunk style mein product launch teaser banao.', 'Ek friendly brand ambassador naya app samjha raha hai.', 'Upbeat audio ke saath travel motion scene banao.'],
     'tips': ['Scene ka clear description likhiye', 'Motion ke liye emotion words ka istemaal kijiye', 'Chhoti clip chuniye taaki credits bachayein', 'Final export se pehle preview dekhein'],
     'mistakes': ['Bahut lamba prompt likhna', 'Vague adjectives par bharosa karna', 'Audio preview skip karna', 'Film-level realism ki umeed karna'],
     'troubleshooting': ['Render atak jaye toh refresh kijiye', 'Scene simple karke fast preview lijiye', 'Export se pehle credit balance dekhein', 'Upload fail ho toh doosra browser try kijiye'],
     'related_tools': ['veo-3', 'runway', 'heygen', 'capcut'],
     'faq': [('Kling AI roz kitne free credits deta hai?', 'Kling AI roz 66 free credits deta hai, jo khud refresh ho jaate hain. Ek high-quality scene 20 se 30 credits le sakta hai, isliye asli output 2 se 3 clips hoti hai.'),
             ('Kya main Kling AI se commercial project bana sakta hoon?', 'Haan, par publish karne se pehle apne plan level ki license terms zaroor check kijiye.')]},
    {'slug': 'veo-3', 'name': 'Google Veo 3', 'category': 'video-tools', 'emoji': '🎬',
     'tagline': 'Google ka premium video AI engine, quality bhi reliable.',
     'description': 'Veo 3 Google AI Studio ke andar chalta hai, jahan realism aur speed ka bahut achha balance milta hai, isliye polished short videos ke liye ideal hai. Free access Google AI Studio ke free tier mein milta hai, jahan credits limited rehte hain.',
     'official_url': 'https://aistudio.google.com/',
     'features': ['Google-grade visual quality', 'Bharosemand studio environment', 'Fast iterative preview', 'Smart scene composition'],
     'latest': ['Scene lighting par behtar control', 'Voiceover sync behtar hua', 'AI-assisted camera moves', 'Google account se direct access'],
      'free': 'Google AI Studio ke free tier ke saath access milta hai, credits limited rehte hain.',
      'paid': 'Paid Studio plans higher resolution aur zyada render minutes unlock karte hain.',
     'pros': ['Top quality output', 'Color aur detail strong', 'Google ki trusted infrastructure', 'Marketing videos ke liye achha'],
     'cons': ['Credit ki limit tight ho sakti hai', 'Google sign in zaroori hai', 'Unlimited free tier nahi hai', 'Advanced features ke liye paid plan chahiye'],
     'use_cases': ['Product explainer videos', 'Brand story videos', 'Social ads', 'Tutorial intros'],
     'not_use_cases': ['Personal hobby videos', 'Sirf non-commercial experiment', 'Bina planning ke last-minute edits', 'Bahut lambe films'],
     'steps': ['aistudio.google.com kholein', 'Google se sign in kijiye', 'Video options mein se Veo 3 chuniye', 'Apna video prompt likhiye aur render kijiye'],
     'prompts': ['Create a modern startup launch scene with bold text overlays.', 'Generate a calm guided meditation video in nature.', 'Show a dynamic product reveal with energetic motion.'],
     'tips': ['Prompt mein action verbs ka istemaal kijiye', 'Prompt ko specific aur concise rakhiye', 'Pehle ek chhoti scene se test kijiye', 'Fast login ke liye Google account tools ka istemaal kijiye'],
     'mistakes': ['Prompt mein bahut saari ideas ek saath daal dena', 'Preview step skip karna', 'Exact product placement ki umeed karna', 'Voice direction unclear rakhna'],
     'troubleshooting': ['Render fail ho toh chhota prompt try kijiye', 'Google Studio ka browser cache clear kijiye', 'Upload atke toh network switch kijiye', 'Credits na dikhein toh sign out karke dobara sign in kijiye'],
     'related_tools': ['kling-ai', 'runway', 'heygen', 'capcut'],
     'faq': [('Is Google Veo 3 free to use?', 'Haan, Veo 3 Google AI Studio ke free tier mein limited credits ke saath accessible hai.'),
             ('What makes Veo 3 different from other video AI tools?', 'Veo 3 Google ki infrastructure ka istemaal karta hai, isliye realism high rehta hai aur rendering bhi fast hoti hai.')]},
    {'slug': 'runway', 'name': 'Runway', 'category': 'video-tools', 'emoji': '🚀',
     'tagline': 'Creators ke liye pro video studio, AI tools ke saath.',
     'description': 'Runway creators ko ek AI-assisted editing suite deta hai, jismein motion, green-screen replacement aur real-time generation shamil hai. Free plan par 125 one-time credits milte hain, jo roz refresh nahi hote, aur Standard plan $15/month mein 625 credits deta hai.',
     'official_url': 'https://runwayml.com/',
     'features': ['Gen-4 text-to-video', 'AI background removal', 'Scene editing', 'Cloud export pipeline'],
     'latest': ['Gen-4 ki quality behtar hui', 'Customization controls zyada', 'Credit refresh jaldi', 'Naye collaboration features'],
      'free': 'Free plan mein 125 one-time credits milte hain, daily refill nahi hota. Standard $15/month mein 625 credits deta hai.',
      'paid': 'Standard $15, Pro $35, Unlimited $95 per month (annual billing).',
     'pros': ['Powerful editing environment', 'Creator workflows ke liye achha', 'Model updates aate rehte hain', 'Team projects ke saath integration'],
     'cons': ['Free credits one-time hain, daily nahi', 'Naye users ko seekhne mein time lagta hai', 'Runway account banana zaroori hai', 'Kuch features sirf paid plan mein khulte hain'],
     'use_cases': ['Content creation', 'Video editing', 'Social ads', 'Scene compositing'],
     'not_use_cases': ['One-off casual clips', 'Heavy VFX pipelines', 'Offline production', 'High-frame-rate cinema work'],
     'steps': ['runwayml.com par jaiye', 'Free account banaiye', 'Gen-4 ya koi creative tool kholein', 'Prompt daaliye aur render kijiye'],
     'prompts': ['Create an urban cyberpunk trailer with neon titles.', 'Generate a product demo with slick motion visuals.', 'Design a short brand story sequence with upbeat music.'],
     'tips': ['Refinements ke liye timeline ka istemaal kijiye', 'AI tools ko manual edits ke saath milaiye', 'Aspect ratio shuru mein hi chun lijiye', 'Repeat workflows ke liye presets save kijiye'],
     'mistakes': ['Sirf default asset settings par bharosa karna', 'Export format options ignore karna', 'Preview stage skip karna', 'Bahut broad prompts likh dena'],
     'troubleshooting': ['Render se pehle credit balance check kijiye', 'Processing slow ho toh lower resolution par jaiye', 'Editor freeze ho toh project reload kijiye', 'Account issue mein Runway support se baat kijiye'],
     'related_tools': ['kling-ai', 'veo-3', 'heygen', 'capcut'],
     'faq': [('Does Runway offer a free plan?', 'Haan, Runway mein free plan hai jismein limited credits aur basic editing tools milte hain, magar credits sirf 125 one-time milte hain, roz ka refill nahi hota.'),
             ('What is Runway Gen-4?', 'Gen-4 Runway ka latest text-to-video AI model hai, jismein quality aur controls dono behtar hain.')]},
    {'slug': 'heygen', 'name': 'HeyGen', 'category': 'video-tools', 'emoji': '🗣️',
     'tagline': 'AI avatars aur voice synthesis wale presenter videos.',
     'description': 'HeyGen AI presenters aur voice-enabled avatars par khaas hai, jo quick speaking videos aur product explainers banate hain. Free plan par mahine mein 3 videos milti hain, 1 minute max, 720p, watermark aur 1 custom avatar ke saath milte hain.',
     'official_url': 'https://www.heygen.com/',
     'features': ['AI video avatars', 'Voice cloning support', '175+ languages', 'Script-based generation'],
     'latest': ['Naye voice quality updates', 'Avatar renders ab jaldi', 'Presentation templates zyada', 'Language coverage behtar hui'],
      'free': 'Free plan: mahine mein 3 videos, 1 minute max, 720p, watermark aur 1 custom avatar ke saath.',
      'paid': 'Creator $29/month (600 credits, 1080p, bina watermark). Pro $49 mein 4K aur 1,000 credits add hote hain.',
     'pros': ['Presenter videos ke liye bahut achha', 'Script-based workflow easy', 'Bahut saari languages support karta hai', 'Corporate content ke liye sahi'],
     'cons': ['Free exports par watermark aata hai', 'Free tier par customization limited', 'Cinematic scenes ke liye ideal nahi', 'Voice cloning ke liye paid plan chahiye'],
     'use_cases': ['Training videos', 'Explainer content', 'Product demos', 'Remote presentations'],
     'not_use_cases': ['High-end film content', 'Complex animation needs', 'Offline video editing', 'Music video production'],
     'steps': ['heygen.com visit kijiye', 'Free account banaiye', 'Avatar aur voice chuniye', 'Apna script daaliye aur render kijiye'],
     'prompts': ['Create a professional product demo in English.', 'Generate a friendly brand message in Hindi.', 'Produce a quick FAQ video with a talking avatar.'],
     'tips': ['Script chhota aur clear rakhiye', 'Ek stable avatar style chuniye', 'Apne message ke hisaab se audio tone adjust kijiye', 'Subtitles ko review karke accuracy check kijiye'],
     'mistakes': ['Lamba verbatim script use karna', 'Har language mein exact lip-sync ki umeed karna', 'Audio preview skip karna', 'Bahut dramatic avatar voice chun lena'],
     'troubleshooting': ['Render fail ho toh script chhota kijiye', 'Avatar preview ke liye browser switch kijiye', 'Export se pehle page refresh kijiye', 'Audio theek na lage toh doosri voice try kijiye'],
     'related_tools': ['runway', 'capcut', 'kling-ai', 'veo-3'],
     'faq': [('How many languages does HeyGen support?', 'HeyGen paid plans par 175 se zyada languages aur dialects support karta hai. Free plan mein 30+ languages milte hain.'),
             ('Can I clone my own voice on HeyGen?', 'Haan, voice cloning available hai, par uske liye paid plan chahiye. Free mein sirf 1 custom video avatar milta hai.')]},
    {'slug': 'capcut', 'name': 'CapCut', 'category': 'video-tools', 'emoji': '✂️',
     'tagline': 'Free AI video editor, creative tools aur templates ke saath.',
     'description': 'CapCut mein ek robust free editor hai, saath mein AI effects, motion templates aur export-ready video features bhi milte hain. Editor free hai, par har export par watermark aata hai aur AI features paid-only hain.',
     'official_url': 'https://www.capcut.com/',
     'features': ['AI video effects', 'Auto captions', 'Free editing tools', 'Social media ke templates'],
     'latest': ['Naye desktop editor updates', 'Mobile export quality behtar', 'Fresh template collections', 'Project rendering jaldi'],
      'free': 'Free editor hai, magar har export par watermark aata hai aur AI features sirf paid plan mein hain.',
      'paid': 'Standard lagbhag $10/month mein watermark-free 1080p deta hai. Pro lagbhag $20/month mein 4K aur 1,200 AI points add karta hai.',
     'pros': ['Free plan par strong feature set', 'Mobile aur desktop dono access', 'Templates bahut achhe', 'Desktop par watermark nahi aata'],
     'cons': ['Free exports par watermark aata hai', 'AI features ke liye paid plan chahiye', 'Kuch desktop features ke liye app install chahiye', 'Advanced studio controls nahi hain'],
     'use_cases': ['Social shorts', 'TikTok videos', 'Quick edits', 'Storytelling clips'],
     'not_use_cases': ['Professional film editing', 'Complex multi-camera shoots', 'Offline studio workflows', 'Feature-length films'],
     'steps': ['capcut.com par jaiye', 'Desktop ya mobile app download kijiye', 'Clips import kijiye', 'AI tools se edit karke export kijiye'],
     'prompts': ['Create an Instagram reel with dynamic captions.', 'Edit a travel video with quick pace and music.', 'Apply auto-subtitles to a tutorial clip.'],
     'tips': ['Accessibility ke liye auto-caption feature ka istemaal kijiye', 'Style se matching template chuniye', 'Effects add karne se pehle clips trim kijiye', 'Project versions baar-baar save kijiye'],
     'mistakes': ['Ek saath bahut saare effects add karna', 'Output resolution set karna bhool jana', 'Low-quality source files use karna', 'Audio balance par dhyan na dena'],
     'troubleshooting': ['Export atke toh app restart kijiye', 'Latest fixes ke liye desktop app update kijiye', 'Slow ho toh chhota project size use kijiye', 'Editor freeze ho toh cache clear kijiye'],
     'related_tools': ['runway', 'heygen', 'kling-ai', 'veo-3'],
     'faq': [('Is CapCut completely free?', 'Editor free hai, par free plan har export par watermark lagata hai aur AI features subscription ke peeche band hain. Watermark-free 1080p lagbhag $10/month se shuru hota hai.'),
             ('Does CapCut add a watermark?', 'Free plan par haan. Watermark hatane ke liye Standard (lagbhag $10/month) ya usse upar ka plan chahiye.')]},


    {'slug': 'leonardo-ai', 'name': 'Leonardo AI', 'category': 'image-tools', 'emoji': '🎨',
     'tagline': 'Roz 150 free tokens wala AI image studio.',
     'description': 'Leonardo AI roz 150 free tokens deta hai, lekin har generated image PUBLIC rehti hai. Free plan par private mode bilkul nahi hai, aur generation token-based hoti hai, isliye token count limited hi rehta hai.',
     'official_url': 'https://leonardo.ai/',
     'features': ['Roz ke 150 free tokens', 'AI Canvas se editing', 'Upscaling aur variation tools', 'Ek hi jagah kai image models'],
     'latest': ['Naye canvas tools', '4K upscaling tez hui', 'Style presets badhe', 'Text rendering behtar hui'],
      'free': 'Roz 150 tokens milte hain, aur har image public hi rehti hai. Free plan par private mode nahi hai.',
      'paid': 'Apprentice $12, Artisan $30, Maestro $60 per month, private generations aur relaxed limits ke saath.',
     'pros': ['Image quality bahut achchi hai', 'AI Canvas bahut flexible hai', 'Commercial license strong hai', 'Variations jaldi ban jaate hain'],
     'cons': ['Token count limited hai', 'Free images PUBLIC hoti hain', 'Premium models zyada tokens khaate hain', 'Interface mein options bahut zyada hain'],
     'use_cases': ['Concept art', 'Product visuals', 'Social media graphics', 'Marketing images'],
     'not_use_cases': ['Raw photography ki jagah lena', 'Bina tuning ke niche illustration styles', 'Paid plan ke bina bade batch ki rendering', 'Offline use'],
     'steps': ['leonardo.ai kholein', 'Free account banaiye', 'Apna image prompt likhiye', 'Generate karke refine kijiye aur export kijiye'],
     'prompts': ['Create a futuristic city skyline at sunset.', 'Generate a product mockup for a fitness app.', 'Design a luxury travel poster in cinematic style.'],
     'tips': ['Better results ke liye reference images use kijiye', 'Chhote aur saaf prompt se shuru kijiye', 'Comparison ke liye multiple models try kijiye', 'Final tweaks Canvas editor mein kar dijiye'],
     'mistakes': ['Ek hi prompt mein bahut zyada text dena', 'Negative prompt skip karna', 'Fantasy scene se photo realism ki umeed karna', 'Low-resolution prompts use karna'],
     'troubleshooting': ['Style theek na lage toh doosra model try kijiye', 'Jaldi result ke liye prompt complexity kam kijiye', 'Generation atke toh page refresh kijiye', 'Banane se pehle token balance check kijiye'],
     'related_tools': ['bing-image-creator', 'playground-ai', 'adobe-firefly', 'stable-diffusion'],
     'faq': [('How many free tokens does Leonardo AI give?', 'Leonardo AI roz ke 150 free tokens deta hai, jo khud refresh ho jaate hain. Image generate karte waqt tokens katte hain, isliye ek din mein limited hi images banti hain.'),
             ('Can I use Leonardo AI images commercially?', 'Haan, Leonardo AI generated images par commercial license deta hai. Bas yaad rakhiye ki free plan par images PUBLIC dikhti hain.')]},
    {'slug': 'bing-image-creator', 'name': 'Bing Image Creator', 'category': 'image-tools', 'emoji': '🖼️',
     'tagline': 'DALL-E 3 powered creator, browser se hi free.',
     'description': 'Bing Image Creator par standard speed par images ki koi limit nahi hai, lekin boosts WEEKLY hain, daily nahi, aur max size 1024x1024 hi rehta hai. Microsoft ka DALL-E 3 system browser mein hi kaam karta hai, toh koi app install karne ki zaroorat nahi.',
     'official_url': 'https://bing.com/create',
     'features': ['DALL-E 3 ki image quality', 'Web par hi tez creation', 'Chat se prompt help', 'Microsoft account se access'],
     'latest': ['Naye image boost options', 'Better prompt recommendations', 'Image download tez hua', 'Composition quality behtar hui'],
      'free': 'Standard speed par generations unlimited. Boosts weekly hain, daily nahi, aur 1024x1024 tak hi cap hain.',
      'paid': 'Enhanced access Microsoft 365 plans ke through lagbhag $9.99/month se shuru hota hai.',
     'pros': ['Microsoft ka trusted platform', 'Output ki quality achchi hai', 'Chat se prompt assistance milti hai', 'Workflow simple hai'],
     'cons': ['Boosts weekly hain, daily nahi', 'Resolution 1024x1024 par hi cap hai', 'Microsoft sign-in zaroori hai', 'Koi advanced canvas editor nahi'],
     'use_cases': ['Ad mockups', 'Blog visuals', 'Marketing ideas', 'Social media posts'],
     'not_use_cases': ['Professional design pipelines', 'Complex multi-image composites', 'Offline creation', 'Bade batch ki production'],
     'steps': ['bing.com/create kholein', 'Microsoft account se sign in kijiye', 'Detailed prompt type kijiye', 'Image generate karke download kijiye'],
     'prompts': ['Create a modern product showcase with minimalist style.', 'Generate a scenic travel poster with warm colors.', 'Design a friendly mascot character for a startup.'],
     'tips': ['Style aur mood ke baare mein specific likhiye', 'Prompt ideas ke liye chat assistant use kijiye', 'Jo highest resolution mile wahi download kijiye', 'Concept behtar karne ke liye variations try kijiye'],
     'mistakes': ['Generic prompts use karna', 'Exact brand-specific icons ki umeed karna', 'Aspect ratio settings ignore karna', 'Prompt assistant skip karna'],
     'troubleshooting': ['Loading par atke toh sign out karke dobara sign in kijiye', 'Generation slow ho toh refresh kijiye', 'Limit khatam ho toh doosra Microsoft account try kijiye', 'Download fail ho toh browser permissions check kijiye'],
     'related_tools': ['leonardo-ai', 'playground-ai', 'adobe-firefly', 'stable-diffusion'],
     'faq': [('What AI model powers Bing Image Creator?', 'Bing Image Creator OpenAI ke DALL-E 3 model par chalta hai.'),
             ('How many free images can I create?', 'Standard speed par generations UNLIMITED hain. Boosts fast lane hain, aur woh daily nahi balki WEEKLY milte hain. Har prompt par chaar variations milte hain, aur size 1024x1024 tak hi cap hai.')]},
    {'slug': 'stable-diffusion', 'name': 'Stable Diffusion', 'category': 'image-tools', 'emoji': '🌈',
     'tagline': 'Open-source image generation, unlimited free web apps.',
     'description': 'Stable Diffusion open-source model hai, isliye community web apps par generation UNLIMITED aur free rehti hai. Koi mandatory account sign-in nahi chahiye, aur prompt controls bahut flexible hain, lekin har interface ka output quality alag ho sakta hai.',
     'official_url': 'https://stablediffusionweb.com/',
     'features': ['Web par unlimited free generation', 'Prompt-driven controls', 'Negative prompt support', 'Koi mandatory account sign-in nahi'],
     'latest': ['Naye UI improvements', 'Model load time tez hua', 'Quality presets behtar hue', 'Prompt suggestions behtar hui'],
      'free': 'Free community web apps par generation unlimited.',
      'paid': 'Advanced models aur tez queues ke liye paid access chahiye pad sakta hai.',
     'pros': ['Unlimited free access', 'Open-source base', 'Community support strong hai', 'Prompt settings flexible hain'],
     'cons': ['Quality interface par depend karti hai', 'Koi official standard web app nahi', 'Manual tuning ki zaroorat pad sakti hai', 'Har host par output consistent nahi hota'],
     'use_cases': ['Concept art', 'Idea sketches', 'Image exploration', 'Creative experiments'],
     'not_use_cases': ['License ke bina official brand assets', 'Verification ke bina non-commercial art', 'High-speed production pipelines', 'Setup ke bina offline use'],
     'steps': ['stablediffusionweb.com kholein', 'Detailed prompt likhiye', 'Quality settings chuniye', 'Image banaiye aur save kijiye'],
     'prompts': ['Generate a futuristic city scene at dusk.', 'Create an editorial cover with bold typography.', 'Design a fantasy portrait with cinematic lighting.'],
     'tips': ['Unwanted details hatane ke liye negative prompts use kijiye', 'Seed values ke saath experiment kijiye', 'Simple concept se shuru kijiye', 'Style ke liye community presets use kijiye'],
     'mistakes': ['Ek saath bahut zyada changes karna', 'Quality ya CFG settings ignore karna', 'Vague prompts use karna', 'Turant production-ready results ki umeed karna'],
     'troubleshooting': ['Site respond na kare toh reload kijiye', 'Jaldi generation ke liye chhote dimensions lijiye', 'Server busy hai ya nahi check kijiye', 'Ek host down ho toh doosra web host use kijiye'],
     'related_tools': ['leonardo-ai', 'adobe-firefly', 'playground-ai', 'bing-image-creator'],
     'faq': [('Is Stable Diffusion free?', 'Haan, Stable Diffusion open-source hai aur community web apps par ise free use kiya ja sakta hai.'),
             ('Do I need a GPU to run Stable Diffusion?', 'Local use ke liye haan, GPU chahiye. Lekin kai free web interfaces ise cloud GPUs par aapke liye chala dete hain.')]},
    {'slug': 'playground-ai', 'name': 'Playground AI', 'category': 'image-tools', 'emoji': '🎮',
     'tagline': 'Har 3 ghante par 10 free images, watermark ke bina.',
     'description': 'Playground AI free plan par har 3 ghante mein 10 images deta hai, bina watermark ke, plus roz 2 downloads. Yahan "1000 images a month" wala claim galat hai; asli free limit har 3 ghante ki hai, aur generation credits par chalti hai.',
     'official_url': 'https://playgroundai.com/',
     'features': ['Free credits ke saath generation', 'Canvas editor', 'Kai image models', 'Commercial use friendly'],
     'latest': ['Free credit ke zyada options', 'Editing controls behtar hue', 'Prompt interface behtar hua', 'Export workflows teze hue'],
      'free': 'Har 3 hours par 10 images, bina watermark ke, plus roz 2 downloads.',
      'paid': 'Pro lagbhag $12/month se shuru hota hai aur download cap hata deta hai.',
     'pros': ['Free generation kaafi milti hai', 'Canvas features editable hain', 'License terms saaf hain', 'UI easy to use hai'],
     'cons': ['Credit-based system hai', 'Kuch premium models extra lete hain', 'Poori tarah offline nahi hai', 'Free plan mein bhi limits hain'],
     'use_cases': ['Marketing visuals', 'Illustration drafts', 'Ad creative', 'Brand mockups'],
     'not_use_cases': ['Monthly cap se aage mass production', 'Offline workflows', 'Fully custom model training', 'Bina review kiye professional print images'],
     'steps': ['playgroundai.com kholein', 'Free credits ke liye sign in kijiye', 'Model aur style chuniye', 'Image generate karke edit kijiye'],
     'prompts': ['Create a polished product landing page hero image.', 'Generate a fantasy environment with soft lighting.', 'Design a brand illustration with modern gradients.'],
     'tips': ['Generate karne ke baad canvas editor use kijiye', 'Pasand aaye prompts save kar liye', 'Render se pehle sahi aspect ratio chuniye', 'Style compare karne ke liye multiple drafts banaiye'],
     'mistakes': ['Saare credits ek hi image par kharch karna', 'Commercial license terms ignore karna', 'Sirf default prompts use karna', 'Canvas touch-up skip karna'],
     'troubleshooting': ['Quality gire toh doosra model try kijiye', 'Editor slow ho toh cache clear kijiye', 'Generation atke toh image size kam kijiye', 'Export rights ke liye terms check kijiye'],
     'related_tools': ['leonardo-ai', 'adobe-firefly', 'bing-image-creator', 'stable-diffusion'],
     'faq': [('How many free images does Playground AI offer?', 'Playground AI free plan par har 3 ghante mein 10 images deta hai, bina watermark ke, aur roz 2 downloads. Jo "1000 a month" figure aapka dobara suna hai woh galat hai.'),
             ('Can I use Playground AI images for commercial work?', 'Haan, Playground AI generated images par commercial license deta hai. Credits aur downloads ki limits phir bhi rahti hain.')]},
    {'slug': 'adobe-firefly', 'name': 'Adobe Firefly', 'category': 'image-tools', 'emoji': '🔥',
     'tagline': 'Adobe ka commercial-safe image generator.',
     'description': 'Adobe Firefly ka free plan image generation ke liye har mahine chhota credit allowance deta hai — jo exact number Adobe pricing page par confirm nahi kar paye, isliye apne account mein check kijiye. Commercial-safe output, Generative Fill aur Adobe Creative Cloud ke saath integration hi iski asli taaqat hai; credits limited hone ki wajah se bulk images par yeh sabse tez workflow nahi hai.',
     'official_url': 'https://firefly.adobe.com/',
     'features': ['Commercial-safe outputs', 'Generative Fill', 'Text to image creation', 'Adobe apps se integration'],
     'latest': ['Style filters zyada hue', 'Render time tez hua', 'Naye vector generation tools', 'Templates badhe'],
      'free': 'Standard generation ke liye har mahine chhota free credit allowance — exact figure apne account mein check kijiye.',
      'paid': 'Paid plans higher limits aur advanced features dete hain.',
     'pros': ['Adobe ka trusted license', 'Brands ke liye output quality achchi', 'Interface easy to use hai', 'Marketing assets ke liye theek'],
     'cons': ['Free credits limited hain', 'Sign-in zaroori hai', 'Bulk images ke liye sabse tez workflow nahi', 'Advanced features ke liye paid plan chahiye'],
     'use_cases': ['Marketing visuals', 'Product mockups', 'Brand campaigns', 'Creative advertising'],
     'not_use_cases': ['Free mein bade batch ki generation', 'Highly experimental art styles', 'Offline use', 'License ki clarity na ho wale non-commercial projects'],
     'steps': ['firefly.adobe.com kholein', 'Adobe ID se sign in kijiye', 'Text-to-image ya generative fill chuniye', 'Image banaiye aur save kijiye'],
     'prompts': ['Create a clean product hero image with soft lighting.', 'Generate a modern brand artwork with luxury style.', 'Produce a colorful event poster with bold typography.'],
     'tips': ['Style ke liye descriptive adjectives use kijiye', 'Sahi aspect ratio shuru mein hi chun lijiye', 'Adobe ke commercial-safe templates use kijiye', 'Export se pehle usage rights check kijiye'],
     'mistakes': ['Bahut zyada adverbs use karna', 'Unlimited free credits ki umeed karna', 'Logo aur asset checks skip karna', 'Bina edit kiye sab output ko final maan lena'],
     'troubleshooting': ['Generation ruke toh credit balance check kijiye', 'Editor atke toh reload kijiye', 'Results narrow karne ke liye simple prompt use kijiye', 'File export fail ho toh doosra browser try kijiye'],
     'related_tools': ['leonardo-ai', 'bing-image-creator', 'playground-ai', 'stable-diffusion'],
     'faq': [('Is Adobe Firefly free?', 'Haan, free plan par chhota monthly credit allowance milta hai. Hum ise September 2026 mein Adobe pricing page par verify nahi kar paye, isliye current figure apne account mein check kijiye.'),
             ('Are Firefly images safe for commercial use?', 'Haan, Adobe Firefly ko commercial-safe output banane ke liye banaya gaya hai, toh brand work ke liye license saaf rehta hai.')]},


    {'slug': 'chatgpt', 'name': 'ChatGPT', 'category': 'text-tools', 'emoji': '💬',
     'tagline': 'Sabse popular AI chatbot, writing aur coding ke liye.',
     'description': 'ChatGPT writing, coding help, research aur creative kaam ke liye ek leading conversational AI hai. Free plan par GPT-5.6 Luna par unlimited text chat milta hai aur 27K context window hai, bas ek limit hai: uploads, images, voice, deep research aur memory limited rehte hain.',
     'official_url': 'https://chat.openai.com/',
     'features': ['GPT-5.6 Luna par unlimited text chat', 'Free plan par limited tool messages', 'Web search aur file uploads', 'Code generation'],
     'latest': ['Plus aur Pro par GPT-6 reasoning models', 'Har plan par Codex access zyada mila', 'Plus par Projects aur custom GPTs', 'Paid tiers par response times jaldi'],
      'free': 'Free plan: GPT-5.6 Luna par unlimited text chats, 27K context. Uploads, images, voice, deep research aur memory limited rehte hain.',
      'paid': 'Go, Plus aur Pro. Plus mein GPT-6 reasoning models, zyada tool messages, bada context (54K) aur Pro par 128K tak milta hai.',
     'pros': ['Roz ke kaam ke liye unlimited text chat', 'Overall intelligence bahut strong', 'Community resources bade hain', 'Free plan ke liye card ki zaroorat nahi'],
     'cons': ['Free par tool use capped hai', 'Free plan chhote model par chalta hai', 'Niche topics par hallucinate kar sakta hai', 'Kuch privacy concerns hain'],
     'use_cases': ['Draft likhna', 'Padhai mein madad', 'Coding sawaal', 'Quick brainstorming'],
     'not_use_cases': ['Expert review bina medical diagnosis', 'Counsel bina legal advice', 'Sensitive personal data share karna', 'Highly confidential workflows'],
     'steps': ['chat.openai.com kholein', 'Sign up kijiye ya log in kijiye', 'Conversation shuru kijiye', 'Templates aur examples ka istemaal kijiye'],
     'prompts': ['Help me write an email introducing our product launch.', 'Explain blockchain in simple terms.', 'Generate a Python function to sort data by date.'],
     'tips': ['Desired tone ke baare mein saaf batayiye', 'Behtar jawab ke liye role dijiye', 'Step-by-step explanation maangiye', 'Follow-up requests se output refine kijiye'],
     'mistakes': ['Bahut broad instructions dena', 'Facts verify na karna', 'Har output ko perfect samajh lena', 'Available templates ignore karna'],
     'troubleshooting': ['Chat freeze ho toh refresh kijiye', 'Editor slow ho toh browser switch kijiye', 'Fresh context ke liye naya chat kholein', 'Outage ke liye OpenAI status dekhein'],
     'related_tools': ['claude', 'gemini', 'perplexity', 'huggingchat'],
     'faq': [('Is ChatGPT free?', 'Haan. Free plan par GPT-5.6 Luna par unlimited text chats milte hain, 27K context window ke saath, aur card ki zaroorat nahi padti. Uploads, image generation, voice, deep research aur memory Free par limited rehte hain.'),
             ('Can ChatGPT write code?', 'Haan, ChatGPT bahut saari programming languages mein code generate, debug aur explain kar sakta hai.')]},
    {'slug': 'claude', 'name': 'Claude AI', 'category': 'text-tools', 'emoji': '🤖',
     'tagline': 'Lambe documents aur long-form workflows ke liye bana AI.',
     'description': 'Claude gehri samajh, lambi writing aur strong memory handling wale business workflows ke liye bana hai. Free plan roz ke sawaalon ke liye kaafi hai aur limits rolling five-hour window par reset hoti hain, koi fixed daily message count nahi.',
     'official_url': 'https://claude.ai/',
     'features': ['Documents ke liye long context', 'PDF aur document uploads', 'Projects aur chats', 'Paid plans par Claude Code'],
     'latest': ['Har paid plan mein Claude Code included', 'Pro aur Max 5x tiers', 'Rolling five-hour usage windows', 'Paid plans par usage credits'],
      'free': 'Free plan roz ke sawaalon ke liye kaafi hai. Limits rolling five-hour window par reset hoti hain, koi fixed daily message count nahi.',
      'paid': 'Pro $20/month (monthly billing) se $100/yearly tak. Max har session mein Pro ka 5x ya 20x usage add karta hai.',
     'pros': ['Lambe documents ka strong handling', 'Lambe text mein accha reasoning', 'Web, desktop aur Code ke liye ek hi pool', 'Shuru karne ke liye card nahi chahiye'],
     'cons': ['Free tier par usage limits hain', 'Chhote tasks mein kuch chat models se slower', 'Kabhi-kabhi doosre tools se kam creative', 'Best features ke liye login zaroori'],
     'use_cases': ['Reports aur briefs', 'Lambe email drafts', 'Business planning', 'Research summaries'],
     'not_use_cases': ['Sirf short chat replies', 'Casual small talk', 'Offline use', 'Sirf highly creative visual prompts'],
     'steps': ['claude.ai par jaiye', 'Free account banaiye', 'Documents upload kijiye ya chat shuru kijiye', 'Assistant se long-form kaam karwayiye'],
     'prompts': ['Summarize this 10-page report into a one-page brief.', 'Create a polished investor pitch deck outline.', 'Rewrite this email to sound more professional.'],
     'tips': ['Behtar context ke liye source documents upload kijiye', 'Complex tasks ke liye Plan tool ka istemaal kijiye', 'Facts chahiye toh Claude se sources cite karwaaiye', 'Lambe requests ko sections mein baant dijiye'],
     'mistakes': ['Bahut zyada unstructured text paste karna', 'Niche legal advice ke liye Claude par bharosa karna', 'Output formatting ignore karna', 'Band karne se pehle kaam save na karna'],
     'troubleshooting': ['Page atke toh workspace reload kijiye', 'Bade documents ko chhote uploads mein baant kijiye', 'Login issue mein browser storage clear kijiye', 'PDF import mein dikkat aaye toh doosra browser try kijiye'],
     'related_tools': ['chatgpt', 'gemini', 'perplexity', 'huggingchat'],
     'faq': [('Is Claude AI free?', 'Haan. Claude ka Free plan roz ke sawaalon ke liye hai. Har plan par usage rolling five-hour window par reset hota hai, aur paid plans par uske upar weekly caps bhi lagte hain, isliye koi fixed daily message number nahi hai.'),
             ('Can Claude handle long documents?', 'Haan, Claude 100K+ token context support karta hai, isliye lambe documents ke liye bahut achha hai.')]},
    {'slug': 'gemini', 'name': 'Google Gemini', 'category': 'text-tools', 'emoji': '✨',
     'tagline': 'Real-world knowledge wala Google AI assistant.',
     'description': 'Gemini search, chat aur document tools ko Google knowledge graph aur multimodal abilities ke saath jodta hai. Koi bhi paid plan na ho tab bhi yeh chalta hai, jahan "standard limits" har 5 ghante mein refresh hoti hain jab tak weekly cap nahi aa jaata.',
     'official_url': 'https://gemini.google.com/',
     'features': ['Unlimited conversation access', 'Search-aware jawab', 'Image understanding', 'Google integration'],
     'latest': ['Conversational memory behtar hui', 'Image prompts improved', 'Search-backed replies jaldi', 'Tool integrations zyada'],
      'free': 'Koi bhi plan nahi chahiye, standard limits milte hain. Limits har 5 hours mein refresh hoti hain jab tak weekly cap na aa jaaye.',
      'paid': 'Google AI Plus standard limits ke 2x deta hai, AI Pro 4x, aur AI Ultra AI Pro limits ke 5x ya 20x.',
     'pros': ['Factual knowledge strong hai', 'Google search integrated hai', 'Standard limits ke liye card nahi chahiye', 'Access easy hai'],
     'cons': ['Google login zaroori ho sakta hai', 'Prompts par creative kam ho sakta hai', 'Kabhi-kabhi generic jawab', 'Advanced features ke liye paid tier chahiye'],
     'use_cases': ['Research madad', 'Padhai mein madad', 'Image queries', 'Productivity tasks'],
     'not_use_cases': ['Sirf highly creative poetry', 'Bina caution private data handling', 'Bina internet offline use', 'Sirf local workflows'],
     'steps': ['gemini.google.com kholein', 'Apne Google account se sign in kijiye', 'Sawaal likhiye ya image upload kijiye', 'Jawab review karke refine kijiye'],
     'prompts': ['Compare the latest AI writing tools for startups.', 'Explain SEO best practices in simple language.', 'Analyze this product landing page screenshot.'],
     'tips': ['Saaf sawaal likhiye', 'Tone chahiye toh examples dijiye', 'Behtar depth ke liye follow-up prompts try kijiye', 'Gemini se outlines ya summaries banane ko kahiye'],
     'mistakes': ['Bahut vague hona', 'Tone ya format na batana', 'Samajh lena ki web facts hamesha current hain', 'Review kiye bina sensitive personal data ke liye istemaal karna'],
     'troubleshooting': ['Page load na ho toh refresh kijiye', 'Access issue mein doosra Google account try kijiye', 'Browser compatibility check kijiye', 'Desktop block ho toh mobile app use kijiye'],
     'related_tools': ['chatgpt', 'claude', 'perplexity', 'huggingchat'],
     'faq': [('Is Google Gemini free?', 'Haan, Gemini bina kisi paid plan ke kaam karta hai. Google is tier ko "standard limits" kehta hai, aur aapki allowance har 5 ghante mein refresh hoti hai jab tak weekly cap na ho. Paid Google AI plans ise multiply karte hain: Plus 2x, Pro 4x, Ultra 5x ya 20x Pro.'),
             ('Can Gemini understand images?', 'Haan, Gemini multimodal inputs support karta hai, jismein image understanding bhi shamil hai.')]},
    {'slug': 'perplexity', 'name': 'Perplexity', 'category': 'text-tools', 'emoji': '🔍',
     'tagline': 'Asli citations aur tez jawab wala AI search.',
     'description': 'Perplexity.ai search aur chat ko source-backed jawab ke saath jodta hai, jo research, fact-checking aur fast insights ke liye kaam aata hai. Basic use unlimited aur free hai, magar Pro plan par daily searches zyada milte hain.',
     'official_url': 'https://perplexity.ai/',
     'features': ['Real-time search answers', 'Citation-backed responses', 'Follow-up questions', 'Simple chat interface'],
     'latest': ['Citation display behtar hua', 'Search results jaldi', 'Naya browser extension', 'Context handling achhi hui'],
      'free': 'Free search-backed answers ke saath basic use unlimited.',
      'paid': 'Pro plan zyada daily searches aur features add karta hai.',
     'pros': ['Research ke liye bahut achha', 'Citations deta hai', 'Results tez aate hain', 'Answer format saaf hai'],
     'cons': ['Pure chatbots se kam creative', 'Explain karne ke bajaye summarize kar sakta hai', 'Citation quality badal sakti hai', 'Kuch features ke liye Pro plan chahiye'],
     'use_cases': ['Research summaries', 'Quick fact checks', 'Competitive analysis', 'Topics tez seekhna'],
     'not_use_cases': ['Sirf casual chat', 'Creative story writing', 'Sensitive personal advice', 'Offline use'],
     'steps': ['perplexity.ai visit kijiye', 'Apna sawaal likhiye', 'Sources aur jawab review kijiye', 'Zarurat par follow-up prompts ka istemaal kijiye'],
     'prompts': ['What are the top AI writing tools in 2026?', 'Summarize the latest changes in Google search.', 'Compare ChatGPT and Claude for business use.'],
     'tips': ['Cite kiye gaye sources review kijiye', 'Sawaal ka structure saaf rakhiye', 'Jab zarurat ho multiple answers check kijiye', 'Detail ke liye follow-up questions poochhiye'],
     'mistakes': ['Ek jawab ko hi final truth samajh lena', 'Vague queries use karna', 'Sources ignore karna', 'Bina expert ke legal ya medical advice ke liye istemaal karna'],
     'troubleshooting': ['Search atke toh refresh kijiye', 'Account issue aaye toh cookies clear kijiye', 'Performance ke liye doosra browser try kijiye', 'Tez results ke liye chhote queries likhiye'],
     'related_tools': ['chatgpt', 'claude', 'gemini', 'huggingchat'],
     'faq': [('Is Perplexity AI free?', 'Haan, Perplexity free mein unlimited basic search-backed answers deta hai.'),
             ('Does Perplexity cite its sources?', 'Haan, Perplexity har jawab ke saath citations deta hai jisse fact verify kiya ja sakta hai.')]},
    {'slug': 'huggingchat', 'name': 'HuggingChat', 'category': 'text-tools', 'emoji': '🤗',
     'tagline': 'Hugging Face powered open-source chatbot.',
     'description': 'HuggingChat community models ke saath ek khula aur privacy-focused chat experience deta hai, aur AI access bhi aasaan hai. Browser mein community models ke saath free hai, aur login ki koi zaroorat nahi.',
     'official_url': 'https://huggingface.co/chat',
     'features': ['Open-source models', 'Koi login zaroori nahi', 'Multiple model selection', 'Community-driven updates'],
     'latest': ['Model catalog bada hua', 'UI responsiveness behti', 'Privacy controls behtar', 'Zyada plugin integrations'],
      'free': 'Browser mein community models ke saath free use kiya ja sakta hai.',
      'paid': 'Paid Hugging Face subscriptions API access aur speed behtar karte hain.',
     'pros': ['Open-source friendly', 'Account banana mandatory nahi', 'Model choice flexible', 'Experiment karne ke liye achha'],
     'cons': ['Model ke hisaab se quality badalti hai', 'Kam polished lag sakta hai', 'Kabhi-kabhi latency hoti hai', 'Conversational memory strong nahi'],
     'use_cases': ['Model testing', 'Research experiments', 'Open-source development', 'Privacy-conscious chat'],
     'not_use_cases': ['Mission-critical business advice', 'Bade scale ka customer support', 'Offline use', 'Sensitive personal data share karna'],
     'steps': ['huggingface.co/chat kholein', 'Model chuniye ya default rakhiye', 'Apna message likhiye', 'Responses dekhein aur models switch kijiye'],
     'prompts': ['Ask for a creative blog outline about AI tools.', 'Request a technical summary of machine learning trends.', 'Generate ideas for a social media campaign.'],
     'tips': ['Comparison ke liye multiple models try kijiye', 'Answer format saaf batayiye', 'Prompt prototype karne ke liye kaam aata hai', 'Proofreading ke saath output combine kijiye'],
     'mistakes': ['Har baar same answer ki umeed karna', 'Bina dhyan ke private data daalna', 'Use ho rahe model type ko ignore karna', 'Samajh lena ki open-source ka matlab error-free'],
     'troubleshooting': ['Chat response late ho toh reload kijiye', 'Quality gire toh model switch kijiye', 'Speed ke liye doosra browser try kijiye', 'Offline ho toh Hugging Face status dekhein'],
     'related_tools': ['chatgpt', 'claude', 'perplexity', 'gemini'],
     'faq': [('Do I need an account for HuggingChat?', 'Nahi, HuggingChat ko account banaye bina use kiya ja sakta hai.'),
             ('What models does HuggingChat use?', 'HuggingChat Hugging Face community se aane wale multiple open-source models deta hai.')]},
    {'slug': 'suno-ai', 'name': 'Suno AI', 'category': 'audio-tools', 'emoji': '🎵',
     'tagline': 'Song-level control wala AI music generator.',
     'description': 'Suno AI creators ko simple prompts aur style controls se poore songs, beats aur audio sketches banane mein madad karta hai. Free plan par roz 50 credits milte hain, lekin commercial rights nahi milte aur monthly song downloads bhi nahi.',
     'official_url': 'https://suno.ai/',
     'features': ['Text prompts se song generation', 'Genre aur mood controls', 'Automatic mixing', 'Streaming-friendly beats'],
     'latest': ['Naye live remix features', 'Vocal textures behtar', 'Song renders jaldi', 'Genre library badi'],
      'free': 'Free plan: roz 50 credits, sirf free models ka access, commercial rights nahi, monthly downloads nahi, aur add-on credits nahi khareed sakte.',
      'paid': 'Pro $8/month par 2,500 credits, 20 song downloads aur commercial rights. Premier $24/month par 10,000 credits.',
     'pros': ['Music demos ke liye bahut achha', 'Song jaldi ban jaata hai', 'Genre presets saaf hain', 'Creators aur marketing dono ke liye sahi'],
     'cons': ['Free par commercial rights nahi', 'Free plan sirf mini model tak pahunchta hai', 'Generate karne ke baad editing chahiye ho sakti hai', 'Credits roz reset hote hain, carry over nahi hote'],
     'use_cases': ['Podcast themes', 'Ad music', 'Social shorts music', 'Demo beats'],
     'not_use_cases': ['Major label production', 'Bahut specific vocal tracks', 'Offline recording sessions', 'High-budget studio masters'],
     'steps': ['suno.ai par jaiye', 'Account banaiye', 'Genre aur mood chuniye', 'Song generate karke export kijiye'],
     'prompts': ['Create an upbeat techno intro for an app launch.', 'Write a calm acoustic background track.', 'Generate a powerful cinematic trailer theme.'],
     'tips': ['Shuru mein genre aur mood chuniye', 'Chhote aur saaf prompts likhiye', 'Compare karne ke liye multiple versions banaiye', 'Best output ko details se refine kijiye'],
     'mistakes': ['Bahut zyada instructions ek saath dena', 'Finished studio master ki umeed karna', 'Vague mood descriptions likhna', 'Export format quality ignore karna'],
     'troubleshooting': ['Behtar result ke liye doosra genre try kijiye', 'Render slow ho toh browser restart kijiye', 'Apna credit balance check kijiye', 'Export fail ho toh doosra device use kijiye'],
     'related_tools': ['elevenlabs', 'mubert', 'uberduck'],
     'faq': [('Can Suno AI create full songs?', 'Haan, Suno AI vocals, instruments aur mixing ke saath complete songs generate kar sakta hai.'),
             ('Is Suno AI free to use?', 'Haan. Free plan par roz 50 credits milte hain aur sirf free models ka access milta hai. Ismein koi commercial rights nahi, koi monthly song downloads nahi, aur add-on credits bhi nahi khareed sakte. Pro $8/month se shuru hota hai.')]},
    {'slug': 'elevenlabs', 'name': 'ElevenLabs', 'category': 'audio-tools', 'emoji': '🎙️',
     'tagline': 'Asli awaazein wala industry-grade text-to-speech.',
     'description': 'ElevenLabs narration, voiceovers aur AI-generated characters ke liye realistic spoken audio banata hai, aur voice cloning bhi bahut strong hai. Free plan par mahine ke 10k credits milte hain, aur ab billing characters ke bajaye credits par hoti hai.',
     'official_url': 'https://elevenlabs.io/',
     'features': ['Natural TTS voices', 'Voice cloning', 'Multi-language support', 'Studio-quality output'],
     'latest': ['Voice models aur realistic', 'Generation times jaldi', 'Naye voice effects', 'Export options behtar'],
      'free': 'Free plan: mahine ke 10k credits. ElevenLabs ab characters ke bajaye credits par bill karta hai.',
      'paid': 'Creator aur usse upar ke plans $22 se shuru hote hain 30k credits ke liye, aur extra credit top-ups bhi milte hain.',
     'pros': ['Voice quality sabse behtar', 'Narration jaldi ban jaata hai', 'Audio content ke liye bahut achha', 'Export formats flexible'],
     'cons': ['Free tier limited hai', 'High-quality voices mehngi ho sakti hain', 'Cloned voices par license rules', 'Account verification zaroori hai'],
     'use_cases': ['Podcasts', 'Audiobooks', 'Corporate training', 'Video narration'],
     'not_use_cases': ['Bina ijazat celebrity voice cloning', 'Bina rights live broadcast', 'Offline audio creation', 'Bahut complex audio engineering'],
     'steps': ['elevenlabs.io kholein', 'Free account banaiye', 'Voice chuniye ya clone kijiye', 'Text paste karke audio generate kijiye'],
     'prompts': ['Create a friendly product narration in English.', 'Generate a formal training voiceover.', 'Produce a quick podcast intro with warm tone.'],
     'tips': ['Voices test karte waqt chhote sentences rakhiye', 'Natural flow ke liye speed aur tone adjust kijiye', 'Final export se pehle samples suniye', 'Har voice license terms ka paal kijiye'],
     'mistakes': ['Ek generation mein bahut zyada text dena', 'Voice preview skip karna', 'Cloning ke waqt licensing ignore karna', 'Har baar perfect pacing ki umeed karna'],
     'troubleshooting': ['Chhota text block lekar dobara generate kijiye', 'Quality theek na lage toh doosri voice try kijiye', 'Playback issue mein browser cache clear kijiye', 'Export fail ho toh doosra format use kijiye'],
     'related_tools': ['suno-ai', 'mubert', 'uberduck'],
     'faq': [('How many free credits does ElevenLabs offer?', 'ElevenLabs free plan par mahine ke 10k credits deta hai. Purane guides 10,000 characters batate hain, magar ab product credits par bill karta hai.'),
             ('Can I clone my voice on ElevenLabs?', 'Haan, voice cloning available hai, magar iske liye paid plan aur license agreement chahiye ho sakta hai.')]},
    {'slug': 'mubert', 'name': 'Mubert', 'category': 'audio-tools', 'emoji': '🎼',
     'tagline': 'Content creators ke liye royalty-free AI music.',
     'description': 'Mubert royalty-free licensing ke saath videos, podcasts aur presentations ke liye custom background music aur tracks banata hai. Free plan par mahine ke 25 tracks aur 5 downloads milte hain, magar licence sirf non-commercial hai.',
     'official_url': 'https://mubert.com/',
     'features': ['Royalty-free tracks', 'Custom duration control', 'Genre-based music generation', 'Creators ke liye fast export'],
     'latest': ['Naye generative music styles', 'Licensing clarity behti', 'Track creation jaldi', 'Mobile experience behta'],
      'free': 'Free plan: mahine mein 25 tracks, mahine mein 5 downloads, fixed track duration, sirf non-commercial licence.',
      'paid': 'Creator $14/month par 500 tracks, unlimited downloads aur commercial rights. Pro $39, Business $199.',
     'pros': ['Creators ke liye licensing saaf', 'Music generation aasaan', 'Video backgrounds ke liye achha', 'Track previews jaldi'],
     'cons': ['Free licence non-commercial hai', 'Free par track duration fixed', 'Sirf 5 downloads mahine mein', 'High-end scoring ke liye suitable nahi'],
     'use_cases': ['YouTube backgrounds', 'Podcast intro music', 'Social media shorts', 'Presentation audio'],
     'not_use_cases': ['Film scoring', 'Live performance tracks', 'Review ke bina bade campaign music', 'Offline audio production'],
     'steps': ['mubert.com visit kijiye', 'Style ya genre chuniye', 'Duration aur mood set kijiye', 'Music generate karke download kijiye'],
     'prompts': ['Create a chill lo-fi background track.', 'Generate upbeat corporate intro music.', 'Produce a dramatic trailer beat.'],
     'tips': ['Specific mood labels use kijiye', 'Kai variants preview kijiye', 'Duration apne video se match rakhiye', 'Commercial use se pehle licensing check kijiye'],
     'mistakes': ['Bahut broad styles chun lena', 'Review kiye bina default track use karna', 'Track length aur loop points ignore karna', 'Samajh lena ki har track har project mein fit hota hai'],
     'troubleshooting': ['Track generator atke toh reload kijiye', 'Variety ke liye doosra genre try kijiye', 'Download fail ho toh cache clear kijiye', 'Interface slow ho toh chhoti duration use kijiye'],
     'related_tools': ['suno-ai', 'elevenlabs', 'uberduck'],
     'faq': [('Is Mubert royalty-free?', 'Haan, Mubert content creators ke liye royalty-free music licensing deta hai.'),
             ('Can I set custom track lengths?', 'Haan, Mubert mein aap generated tracks ke liye custom duration set kar sakte hain.')]},
    {'slug': 'uberduck', 'name': 'Uberduck AI', 'category': 'audio-tools', 'emoji': '🦆',
     'tagline': 'Voice cloning aur mazedaar text-to-speech playground.',
     'description': 'Uberduck hazaron voices, celebrity styles aur AI audio features ke saath playful voice aur song synthesis deta hai. Free tier par daily synthesis limited hai, aur paid credits hi high-quality voices aur faster generation unlock karte hain.',
     'official_url': 'https://uberduck.ai/',
     'features': ['5000+ voices', 'Song-style synthesis', 'Celebrity voice filters', 'Text-to-speech aur rap'],
     'latest': ['Voice personas zyada', 'Audio quality behti', 'Synthesis jaldi', 'Character voices bade'],
      'free': 'Free tier par daily synthesis limited rehta hai.',
      'paid': 'Paid credits higher-quality voices aur tez generation unlock karte hain.',
     'pros': ['Voice library bahut badi', 'Mazedaar creative use', 'Voice jingles ke liye achha', 'Experiment karna aasaan'],
     'cons': ['Quality bahut badal sakti hai', 'Kuch voices commercially licensed nahi', 'Free tier limited hai', 'Zyada use karne par gimmicky lagta hai'],
     'use_cases': ['Novelty audio', 'Voice memes', 'Short jingles', 'Creative voice overs'],
     'not_use_cases': ['Professional narration', 'Legal announcements', 'Bina rights sensitive branding', 'Licensing review ke bina bade marketing campaigns'],
     'steps': ['uberduck.ai par jaiye', 'Account banaiye', 'Voice ya celebrity style chuniye', 'Text daal kar synthesize kijiye'],
     'prompts': ['Generate a catchy product tagline in a fun voice.', 'Create a short announcement with dramatic flair.', 'Produce a friendly character voice for a game intro.'],
     'tips': ['Best clarity ke liye prompts chhote rakhiye', 'Compare karne ke liye multiple voices try kijiye', 'Simple sentences likhiye', 'Public use se pehle licensing check kijiye'],
     'mistakes': ['Bahut lamba text dena', 'Har voice se studio polish ki umeed karna', 'Voice rights ignore karna', 'Export se pehle playback test na karna'],
     'troubleshooting': ['Synthesis atke toh refresh kijiye', 'Behtar result ke liye text chhota kijiye', 'Audio odd lage toh doosri voice try kijiye', 'Playback ke liye supported browser use kijiye'],
     'related_tools': ['suno-ai', 'elevenlabs', 'mubert'],
     'faq': [('How many voices does Uberduck have?', 'Uberduck 5000 se zyada voices deta hai, jismein celebrity-style filters bhi shamil hain.'),
             ('Is Uberduck free?', 'Uberduck ka free tier limited daily synthesis ke saath hai. Paid plans zyada features unlock karte hain.')]},


    {'slug': 'cursor', 'name': 'Cursor AI', 'category': 'code-tools', 'emoji': '💻',
     'tagline': 'Completion aur chat wala AI coding editor.',
     'description': 'Cursor ek AI coding editor hai jo smart code completion, debugging help aur project context ek hi jagah deta hai. Free Hobby plan par koi credit card nahi chahiye, bas Agent requests aur Composer access limited rehta hai.',
     'official_url': 'https://cursor.com/',
     'features': ['AI code completions', 'Project samajhne wala chat', 'Code navigation', 'Bahut saari languages ka support'],
     'latest': ['Cloud agents aur MCP support', 'Pro plan par frontier models', 'Usage billing ke saath Bugbot reviews', 'Teams par admin aur SSO'],
      'free': 'Hobby plan: free, credit card nahi chahiye, Agent requests aur Composer access limited rehta hai.',
      'paid': 'Individual $20/month. Pro, Pro+ aur Ultra extended Agent limits aur frontier models add karte hain; Teams $40 per user.',
     'pros': ['Code jaldi likhne mein madad karta hai', 'Debugging ke liye bahut achcha', 'Bahut saari languages support karta hai', 'Onboarding bahut aasan hai'],
     'cons': ['Local tools se thoda slow ho sakta hai', 'Account login zaroori hai', 'Galat code suggest kar sakta hai', 'Advanced features ke liye paid plan chahiye'],
     'use_cases': ['Functions likhna', 'Bugs fix karna', 'Code reviews', 'Project scaffolding'],
     'not_use_cases': ['Bina review ke poora production code likhna', 'Khaas framework ke edge cases', 'Offline development', 'Bina security review ke private workflows'],
     'steps': ['cursor.com kholein', 'Apne developer account se sign up kijiye', 'Apna repo ya project connect kijiye', 'Code karte waqt AI completions aur chat use kijiye'],
     'prompts': ['Generate a reusable React component based on this description.', 'Find and fix the bug in this Python function.', 'Write tests for a user authentication flow.'],
     'tips': ['AI suggestions ko dhyan se review kijiye', 'Prompts ko apne repo ke hisaab se specific rakhiye', 'Context-aware help ke liye chat use kijiye', 'Ready snippets bana kar rakhiye taaki dobara use ho sakein'],
     'mistakes': ['Suggestions bina dekhe accept kar lena', 'Ismein sensitive credentials daal dena', 'Output ka logic verify na karna', 'Perfect architecture advice ki umeed karna'],
     'troubleshooting': ['Completions lag karein toh reload kijiye', 'Repository permissions check kijiye', 'Context bahut bada ho toh chhote prompts use kijiye', 'Editor slow ho jaye toh doosra browser try kijiye'],
     'related_tools': ['codeium', 'replit-ai', 'github-copilot'],
     'faq': [('Is Cursor AI free?', 'Haan. Cursor ka free Hobby plan hai jismein credit card ki zaroorat nahi. Usmein Agent requests aur Composer access limited milta hai.'),
             ('What languages does Cursor support?', 'Cursor kai programming languages support karta hai, jaise Python, JavaScript, TypeScript aur aur bhi bahut saari.')]},
     {'slug': 'codeium', 'name': 'Codeium', 'category': 'code-tools', 'emoji': '⚡',
     'tagline': 'Pehle Codeium, ab Windsurf Plugins under Devin Desktop.',
     'description': 'Woh free autocomplete extension jo Codeium ke naam se chalta tha, ab bhi Windsurf Plugins ke naam se aata hai, aur uska editor ab Devin Desktop ban chuka hai. Zyaadatar log abhi bhi wahi extension line install karte hain.',
     'official_url': 'https://windsurf.com/',
     'features': ['30+ editors mein free autocomplete', 'VS Code aur JetBrains ka support', 'Editor ke andar chat', 'Shuru karne ke liye credit card nahi chahiye'],
     'latest': ['April 2025 mein naam Windsurf hua', 'July 2025 mein Cognition ne Windsurf kharida', 'June 2026 mein editor ka naam Devin Desktop hua', 'Extension abhi bhi Codeium ID se ship hota hai'],
      'free': 'Extension individual use ke liye free hi rehta hai, credit card nahi chahiye. Paid plans ab Cognition/Devin tiers se shuru hote hain.',
      'paid': 'Cognition Devin, Pro aur Max tiers bechta hai. Individual Devin plans free shuru hote hain halki agent quota ke saath.',
     'pros': ['Abhi bhi sabse sasta free autocomplete', 'Bahut saare editors mein chalta hai', 'Install karna bahut aasan hai', 'Card ki zaroorat nahi'],
     'cons': ['Teen naam badalne ke baad brand confusion hai', 'Cursor se suggestions thode slow aate hain', 'Paid tiers ab Cognition ke under hain', 'Standalone editor Devin Desktop ban gaya'],
     'use_cases': ['Code jaldi likhna', 'Snippets banana', 'Naye frameworks seekhna', 'APIs explore karna'],
     'not_use_cases': ['Bina review ke critical security code', 'Offline IDE use', 'Bina validation ke high-performance system design', 'Legal ya compliance workflows'],
     'steps': ['windsurf.com kholein', 'Apne editor ke liye extension install kijiye', 'Apna project kholein', 'Code karte waqt AI completions aur chat use kijiye'],
     'prompts': ['Generate a responsive CSS layout with grid.', 'Convert this JavaScript function to TypeScript.', 'Write a function that validates email addresses.'],
     'tips': ['Isse coding assistant samjhiye, replacement nahi', 'Prompts chhote aur seedhe rakhiye', 'Generated code dhyan se review kijiye', 'Apne style ke hisaab se settings customize kijiye'],
     'mistakes': ['Security best practices ignore karna', 'Har suggestion aankh band karke maanna', 'Unsupported editors mein use karna', 'Code review skip karna'],
     'troubleshooting': ['Plugin fail ho toh dobara install kijiye', 'Extension permissions check kijiye', 'Update ke baad editor restart kijiye', 'Context saaf na ho toh simple prompt use kijiye'],
     'related_tools': ['cursor', 'replit-ai', 'github-copilot'],
     'faq': [('Is Codeium still free?', 'Haan. Extension line individuals ke liye free hi rahi aur card ki bhi zaroorat nahi. Naam do baar badla: company ka naam April 2025 mein Windsurf hua, aur July 2025 mein Cognition ne ise kharid liya.'),
             ('Which editors does it support?', 'Ye VS Code, JetBrains IDEs, Vim, Neovim aur 30+ aur editors ko support karta hai. VS Code extension ID aur JetBrains vendor ka naam abhi bhi "Codeium" hi hai.')]},
    {'slug': 'replit-ai', 'name': 'Replit AI', 'category': 'code-tools', 'emoji': '🔧',
     'tagline': 'Cloud coding with AI help aur instant deployment.',
     'description': 'Replit AI browser mein hi code karne, AI help lene aur turant deploy karne deta hai. Free Mode mein 30 ghante agent chat, 60 projects aur $20 model credit milta hai, uske baad limits lag jaati hain.',
     'official_url': 'https://replit.com/',
     'features': ['Cloud IDE', 'AI se code generation', 'Instant hosting', 'Bahut saari languages ka support'],
     'latest': ['AI-powered workspace tools', 'Repl launch abhi tez', 'Behtar collaboration', 'Behtar template library'],
      'free': 'Free Mode mein 30 hours tak agent chat, 60 projects aur $20 model credit milta hai.',
      'paid': 'Core $20/month, Pro $100/month, zyada compute, storage aur credits ke saath.',
     'pros': ['Local setup ki zaroorat nahi', 'Quick prototypes ke liye bahut achha', 'Deployment built-in hai', 'Kahin se bhi access ho jaata hai'],
     'cons': ['Free environment ki limits hain', 'Internet connection chahiye', 'Bade codebases ke liye ideal nahi', 'Kuch features sirf premium mein hain'],
     'use_cases': ['Apps ka prototype banana', 'Coding seekhna', 'Demos share karna', 'Simple web apps banana'],
     'not_use_cases': ['Bade enterprise systems', 'Offline development', 'Heavy backend services', 'Scaling review ke bina professional production apps'],
     'steps': ['replit.com kholein', 'Free account banaiye', 'Naya Repl shuru kijiye', 'Code karte waqt AI suggestions use kijiye'],
     'prompts': ['Create a simple blog app in Flask.', 'Build a to-do list component in React.', 'Generate a CSS animation for a landing page.'],
     'tips': ['Jaldi shuru karne ke liye templates use kijiye', 'Boilerplate code ke liye AI ka faayda uthaiye', 'Apne best builds save aur fork kijiye', 'App ko browser preview mein test kijiye'],
     'mistakes': ['Unlimited resources ki umeed karna', 'Project limits ignore karna', 'Code regularly commit na karna', 'Bina review ke ise permanent production host samajh lena'],
     'troubleshooting': ['Repl slow ho toh reload kijiye', 'Errors ke liye console logs dekhiye', 'Zaroorat padne par plan badha dijiye', 'Behtar results ke liye supported browser use kijiye'],
     'related_tools': ['cursor', 'codeium', 'github-copilot'],
     'faq': [('Is Replit free?', 'Haan. Replit ka Free Mode 30 ghante tak agent chat, 60 projects aur sabse strong models ke liye $20 credit deta hai.'),
             ('Can I deploy apps on Replit?', 'Haan, Replit aapke projects ke liye instant hosting aur deployment deta hai.')]},
    {'slug': 'github-copilot', 'name': 'GitHub Copilot', 'category': 'code-tools', 'emoji': '🐙',
     'tagline': 'GitHub workflows ke liye bana AI coding partner.',
     'description': 'GitHub Copilot editors aur GitHub repos ke andar code suggestions, completions aur context-aware help deta hai. Iska Free plan sach mein $0 hai, jismein limited chat aur agent usage ke saath poora CLI aur agent mode milta hai.',
     'official_url': 'https://github.com/features/copilot',
     'features': ['Context-aware code suggestions', 'Editors se direct integration', 'GitHub repo ki samajh', 'Comments se seedha implementation'],
     'latest': ['Behtar multi-line completions', 'Behtar test generation', 'Aur zyada language support', 'Naye team collaboration tools'],
      'free': 'Free plan sach mein $0 tier hai: limited chat aur agent usage, plus poora CLI aur agent mode.',
      'paid': 'Pro $10/month, Pro+ $39, Max $100. Usage metered GitHub AI Credits par chalta hai.',
     'pros': ['Repo ke saath gehri integration', 'Completion ki quality bahut achchi hai', 'Fast workflows ke liye accha hai', 'Developers ka bharosa hai'],
     'cons': ['Bahut logon ko subscription chahiye hoti hai', 'Insecure code suggest kar sakta hai', 'Kabhi kabhi bahut confident jhooth bol deta hai', 'GitHub sign in zaroori hai'],
     'use_cases': ['Code jaldi likhna', 'Tests add karna', 'Code refactor karna', 'APIs seekhna'],
     'not_use_cases': ['Bina review ke production code', 'Prompts mein secrets dalna', 'Policy ke bina sensitive proprietary code', 'Offline development'],
     'steps': ['github.com/features/copilot kholein', 'GitHub se sign in kijiye', 'Copilot extension install kijiye', 'Code shuru kijiye aur suggestions accept kijiye'],
     'prompts': ['Write a function to parse JSON safely in JavaScript.', 'Generate a unit test for this Python function.', 'Refactor this loop into a cleaner Python comprehension.'],
     'tips': ['Har generated code ko verify kijiye', 'Copilot ko direction dene ke liye comments use kijiye', 'Apna repo context saaf rakhiye', 'Zaroorat ho toh sensitive files mein ise disable kar dijiye'],
     'mistakes': ['Bina review ke output copy karna', 'Prompts mein secrets daal dena', 'Har suggestion par bharosa karna', 'Style aur lint rules ignore karna'],
     'troubleshooting': ['Extension kaam na kare toh dobara install kijiye', 'GitHub authentication check kijiye', 'Update ke baad editor restart kijiye', 'Supported IDE version use kijiye'],
     'related_tools': ['cursor', 'codeium', 'replit-ai'],
     'faq': [('Is GitHub Copilot free?', 'Haan. Copilot ka asli $0 Free plan hai jismein limited chat aur agent usage hai, aur usmein CLI aur agent mode bhi shamil hai. Students aur open source maintainers ko iske upar aur fayde milte hain. Paid shuruat $10/month se hoti hai.'),
             ('What editors support GitHub Copilot?', 'GitHub Copilot VS Code, Visual Studio, JetBrains IDEs aur Neovim mein chalta hai.')]},
    {'slug': 'llama-3', 'name': 'Llama 3', 'category': 'models-tools', 'emoji': '🦙',
     'tagline': 'Local aur private AI ke liye open-source LLM.',
     'description': 'Llama 3 ek open-source large language model hai jo local inference, research aur custom applications ke liye optimize kiya gaya hai. Free mein local setup karke ya compatible cloud host par ise chala sakte hain.',
     'official_url': 'https://huggingface.co/meta-llama',
     'features': ['Open-source model weights', 'Bahut laya context length', 'Mazboot reasoning aur coding', 'Local deployment ke options'],
     'latest': ['Model family ka expansion', 'Behtar safety controls', 'Behtar community tools', 'Fine-tuning ke zyada options'],
      'free': 'Local setup ya compatible cloud hosts par free use kiya ja sakta hai.',
      'paid': 'Paid services Llama models ko API access ke liye host kar sakti hain.',
     'pros': ['Privacy ke hisaab se local use', 'Open model access', 'Mazboot community support', 'Research aur apps ke liye accha'],
     'cons': ['Technical setup chahiye', 'Bhaari hardware demand', 'Akela beginners ke liye friendly nahi', 'Quality deployment par depend karti hai'],
     'use_cases': ['Custom chat apps', 'Local AI research', 'Prototype assistants', 'Private model inference'],
     'not_use_cases': ['Bina help ke non-technical users', 'Bina optimization ke low-resource devices', 'Bina scaling ke high uptime production', 'License review ke bina commercial use'],
     'steps': ['Hugging Face par Llama 3 ke model weights dhoondhiye', 'Ollama jaisa compatible runtime install kijiye', 'Model ko local ya API ke through load kijiye', 'Prompts test kijiye aur settings tune kijiye'],
     'prompts': ['Summarize this document into plain language.', 'Generate a startup landing page headline.', 'Answer this customer support question clearly.'],
     'tips': ['Performance ke liye modern runtime use kijiye', 'Sahi context window chuniye', 'Zaroorat ho toh apne data par fine-tune kijiye', 'Local hardware par resource usage monitor kijiye'],
     'mistakes': ['Plug-and-play setup ki umeed karna', 'Kamzor hardware par bade models chalana', 'Output ko safety ke liye test na karna', 'Prompt tuning skip karna'],
     'troubleshooting': ['Apne runtime se model compatibility check kijiye', 'Crash ho toh available memory badha dijiye', 'Low-end devices ke liye chhota model use kijiye', 'Model weights ke file paths verify kijiye'],
     'related_tools': ['mistral', 'sdxl', 'whisper'],
     'faq': [('Is Llama 3 free?', 'Haan, Llama 3 open-source hai aur local use aur research ke liye free hai.'),
             ('Do I need a GPU to run Llama 3?', 'Achhi performance ke liye GPU recommend hota hai, lekin chhote models CPU par bhi chal jaate hain.')]},
    {'slug': 'mistral', 'name': 'Mistral', 'category': 'models-tools', 'emoji': '🇫🇷',
     'tagline': 'Local AI applications ke liye tez open model.',
     'description': 'Mistral ek halka aur efficient open model hai jo chat se summarization tak local AI use cases mein achhi performance deta hai. Le Chat Free mein messages aur web searches limited milte hain, aur model weights local use ke liye open rehte hain.',
     'official_url': 'https://huggingface.co/mistralai',
     'features': ['7B parameters mein efficiency', 'Tez inference', 'Mazboot text generation', 'Open-source license'],
     'latest': ['Naye Mistral model releases', 'Behtar performance optimizations', 'Community deployment tools', 'Behtar prompt templates'],
      'free': 'Le Chat Free mein messages aur web searches limited milte hain. Model weights local use ke liye open rehte hain.',
      'paid': 'Pro $14.99/month, Team $24.99 per user, Enterprise $50/month.',
     'pros': ['Tez aur halka', 'Local use ke liye accha', 'Prototypes ke liye bahut achha', 'Text capabilities mazboot'],
     'cons': ['Bade models se kam memory leta hai', 'Prompt tuning ki zaroorat pad sakti hai', 'Setup ke liye technical skills chahiye', 'Commercial models jitna polished nahi'],
     'use_cases': ['Chatbots', 'Summarization', 'Text generation', 'Local AI agents'],
     'not_use_cases': ['Bina support ke bade scale ka production', '64K se aage lamba context', 'Non-technical beginners', 'Bina fine-tuning ke specialized domains'],
     'steps': ['Hugging Face par Mistral model page kholein', 'Compatible runtime ya API use kijiye', 'Apne environment mein model load kijiye', 'Sample prompts chalaiye aur outputs evaluate kijiye'],
     'prompts': ['Write a friendly product summary.', 'Summarize this paragraph in one sentence.', 'Generate a clear meeting agenda.'],
     'tips': ['Tez speed ke liye chhote prompts rakhiye', 'Zaroorat ho toh fine-tune ya adapt kijiye', 'Hoe sake toh responses cache kijiye', 'Apne hardware ke liye compatible runtime chuniye'],
     'mistakes': ['Ek saath bahut zyada context dena', 'Enterprise-grade guardrails ki umeed karna', 'Hardware ki needs ignore karna', 'Accuracy ke liye outputs validate na karna'],
     'troubleshooting': ['Memory errors ke liye runtime logs dekhiye', 'Zaroorat ho toh chhota model chuniye', 'Deployment tools update kijiye', 'Pehle simple prompts se test kijiye'],
     'related_tools': ['llama-3', 'sdxl', 'whisper'],
     'faq': [('Is Mistral free?', 'Haan, do tarah se. Le Chat ka free tier limited messages aur limited web searches deta hai, aur model weights local use ke liye open hain. Paid plans $14.99/month se shuru hote hain.'),
             ('How does Mistral compare to Llama?', 'Mistral halka aur tez hai, jabki Llama complex tasks ke liye bade model sizes deta hai.')]},
    {'slug': 'sdxl', 'name': 'SDXL', 'category': 'models-tools', 'emoji': '🖼️',
     'tagline': 'Advanced image creation ke liye Stable Diffusion XL.',
     'description': 'SDXL naya open image model hai jo photorealistic, high-detail creative images banata hai aur prompt control bhi mazboot deta hai. Compatible open-source interfaces ke saath ise free mein chalaya ja sakta hai.',
     'official_url': 'https://stability.ai/blog/stable-diffusion-xl',
     'features': ['High-fidelity image outputs', 'Detailed scene rendering', 'Open model ki flexibility', 'Mazboot prompt control'],
     'latest': ['Behtar model guidance', 'Faces mein zyada realistic results', 'Kuch aur sampling options', 'Commercial-friendly workflows'],
      'free': 'Compatible open-source interfaces ke saath free use kiya ja sakta hai.',
      'paid': 'Hosted versions API access aur compute ke liye charge kar sakte hain.',
     'pros': ['Best open image quality', 'Flexible generation', 'Behtar editing capabilities', 'Production visuals ke liye accha'],
     'cons': ['Local use ka setup complex hai', 'Compute ki zaroorat zyada hai', 'Beginners ke liye kam accessible', 'Advanced tuning ki zaroorat pad sakti hai'],
     'use_cases': ['Marketing visuals', 'Product renders', 'Creative art', 'High-detail concepts'],
     'not_use_cases': ['Low-resource device par use', 'Setup kiye bina quick casual images', 'Bina tuning ke non-photo realistic outputs', 'Bina permission ke licensed use'],
     'steps': ['Stability AI ka SDXL page ya koi compatible web interface kholein', 'SDXL model chuniye', 'Detailed prompt likhiye', 'Image generate karke export kijiye'],
     'prompts': ['Create a cinematic cityscape at twilight.', 'Generate a realistic product mockup for a smartwatch.', 'Design a dramatic fantasy portrait with rich lighting.'],
     'tips': ['Scene ka precise description likhiye', 'Saaf results ke liye negative prompts use kijiye', 'Sahi sampling settings rakhiye', 'Behtar output ke liye kai drafts compare kijiye'],
     'mistakes': ['Bade model par vague prompt likhna', 'Negative prompt rules skip karna', 'Turant perfection ki umeed karna', 'Model tuning options ignore karna'],
     'troubleshooting': ['Model slow ho toh image resolution kam kijiye', 'Stability ke liye doosra interface try kijiye', 'Generation atke toh simple prompt use kijiye', 'Hosted APIs ke liye service status dekhiye'],
     'related_tools': ['leonardo-ai', 'stable-diffusion', 'playground-ai', 'adobe-firefly'],
     'faq': [('Is SDXL free?', 'Haan, SDXL open-source hai aur compatible interfaces ke saath free hai.'),
             ('What is the difference between SD and SDXL?', 'SDXL standard Stable Diffusion se zyada high-resolution aur zyada detailed images banata hai.')]},
    {'slug': 'whisper', 'name': 'Whisper', 'category': 'models-tools', 'emoji': '🎤',
     'tagline': 'Accurate transcription ke liye OpenAI speech-to-text.',
     'description': 'Whisper 99 se zyada languages mein automated speech recognition deta hai aur audio projects ke liye reliable transcription. Open-source repository se ise bilkul free use kar sakte hain, bas local use ke liye setup chahiye.',
     'official_url': 'https://github.com/openai/whisper',
     'features': ['Speech-to-text support', 'Multiple language detection', 'Open source code', 'Offline transcription options'],
     'latest': ['Behtar accuracy updates', 'Behtar language support', 'Tez local inference', 'Naye runtime integrations'],
      'free': 'Open-source repository se free use kiya ja sakta hai.',
      'paid': 'Hosted transcription services fees charge kar sakti hain.',
     'pros': ['Free aur open source', 'Mazboot multilingual support', 'Local par offline chalta hai', 'Audio transcription ke liye accha'],
     'cons': ['Local use ke liye setup chahiye', 'Bade models ko hardware chahiye', 'Hosted APIs se slow ho sakta hai', 'Poora voice assistant nahi hai'],
     'use_cases': ['Podcast transcripts', 'Meeting notes', 'Video captions', 'Research interviews'],
     'not_use_cases': ['Bina optimization ke real-time live captioning', 'Professional broadcast captioning', 'Bina review ke music lyrics transcription', 'Closed-source enterprise workflows'],
     'steps': ['Whisper ka GitHub page kholein', 'Package ko pip se install kijiye', 'Apne audio file par transcription chalaiye', 'Text output review karke save kijiye'],
     'prompts': ['Transcribe this podcast episode to text.', 'Generate captions for a meeting recording.', 'Create notes from an interview audio file.'],
     'tips': ['Transcribe karte waqt sahi language code rakhiye', 'Behtar results ke liye audio saaf rakhiye', 'Tez processing ke liye chhote files use kijiye', 'Transcription ke baad timestamps check kijiye'],
     'mistakes': ['Low-quality audio use karna', 'Language setting skip karna', 'Perfect punctuation ki umeed karna', 'Badi files ko split kiye bina chalana'],
     'troubleshooting': ['Dependencies fail ho toh Whisper dobara install kijiye', 'Behtar audio source use kijiye', 'Badi recordings ko chhote chunks mein split kijiye', 'Errors ke liye apna Python environment check kijiye'],
     'related_tools': ['llama-3', 'mistral', 'sdxl'],
     'faq': [('Is Whisper free?', 'Haan, Whisper open-source hai aur GitHub repository se use karne ke liye free hai.'),
             ('How many languages does Whisper support?', 'Whisper speech-to-text transcription ke liye 99 se zyada languages support karta hai.')]},
]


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



# ─── Blog metadata ───────────────────────────────────────────────────────────
# The old template emitted the same sentence for all 28 guides:
#   "Step-by-step guide to X in 2026 with tips, best practices, ..."
# which produced 28 near-identical meta descriptions. Each description is now
# built from that tool's own unique facts, so no two pages read alike.
_GUIDE_ANGLES = {
    'kling-ai': 'What 66 daily credits actually gets you, what each scene costs, and where Kling falls short.',
    'veo-3': 'How to get a usable free render from Veo 3, and the credit maths before you start.',
    'runway': 'Runway credits explained: what a free export really includes and when the trial runs out.',
    'heygen': 'Avatar quality, minute limits and the honest cost of a free HeyGen video.',
    'capcut': 'Which CapCut AI features are genuinely free, and which quietly need a subscription.',
    'leonardo-ai': 'Leonardo free tokens, what they buy, and how to stop wasting them on re-rolls.',
    'bing-image-creator': 'Bing Image Creator speed credits explained, with prompt patterns that actually work.',
    'stable-diffusion': 'Running Stable Diffusion locally for free, and the hardware you actually need.',
    'playground-ai': 'Playground free generations: model choice, token budget and export limits.',
    'adobe-firefly': 'Firefly free credits, commercial safety, and how it compares on output quality.',
    'chatgpt': 'ChatGPT free tier limits in practice, and which free alternatives close the gap.',
    'claude': 'Claude free plan limits compared with free ChatGPT and Gemini, for real workloads.',
    'gemini': 'Gemini free tier explained: upload limits, context window and where it beats rivals.',
    'perplexity': 'Perplexity free searches per day, and when a normal search engine is the better answer.',
    'huggingchat': 'HuggingChat free access, model choice, and honest limits versus hosted chatbots.',
    'suno-ai': 'Suno free credits, song length limits and commercial rights on the free tier.',
    'elevenlabs': 'ElevenLabs free character limits and how the free tier sounds compared with paid.',
    'mubert': 'Mubert free generation limits for background music and loop creation.',
    'uberduck': 'UberDuck royalty-free sound effects and what the free library does not cover.',
    'cursor': 'Cursor free requests, tab completion limits and when the free tier runs dry.',
    'codeium': 'Codeium/Windsurf free completion limits and how it compares with Copilot free.',
    'replit-ai': 'Replit free Agent credits, what a full app build actually costs in iterations.',
    'github-copilot': 'Copilot free monthly completions, chat limits and chat vs autocomplete tradeoffs.',
    'llama-3': 'Running Llama 3 locally: VRAM requirements, quantisation and expected quality.',
    'mistral': 'Mistral free API and open weights: rate limits, context length and use cases.',
    'sdxl': 'SDXL local generation, VRAM needs and why people still choose it over newer models.',
    'whisper': 'Whisper for free transcription: accuracy tiers, speed and language coverage.',
}


def _guide_description(tool):
    angle = _GUIDE_ANGLES.get(tool['slug'])
    if angle:
        return angle
    return (f"{tool['name']} explained for beginners: {tool['tagline'][0].lower()}"
            f"{tool['tagline'][1:]} What is free, what is not, and when to skip it.")


BLOGS = [
    {'slug': f"{t['slug']}-guide", 'tool_slug': t['slug'],
     'title': (f"ChatGPT Free Tier Limits and Alternatives in 2026"
               if t['slug'] == 'chatgpt' else f"How to Use {t['name']} in 2026 — Complete Guide"),
     'description': _guide_description(t),
     'category': t['category'], 'published': 'July 28, 2026', 'reading_time': '8 min read'}
    for t in TOOLS
]

CUSTOM_BLOGS = [
    {'slug': 'free-ai-tools-jaisa-chatgpt-2026',
     'title': 'Free ChatGPT Jaisa AI Tools 2026 — Practical Guide',
     'description': 'ChatGPT jaise text, image aur video tasks ke liye alternatives ko login, limits aur pricing ke saath compare karne wali Hindi guide.',
     'published': 'July 9, 2026', 'reading_time': '9 min read',
     'faqs': [
          {'q': 'Kya ChatGPT bina login ke use kar sakte hain?', 'a': 'Access aur account prompts product, region aur session ke hisaab se badal sakte hain. ChatGPT aur alternatives ko current official page par kholkar login requirement check kijiye.'},
          {'q': 'Sabse accha free AI tool India ke liye kaunsa hai?', 'a': 'Ek universal answer nahi hai. Apna task, current free allowance, language quality, account requirement aur data terms compare karke chuniye.'},
          {'q': 'Kya free AI tools safe hain use karne ke liye?', 'a': 'Kisi hosted service ko automatically safe na maaniye. Privacy policy, account settings aur data-sharing terms padhein; sensitive information upload na karein.'},
         {'q': 'AI tools se paisa kaise kama sakte hain?', 'a': 'Content writing, image generation, aur video editing mein AI tools use karke freelancing ya apna blog/YouTube channel bana sakte hain.'},
     ]},
    {'slug': 'claude-fable-5-free-hindi',
     'title': 'Claude Fable 5 Free Kaise Use Kare? Last Day Guide',
     'description': 'Claude Fable 5 ka free access khatam ho raha hai. Jaaniye kaise use karein, kya options hain aur free access khatam hone ke baad kya karein.',
     'published': 'July 12, 2026', 'reading_time': '5 min read', 'faqs': []},
    {'slug': 'claude-code-free-trial-kaise-le',
     'title': 'Claude Code Free Trial 2026 — Bina Card Hindi Guide',
     'description': 'Claude Code free mein kaise use karein: claude.ai free plan, $5 free API credits, aur open-source maintainers ke liye 6 mahine free Max plan ki poori Hindi guide.',
     'published': 'July 13, 2026', 'reading_time': '7 min read',
     'faqs': [
         {'q': 'Claude Code bilkul free hai kya?', 'a': 'Claude.ai ke free plan mein Claude Code limited daily messages ke saath mil jata hai.'},
         {'q': 'Naye API account mein kitne free credits milte hain?', 'a': 'Naye Anthropic API account ko lagbhag $5 free credits milte hain, jo 14 din baad expire ho jaate hain.'},
         {'q': 'Open-source maintainers ke liye kya special offer hai?', 'a': '5000+ stars ya 1M+ downloads wale maintainers ko 6 mahine ka Max 20x plan free milta hai.'},
     ]},
    {'slug': 'glm-5-2-free-api-key-hindi',
     'title': 'GLM 5.2 Free API Key Kaise Banaye 2026 — Hindi Guide',
     'description': 'GLM 5.2 aur GLM-4.5-Flash ki free API key kaise banaye. z.ai aur bigmodel.cn dono platforms ka step-by-step tarika Hindi mein samjhaaya gaya hai.',
     'published': 'July 13, 2026', 'reading_time': '6 min read',
     'faqs': [
         {'q': 'GLM 5.2 bilkul free hai kya?', 'a': 'Poora GLM 5.2 model paid hai, lekin GLM-4.5-Flash aur GLM-4.7-Flash permanently free hain z.ai par.'},
         {'q': 'z.ai aur bigmodel.cn mein kya farak hai?', 'a': 'z.ai global users ke liye hai, jabki bigmodel.cn Zhipu ka China-focused platform hai jo 20M free tokens deta hai.'},
         {'q': 'GLM API OpenAI jaisi hi hai kya?', 'a': 'Haan, GLM ka API OpenAI-compatible hai, sirf base_url aur model name change karna hota hai.'},
     ]},
    {'slug': 'nvidia-free-ai-model-kaise-use-kare',
     'title': 'NVIDIA Free AI Models 2026 — build.nvidia.com Guide',
     'description': 'NVIDIA ke free AI models (Llama, DeepSeek, Sarvam) kaise use karein bina card ke. build.nvidia.com se free API credits lene ka poora Hindi tarika.',
     'published': 'July 13, 2026', 'reading_time': '6 min read',
     'faqs': [
         {'q': 'build.nvidia.com par kitne free credits milte hain?', 'a': 'Signup karte hi lagbhag 1,000 free inference credits milte hain, request par 5,000 tak badh sakte hain.'},
         {'q': 'Kya NVIDIA API OpenAI jaisa hi hai?', 'a': 'Haan, NVIDIA NIM API OpenAI-compatible hai, existing code ko thoda change karke chala sakte hain.'},
         {'q': 'India ke liye koi special model hai?', 'a': 'Haan, Sarvam-M model specifically Indian languages ke liye optimize kiya gaya hai.'},
     ]},
    {'slug': 'puterjs-free-ai-bina-api-key',
     'title': 'Puter.js Se Free AI Kaise Use Kare Bina API Key 2026',
     'description': 'Puter.js ek unique free AI library hai jisme kabhi API key ki zaroorat nahi padti. 400+ models free use karne ka tarika Hindi mein samjhaaya gaya hai.',
     'published': 'July 13, 2026', 'reading_time': '5 min read',
     'faqs': [
         {'q': 'Puter.js free kaise hai?', 'a': 'Puter.js User Pays model par chalta hai — visitor ka usage uske apne free Puter account se cover hota hai.'},
         {'q': 'Kya production website mein use kar sakte hain?', 'a': 'Haan, ye ek stable library hai. Bas end-user ko pehli baar free Puter account banana padta hai.'},
         {'q': 'Puter.js se kaunse AI models milte hain?', 'a': 'GPT-5.x, Claude, Gemini, DeepSeek, Qwen, Llama sahit 400+ models text, image aur speech ke liye.'},
     ]},
]

# The six July posts were description + FAQs only. Each now has an authored
# Markdown body in content/blog/, so publish_post.py renders them and this
# fallback generator is never reached. THIN_CUSTOM_BLOGS is kept empty: a post
# added here without a .md source would still render as a stub, so the safety
# net stays in place but currently excludes nothing.
THIN_CUSTOM_BLOGS = set()


COMMON_NAV_LINKS = [
    {'href': '/', 'label': 'Home'},
    {'href': '/cv-builder/', 'label': 'CV Builder'},
    {'href': '/pages/video-tools', 'label': 'Video'},
    {'href': '/pages/image-tools', 'label': 'Image'},
    {'href': '/pages/text-tools', 'label': 'Text'},
    {'href': '/pages/audio-tools', 'label': 'Audio'},
    {'href': '/pages/code-tools', 'label': 'Code'},
    {'href': '/pages/models-tools', 'label': 'Models'},
    {'href': '/pages/blog', 'label': 'Blog'},
    {'href': '/pages/search', 'label': 'Search'},
]

POLICY_PAGES = [
    {'slug': 'privacy-policy', 'title': 'Privacy Policy', 'filename': 'privacy-policy.html',
     'meta_title': 'Privacy Policy — MuftAI AI Tools Directory',
     'meta_desc': 'Read MuftAI privacy policy. Learn how we handle data, cookies, and third-party links on our free AI tools directory.',
      'summary': 'What data MuftAI touches, what it deliberately does not, and how to reach us about it.',
      'summary_hi': 'Hindi mein: MuftAI par koi account nahi, koi data store nahi hota. CV Builder aapke browser me chalta hai, humare server par nahi.',
     'content': '<h2>Information We Collect</h2><p>MuftAI is a static informational website. We do not require user accounts or collect personal information directly. When you visit our site, standard web server logs may record your IP address, browser type, and pages visited.</p><h2>Cookies and Analytics</h2><p>We use cookies for site functionality and may use analytics services (such as Google Analytics) to understand traffic patterns. You can control cookie preferences through your browser settings or our cookie consent banner.</p><h2>Third-Party Links</h2><p>MuftAI links to external AI tool providers. Each provider has its own privacy policy and data practices. We recommend reviewing their policies before sharing personal information.</p><h2>Advertising</h2><p>We may display advertisements through Google AdSense. These services may use cookies to serve relevant ads. See Google privacy policy for details.</p><h2>Data Security</h2><p>Our site is served over HTTPS via Cloudflare Pages. We do not store user data on our servers. All tool recommendations and guides are publicly available information.</p><h2>Children Privacy</h2><p>MuftAI is not directed at children under 13. We do not knowingly collect information from minors.</p><h2>Changes to This Policy</h2><p>We may update this policy periodically. Changes will be reflected on this page with an updated date.</p><p><strong>Last updated:</strong> September 2026</p>'},
    {'slug': 'terms', 'title': 'Terms of Service', 'filename': 'terms.html',
     'meta_title': 'Terms of Service — MuftAI AI Tools Directory',
     'meta_desc': 'Terms and conditions for using MuftAI free AI tools directory. Understand your rights, limitations, and usage guidelines.',
      'summary': 'The rules for using MuftAI, what we do and do not promise, and where liability sits.',
      'summary_hi': 'Hindi mein: site padhna free hai, hum koi tool bechte nahi. Information dated snapshot hai, guarantee nahi.',
     'content': '<h2>Acceptance of Terms</h2><p>By accessing MuftAI, you agree to these terms. If you do not agree, please do not use the site.</p><h2>Nature of Service</h2><p>MuftAI is an informational directory that lists free AI tools with guides, comparisons, and reviews. We do not host, operate, or control any of the AI tools listed. All tool access is provided through their respective official websites.</p><h2>Accuracy of Information</h2><p>We strive to keep our guides and tool listings accurate and up-to-date. However, free tier limits, features, and availability may change without notice. Always verify details on official provider websites before making decisions.</p><h2>Intellectual Property</h2><p>All original content on MuftAI (guides, reviews, comparisons) is owned by MuftAI. Tool names, logos, and trademarks belong to their respective owners.</p><h2>Limitation of Liability</h2><p>MuftAI is provided as-is without warranties. We are not responsible for any losses arising from the use of listed tools or reliance on our content.</p><h2>External Links</h2><p>Our site contains links to third-party websites. We are not responsible for their content, privacy practices, or terms of service.</p><h2>Modifications</h2><p>We reserve the right to modify these terms at any time. Continued use of MuftAI constitutes acceptance of updated terms.</p><p><strong>Last updated:</strong> September 2026</p>'},
    {'slug': 'disclaimer', 'title': 'Disclaimer', 'filename': 'disclaimer.html',
     'meta_title': 'Disclaimer — MuftAI AI Tools Directory',
     'meta_desc': 'Important disclaimer for MuftAI. Understand the limitations of our AI tool recommendations, guides, and directory listings.',
      'summary': 'The honest limits of a free directory: snapshots, not guarantees, and always verify on the official site.',
      'summary_hi': 'Hindi mein: har free-tier figure ek dated snapshot hai, guarantee nahi. Har page par "Last verified" date hai.',
     'content': '<h2>General Disclaimer</h2><p>The information provided on MuftAI is for general informational purposes only. We make no representations or warranties about the accuracy, completeness, or reliability of any content.</p><h2>No Professional Advice</h2><p>MuftAI content does not constitute professional, legal, financial, or technical advice. Always consult qualified professionals for specific decisions.</p><h2>AI Tool Recommendations</h2><p>Our tool recommendations are based on publicly available information about free tiers and features. Tool availability, pricing, and capabilities may change at any time. We encourage users to verify all details on official provider websites.</p><h2>Affiliate Relationships</h2><p>Some links on MuftAI may be affiliate links. This does not affect our editorial independence or the accuracy of our reviews. See our <a href="/pages/affiliate-disclosure">Affiliate Disclosure</a> for details.</p><h2>Use at Your Own Risk</h2><p>Use of any AI tool listed on MuftAI is at your own risk. We are not responsible for any outcomes resulting from the use of recommended tools.</p><p><strong>Last updated:</strong> September 2026</p>'},
    {'slug': 'cookie-policy', 'title': 'Cookie Policy', 'filename': 'cookie-policy.html',
     'meta_title': 'Cookie Policy — MuftAI AI Tools Directory',
     'meta_desc': 'Learn about the cookies MuftAI uses for site functionality, analytics, and advertising. Manage your cookie preferences.',
      'summary': 'The cookies MuftAI actually sets, why each one exists, and how to refuse them.',
      'summary_hi': 'Hindi mein: MuftAI sirf do kaam ke cookies lagata hai — consent yaad rakhna aur search history. Tracking cookies Google AdSense lagata hai.',
     'content': '<h2>What Are Cookies</h2><p>Cookies are small text files stored on your device when you visit a website. They help improve your browsing experience and provide site functionality.</p><h2>Cookies We Use</h2><p><strong>Essential cookies:</strong> Required for basic site functionality like cookie consent preferences and navigation.</p><p><strong>Analytics cookies:</strong> Help us understand how visitors interact with MuftAI using services like Google Analytics. These cookies collect anonymous usage data.</p><p><strong>Advertising cookies:</strong> Used by Google AdSense to display relevant advertisements. These may track browsing activity across websites.</p><h2>Managing Cookies</h2><p>You can control cookies through your browser settings. Most browsers allow you to block or delete cookies. Note that blocking essential cookies may affect site functionality.</p><h2>Third-Party Cookies</h2><p>Some cookies are set by third-party services (Google Analytics, Google AdSense). These services have their own privacy and cookie policies.</p><h2>Updates</h2><p>We may update this cookie policy as our practices change. Check this page periodically for updates.</p><p><strong>Last updated:</strong> September 2026</p>'},
    {'slug': 'editorial-policy', 'title': 'Editorial Policy', 'filename': 'editorial-policy.html',
     'meta_title': 'Editorial Policy — MuftAI AI Tools Directory',
     'meta_desc': 'How MuftAI selects, reviews, and updates AI tool listings. Our commitment to accuracy, fairness, and editorial independence.',
      'summary': 'How a tool earns a MuftAI listing, how we verify free-tier claims, and how to get one corrected.',
      'summary_hi': 'Hindi mein: chaar sharte — aaj reachable free tier, ek sentence me limit, asal free path, aur working documentation.',
     'content': '<h2>Our Mission</h2><p>MuftAI aims to be the most useful and accurate directory of free AI tools. We help creators, developers, and teams discover tools that actually work without a credit card. This page explains exactly how a tool gets listed, so you can hold us to it.</p><h2>What earns a listing</h2><p>Four things, and all four must be true:</p><ul class="list-panel"><li><strong>A free tier that is reachable today.</strong> Not a trial that has already ended, and not a trial that needs a card you do not have.</li><li><strong>A limit we can describe in one sentence.</strong> If the free allowance is too vague to state, we cannot help a reader make a decision, so we do not list it.</li><li><strong>A real free tier, not an advertisement for one.</strong> Some "free" tiers exist only to lead into a paid flow. We check where the free path actually leads.</li><li><strong>Working documentation.</strong> If a provider cannot explain its own product, that is a signal we take seriously.</li></ul><h2>How we verify a free-tier claim</h2><p>The process is deliberately boring, because boring is what reliable looks like:</p><ol class="list-panel"><li>We read the provider\'s own pricing and help pages, not third-party summaries. Where those disagree with marketing copy, we follow the pricing page.</li><li>We record the figure we found, and we date it.</li><li>Where a number comes from the provider\'s own marketing rather than independent testing, we attribute it instead of asserting it. You will see the difference on the page.</li><li>Where we could not verify something, we say the page could not confirm it, rather than quietly dropping the claim or quietly keeping it.</li></ol><h2>What "Last verified" means, and what it does not</h2><p>Every listing carries a <strong>Last verified</strong> date. It means we checked the provider\'s public information on that date. It does not mean the figure is guaranteed on the following day, and it does not mean the tool will keep that allowance.</p><p>Free tiers in this category change often — sometimes quietly. Treat every figure as a snapshot and confirm on the official site before you rely on it, especially before you spend money on a paid plan.</p><h2>What we will not list</h2><ul class="list-panel"><li>Tools whose free tier is permanently expiring trial language with no free path afterwards.</li><li>Tools that require a payment method to receive a free tier, without that being stated plainly on the provider\'s own page.</li><li>Anything we cannot find an official source for. We would rather have a shorter directory than a longer one built on guesses.</li></ul><h2>Editorial independence</h2><p>Advertising and affiliate relationships do not decide what we list or what we conclude. Some outbound links earn us a commission, and our <a href="/pages/affiliate-disclosure">affiliate disclosure</a> explains exactly how that works. A paid plan never becomes a "free" listing because it pays us.</p><h2>Corrections</h2><p>If a listing is wrong or out of date, tell us and we will fix it. Use the <a href="/pages/contact">contact page</a> and include the page URL plus what you are seeing on the official site. We treat pricing errors as priority, because a wrong price costs readers actual money.</p><h2>AI-assisted content</h2><p>AI assists with drafting, formatting and structure. It does not make editorial decisions, verify claims, or decide which tools we recommend. Our <a href="/pages/ai-content-disclosure">AI content disclosure</a> sets out the detail, and every article carries a named author.</p><p><strong>Last updated:</strong> September 2026</p>'},
    {'slug': 'ai-content-disclosure', 'title': 'AI Content Disclosure', 'filename': 'ai-content-disclosure.html',
     'meta_title': 'AI Content Disclosure — MuftAI AI Tools Directory',
     'meta_desc': 'How MuftAI uses AI in content creation. Our transparent approach to AI-assisted writing, fact-checking, and editorial review.',
      'summary': 'Exactly where AI assists in our writing, where it does not, and who checks the output.',
      'summary_hi': 'Hindi mein: AI drafting aur formatting me madad karta hai. Editorial faisla aur verification AI nahi karta.',
     'content': '<h2>Our Approach to AI Content</h2><p>MuftAI uses AI tools as part of our content creation workflow. We believe in transparency about how AI is used on our site.</p><h2>What AI Helps With</h2><p>AI assists with: initial draft generation for tool descriptions and guides, structuring and formatting content, grammar and style improvements, and generating code examples and technical explanations.</p><h2>Human Oversight</h2><p>All AI-generated content is reviewed and edited by our editorial team. We verify factual claims, check tool availability and pricing, ensure accuracy of technical details, and maintain consistent quality and tone.</p><h2>What We Do Not Use AI For</h2><p>AI does not make editorial decisions about which tools to recommend or how to rate them. Our tool evaluations are based on genuine research and testing.</p><h2>Continuous Improvement</h2><p>We regularly review our AI content practices and update this disclosure as our processes evolve.</p><p><strong>Last updated:</strong> September 2026</p>'},
    {'slug': 'affiliate-disclosure', 'title': 'Affiliate Disclosure', 'filename': 'affiliate-disclosure.html',
     'meta_title': 'Affiliate Disclosure — MuftAI AI Tools Directory',
     'meta_desc': 'MuftAI affiliate disclosure. How affiliate links work on our site and our commitment to honest, unbiased AI tool reviews.',
      'summary': 'Some outbound links pay us a commission. Here is what that does and does not change.',
      'summary_hi': 'Hindi mein: kuch links affiliate hain. Isse ranking nahi badalti — jo tool free nahi hai wahan hum "free nahi" likhte hain.',
     'content': '<h2>Affiliate Relationships</h2><p>MuftAI may participate in affiliate programs with some AI tool providers. This means we may earn a commission if you sign up for a paid plan through our links.</p><h2>How This Affects Our Content</h2><p>Affiliate relationships do not influence our tool recommendations, ratings, or reviews. We recommend tools based on their merit, free tier quality, and usefulness to our audience.</p><h2>Transparency</h2><p>We strive to clearly identify affiliate links where applicable. Our primary goal is to help users find the best free AI tools, regardless of affiliate opportunities.</p><h2>Free Tool Focus</h2><p>MuftAI primarily focuses on free tiers and free tools. We do not prioritize paid tools over free alternatives for affiliate revenue.</p><p><strong>Last updated:</strong> September 2026</p>'},
    {'slug': 'copyright-notice', 'title': 'Copyright Notice', 'filename': 'copyright-notice.html',
     'meta_title': 'Copyright Notice — MuftAI AI Tools Directory',
     'meta_desc': 'Copyright information for MuftAI content, guides, and original material. Learn about permitted use and DMCA procedures.',
      'summary': 'Who owns what on MuftAI, what is fair to quote, and what is not.',
      'summary_hi': 'Hindi mein: chhota quote sahi attribution ke saath allowed hai, poora article nahi. Tool ke naam unke owners ke hain.',
     'content': '<h2>Copyright Ownership</h2><p>All original content on MuftAI, including guides, reviews, comparisons, and original graphics, is copyright MuftAI 2026. All rights reserved.</p><h2>Third-Party Trademarks</h2><p>Tool names, logos, and trademarks mentioned on MuftAI belong to their respective owners. Their use on our site is for informational purposes only and does not imply endorsement.</p><h2>Permitted Use</h2><p>You may share links to MuftAI content and quote brief excerpts with proper attribution. Reproducing substantial portions of our content without permission is not allowed.</p><h2>DMCA</h2><p>If you believe content on MuftAI infringes your copyright, please see our <a href="/pages/dmca">DMCA Policy</a> for takedown procedures.</p><p><strong>Last updated:</strong> September 2026</p>'},
    {'slug': 'dmca', 'title': 'DMCA Policy', 'filename': 'dmca.html',
     'meta_title': 'DMCA Policy — MuftAI AI Tools Directory',
     'meta_desc': 'DMCA takedown policy for MuftAI. How to report copyright infringement and our process for handling DMCA notices.',
      'summary': 'How to file a takedown notice with us, and what happens after you do.',
      'summary_hi': 'Hindi mein: notice me copyrighted work, URL, contact info, good-faith statement aur signature hona chahiye.',
     'content': '<h2>DMCA Compliance</h2><p>MuftAI respects intellectual property rights and complies with the Digital Millennium Copyright Act (DMCA).</p><h2>Filing a DMCA Notice</h2><p>If you believe content on MuftAI infringes your copyright, please provide: identification of the copyrighted work, the URL of the infringing content, your contact information, a statement of good faith belief, and your physical or electronic signature.</p><h2>Response Process</h2><p>Upon receiving a valid DMCA notice, we will: promptly review the claim, remove or disable access to the infringing content, notify the content provider if applicable, and document the takedown for our records.</p><h2>Counter-Notification</h2><p>If you believe content was removed in error, you may file a counter-notification with the required legal information.</p><h2>Contact</h2><p>Send DMCA notices to our designated agent via the contact information on our <a href="/pages/contact">Contact</a> page.</p><p><strong>Last updated:</strong> September 2026</p>'},
    {'slug': 'accessibility', 'title': 'Accessibility Statement', 'filename': 'accessibility.html',
     'meta_title': 'Accessibility Statement — MuftAI AI Tools Directory',
     'meta_desc': 'MuftAI commitment to web accessibility. Learn about our WCAG compliance efforts and how to report accessibility issues.',
      'summary': 'The accessibility bar MuftAI holds itself to, and how to report a barrier.',
      'summary_hi': 'Hindi mein: hum WCAG 2.1 Level AA target karte hain. Koi barrier ho to contact page par report kijiye.',
     'content': '<h2>Our Commitment</h2><p>MuftAI is committed to making our website accessible to all users, including those with disabilities. We aim to conform to WCAG 2.1 Level AA guidelines.</p><h2>Accessibility Features</h2><p>Our site includes: semantic HTML structure for screen readers, keyboard navigation support, sufficient color contrast ratios, responsive design for all device sizes, descriptive alt text for images, ARIA labels for interactive elements, and skip navigation links.</p><h2>Known Limitations</h2><p>Some third-party content (advertisements, embedded widgets) may not fully meet accessibility standards. We continuously work to improve accessibility across the site.</p><h2>Reporting Issues</h2><p>If you encounter accessibility barriers on MuftAI, please contact us through our <a href="/pages/contact">Contact</a> page. We take all accessibility feedback seriously and will work to address issues promptly.</p><h2>Testing</h2><p>We regularly test our site with screen readers, keyboard-only navigation, and automated accessibility tools.</p><p><strong>Last updated:</strong> September 2026</p>'},
]

CUSTOM_APP_PAGES = [
    {'path': 'cv-builder/', 'title': 'Free CV Builder'},
    # The four sub-guides are generated by 08b_cv_pages.py with full metadata,
    # schema, images and cross-links, so they are no longer registered here.
]

EXTRA_PAGES = [
    {'path': 'pages/contact.html', 'title': 'Humein contact kijiye',
     'meta_title': 'Contact MuftAI — Report a Wrong Free Tier or Claim a Listing',
     'description': 'Report a wrong free-tier figure, request a correction, suggest a tool, or ask about a listing on MuftAI. We prioritise pricing errors.',
     'intro': 'Galat free-tier figure, koi missing tool, ya koi tooti hui link — yahan bataiye. Hum teen '
              'tarah ki report par kaam karte hain, aur pricing wali sabse pehle.',
     'caption': 'MuftAI contact page — galat free-tier figure, missing tool ya page ki galti kaise report karein.',
     'content':
      '<h2>Kis cheez ki report karein</h2>'
      '<p>Teen cheezein hain jo hum sabse seriously lete hain, aur teeno mein aapka seedha faayda hai:</p>'
      '<ul class="list-panel">'
      '<li><strong>Galat free-tier figure.</strong> Humne kisi tool par number likha hai jo provider ke apne pricing page se alag hai. Ye sabse urgent hai, kyunki galat price se aapka paisa nuksaan hota hai.</li>'
      '<li><strong>Tool missing hai.</strong> Aapko ek free AI tool mila hai jo humne list nahi kiya. Bataiye, hum check karenge.</li>'
      '<li><strong>Page ki galti.</strong> Link toota hua hai, figure galat hai, ya kuch aisa jo is list se baat karta ho.</li>'
      '</ul>'
      '<h2>Report karne ke liye kya bhejein</h2>'
      '<p>Teen cheezein bhejne se report turant actionable ban jaati hai:</p>'
      '<ol class="list-panel">'
      '<li><strong>Page ka URL</strong> — jaise <code>muftai.pages.dev/tools/kling-ai</code></li>'
      '<li><strong>Jo galat hai</strong> — "free credits 66 hain, official page par 30 likha hai" jaisa</li>'
      '<li><strong>Official page par kya likha hai</strong> — link ke saath, taaki hum khud dekh sakein</li>'
      '</ol>'
      '<h2>Sabse aasan tarika: feedback form</h2>'
      '<p>Har page par neeche ek <strong>Feedback</strong> button hai, aur footer me bhi '
      '<em>Found a mistake or a problem? Send feedback</em> likha hota hai. Wahan form '
      'bhar dijiye — message seedha site owner ke inbox me chali jaati hai. Login ki '
      'zaroorat nahi, aur kuch bhi save nahi hota. Galat free-tier figure ho toh '
      'type <em>Wrong information</em> chuniye. <a href="/pages/feedback">Feedback '
      'page par poori form</a> bhi hai.</p>'
      '<h2>Email kahan hai</h2>'
      f'<p>Is page par jo email address likha hai, wahi sahi hai. Hum {CONTACT_EMAIL} par '
      'sunte hain. Yeh abhi ek placeholder address hai — live domain par apna asli contact '
      'email daal lijiye, warna reader mail nahi kar paayega.</p>'
      '<h2>Response time</h2>'
      '<p>Hum 48 ghante ke andar reply karne ki koshish karte hain. Pricing error me hum '
      'priority dete hain, kyunki wahan delay ka nuksaan reader ko hota hai, humein nahi.</p>'
      '<h2>Jo hum nahi kar sakte</h2>'
      '<ul class="list-panel">'
      '<li><strong>Paid placement nahi.</strong> Hum kisi tool ko paid ranking nahi dete. Agar aap paid placement chahte hain, toh hum mana kar denge — aur yehi reason hai ki hamari ranking independent hai.</li>'
      '<li><strong>Bulk link nahi.</strong> Hum guest post aur link exchange ke liye khud nahi likhte. Kisi bhi commercial backlink offer par deal nahi hoga.</li>'
      '<li><strong>Legal advice nahi.</strong> Copyright ya trademark dispute me hum DMCA policy ke through process follow karte hain — <a href="/pages/dmca">DMCA policy</a> dekhiye.</li>'
      '</ul>'
      '<h2>Correction ka process</h2>'
      '<p>Report milne par hum teen cheezein karte hain: provider ka apna pricing page dobara '
      'check karte hain, figure update karte hain, aur page ka "Last verified" date update karte '
      'hain. Iska matlab hai ki har correction page par date ki tarah dikhta hai — aap dekh sakte '
      'hain ki ek claim kab theek hua.</p>'
      '<p>Detail <a href="/pages/editorial-policy">editorial policy</a> me hai.'},
]



# ─── Expanded guides ─────────────────────────────────────────────────────────
# Four guides carry real demand, so they get genuinely original long-form
# content instead of the shared skeleton. The body here is written specifically
# for each tool and is deliberately informational in intent, so it does not
# compete with the transactional /tools/<slug> page for the same query.
_EXPANDED_BODIES = {
    'kling-ai-guide': {
        'intro': (
            '<p>Kling AI is the free video generator most people meet first, and '
            'also the one most often mis-sold. Marketing calls 66 credits a '
            '"daily free allowance" as if that buys 66 videos. It does not. A '
            'single high-quality scene can consume 20 to 30 of those credits, '
            'which means the realistic free output is two or three short clips '
            'a day, not a content pipeline.</p>'
            '<p>This guide covers what a credit actually buys, how to plan a '
            'scene before you spend any, and the four settings that decide '
            'whether a render looks amateur or usable. It also covers the '
            'limits: Kling will not give you character consistency across '
            'scenes, it has no real timeline editor, and anything longer than '
            'about five seconds needs the paid tier.</p>'
        ),
        'sections': [
            ('What 66 credits really buys',
             '<p>Credit cost depends on the settings you pick. It scales with '
             'duration, resolution and which of the two quality modes you '
             'choose. A five '
             'second clip at standard quality is the cheapest thing you can '
             'render; a ten second clip at high quality can eat half your '
             'daily balance in a single generation.</p>'
             '<p>The practical consequence: before you start a project, decide '
             'how many finished clips you need, then work backwards. If you '
             'need three finished clips, you can afford roughly 90 credits of '
             'wasted attempts on top of the 66 daily ones. That budget is '
             'gone in about four or five rejected renders.</p>'
             '<p>So the single most useful habit is a pre-render checklist. '
             'Write the prompt, read it back for camera movement and subject '
             'action, and confirm the duration and quality settings before '
             'you press generate. Every wasted render is a wasted one in five '
             'of your daily attempts.</p>'),
            ('Prompt structure that survives the model',
             '<p>Kling responds to a specific four-part structure far better '
             'than to a single descriptive sentence. Use: subject, then '
             'action, then camera, then style.</p>'
             '<ul class="list-panel"><li><strong>Subject</strong> — who or '
             'what is on screen, described concretely.</li>'
             '<li><strong>Action</strong> — one clear verb. Two actions at '
             'once reliably produces a muddled result.</li>'
             '<li><strong>Camera</strong> — a single movement such as slow '
             'push in, static, or handheld follow.</li>'
             '<li><strong>Style</strong> — lighting and medium, for example '
             'soft natural light, shot on 35mm, or cinematic teal and orange.</li></ul>'
             '<p>Adjectives without action are the most common failure. '
             '"Beautiful stunning amazing video" gives Kling nothing to render. '
             '"A woman walks toward the window as morning light falls across '
             'the floor" gives it a scene.</p>'
             '<p>Keep it under about 40 words. Long prompts dilute the model '
             'rather than adding detail.</p>'),
            ('Settings that decide the result',
             '<p>Most disappointing Kling output is a settings problem, not a '
             'prompt problem. Three things matter more than anything else:</p>'
             '<ul class="list-panel"><li><strong>Duration.</strong> Shorter '
             'renders cost fewer credits and are also more coherent. If a '
             'clip looks broken, try cutting the duration in half before you '
             'change the prompt.</li>'
             '<li><strong>Mode.</strong> The higher-quality mode roughly '
             'doubles credit cost per second. Use it for your final render '
             'only — iterate in the cheaper mode.</li>'
             '<li><strong>Aspect ratio.</strong> Match it to where the video '
             'will actually live. Generating 16:9 and cropping to a vertical '
             'reel wastes frame area and often crops the subject badly.</li></ul>'),
            ('Where Kling genuinely falls short',
             '<p>Three honest limits worth knowing before you commit:</p>'
             '<ul class="list-panel"><li><strong>No character consistency '
             'across scenes.</strong> A face described the same way in two '
             'separate prompts will not reliably be the same face. This rules '
             'out multi-shot narrative work on the free tier.</li>'
             '<li><strong>No timeline editor.</strong> Kling generates a clip; '
             'it does not assemble clips. Joining scenes and adding audio '
             'happens in CapCut or similar, which is an extra step the '
             'product page does not mention.</li>'
             '<li><strong>Audio is generic.</strong> Built-in audio is '
             'placeholder-quality. If audio matters, mute it and add your own '
             'track.</li></ul>'),
             ('What one clip actually costs in credits',
              '<p>This is the number most people estimate wrong. A "video" is not '
              'a fixed unit of work — both duration and resolution push the '
              'credit cost up.</p>'
              '<table class="compare-table"><thead><tr><th>Clip</th><th>Duration</th><th>Approx credits</th></tr></thead><tbody>'
              '<tr><td>Standard quality</td><td>5 second</td><td>lowest bucket</td></tr>'
              '<tr><td>Standard quality</td><td>10 second</td><td>double the 5-second cost</td></tr>'
              '<tr><td>High quality mode</td><td>5 second</td><td>roughly double the standard-mode cost</td></tr>'
              '</tbody></table>'
              '<p>So 66 credits means two or three finished clips, not 66. That '
              'is why the budget planning above is worth doing — write two or '
              'three prompts first, then commit to a single best render.</p>'),
            ('A realistic free workflow',
             '<p>Day one: write three prompts, not ten. Render each at low '
             'quality and short duration. Pick the one that works. Day two: '
             're-render that one at final quality. Day three: assemble in an '
             'editor, add your own audio, export.</p>'
             '<p>That is roughly 40 credits for three finished clips, which '
             'fits inside one daily balance with room to spare. Trying to '
             'produce eight finished clips per day on the free tier is where '
             'people get frustrated and conclude the tool is bad.</p>'),
        ],
        'verdict': (
            '<p><strong>Who it suits:</strong> a creator making two or three '
            'short social clips a day who is comfortable writing structured '
            'prompts.</p>'
            '<p><strong>Who it does not suit:</strong> anyone needing character '
            'consistency across scenes, multi-shot narrative, or a long-form '
            'video. Those needs need Runway, Veo, or a paid Kling plan.</p>'
        ),
        'faqs': [
            ('Do 66 credits get you 66 videos?',
             'No. A single high-quality scene can consume 20 to 30 of those '
             'credits, so the realistic output is two or three clips. Plan the '
             'budget before you generate rather than after — otherwise the '
              'credits run out and you end up with no finished clip.'),
            ('How do you keep the same character across multiple scenes?',
             'You cannot, on the free tier. Two separate prompts that describe '
             'the same thing in the same way do not reliably produce the same '
             'face. Do not plan multi-shot narrative work on the free tier.'),
            ('What happens to the audio?',
             'Built-in audio is placeholder quality. If audio matters to you, '
             'mute it and add your own track. Kling generates clips; it does '
             'not assemble them, so editing is a separate step.'),
            ('What should I check before using the free tier?',
             'Decide the aspect ratio before you generate — the one the clip '
             'will actually live at — otherwise you end up cropping afterwards '
             'and the subject gets cut out. Then test on a single short scene.'),
        ],
    },

    'veo-3-guide': {
        'intro': (
            '<p>Veo 3 is the highest-quality free video model most people can '
            'access without a subscription, and that is exactly why it is '
            'worth understanding properly. The catch is that free access runs '
            'through Google AI Studio with a credit allowance that is not '
            'advertised clearly, so most people burn their allocation on test '
            'renders and run out before producing anything usable.</p>'
            '<p>This guide covers how the free credit system actually behaves, '
            'how to structure prompts for a model this good, and the cases '
            'where a free Veo render is genuinely the right choice versus when '
            'you should spend money elsewhere.</p>'
        ),
        'sections': [
            ('How free Veo access actually works',
             '<p>Veo 3 runs inside Google AI Studio. You sign in with a Google '
             'account, and your free tier comes with a limited generation '
             'allowance. The allowance is small enough that wasting two or '
             'three attempts on a bad prompt ends your productive session.</p>'
             '<p>The important behavioural detail: the allowance is per day, it '
             'does not accumulate, and unused credits do not roll over. If you '
             'do not use them, they are gone. There is no point in saving '
             'them up.</p>'
             '<p>Because there is no published per-render cost, the only '
             'reliable strategy is to treat every render as if it were your '
             'last. That sounds extreme, and for a small allowance it is '
             'correct.</p>'),
            ('Prompting a frontier model',
             '<p>Veo 3 is a different class of model from the free-tier '
             'generators. It follows a rich scene description, including '
             'camera language, lighting and atmosphere, far more literally. '
             'That means vagueness is punished more than usual.</p>'
             '<p>A structure that works reliably: establish the shot, place '
             'the subject, describe motion, then state the mood and lighting. '
             'Keep each part to a sentence.</p>'
             '<p><em>Weak:</em> "a car in the city".</p>'
             '<p><em>Strong:</em> "A slow tracking shot follows a red sports '
             'car through rain-slick downtown streets at night. Neon signage '
             'reflects in the wet asphalt. Shallow depth of field, '
             'cinematic, moody blue and amber palette."</p>'
             '<p>The second version is not longer for its own sake. Each '
             'clause maps to something the model can actually render.</p>'),
             ('What the free allowance actually gives you',
              '<table class="compare-table"><thead><tr><th>What it means</th><th>What the free tier does</th></tr></thead><tbody>'
              '<tr><td>Unmetered generation</td><td>No — there is an allowance, and it is small</td></tr>'
              '<tr><td>Rolling over</td><td>No. Unused allowance does not carry to the next day</td></tr>'
              '<tr><td>Queue and availability</td><td>No guarantee; it varies by region and load</td></tr>'
              '<tr><td>Fine control</td><td>None — no timeline, layering or keyframe control</td></tr>'
              '</tbody></table>'
              '<p>Two things matter more than all of that. First, the allowance '
              'does not accumulate day to day, so there is nothing to gain by '
              'saving credits back. Second, the allowance you are given can '
              'change, so do not plan a large project around it.</p>'),
            ('Audio, and why it changes the verdict',
             '<p>Veo 3 generates synchronized audio alongside video. This is '
             'the single biggest practical difference from Kling and Runway, '
             'and it is under-discussed.</p>'
             '<p>For a short scene needing a footstep, a door, or one line of '
             'ambient sound, free Veo gives you something usable. That removes '
             'a whole editing step. For anything longer, the generated audio '
             'tends to drift, and you will still replace it.</p>'
             '<p>Decide early whether you are using Veo for its picture or its '
             'sound. The prompting approach differs.</p>'),
            ('Where Veo 3 is not worth it',
             '<p>Being honest about the free tier:</p>'
             '<ul class="list-panel"><li><strong>It is a small allowance.</strong> '
             'Not a daily production budget. Plan around it.</li>'
             '<li><strong>Queue and availability vary.</strong> Free access to '
             'capability models is not guaranteed and can be restricted by '
             'region.</li>'
             '<li><strong>No fine control.</strong> There is no timeline, no '
             'layering, and no keyframe control. If you need precise timing, '
             'this is the wrong tool.</li></ul>'
             '<p>If your project is one hero clip of five seconds, Veo 3 on the '
             'free tier is the best quality-per-rupee option available. If it '
             'is a series of twelve clips, it is not — you will exhaust the '
             'allowance and have nothing to show.</p>'),
        ],
        'verdict': (
            '<p><strong>Who it suits:</strong> someone who needs one or two '
            'high-quality hero clips with usable audio, and is willing to '
            'research the prompt before spending an attempt.</p>'
            '<p><strong>Who it does not suit:</strong> high-volume creators, '
            'and anyone who needs a timeline or predictable render duration.</p>'
        ),
        'faqs': [
            ('Is free Veo 3 access really unlimited?',
             'No. There is an allowance, and it is small. Unused credits do '
             'not accumulate to the next day, so there is no benefit in leaving '
             'them unspent.'),
            ('How many videos does the free plan actually produce?',
             'The allowance can change, and it is not guaranteed. Check the '
             'provider\'s official pricing page before you sign up.'),
            ('Is the audio actually usable?',
             'In a short scene, yes — one footstep, one door, one line of '
             'ambient sound is usable work, and it saves an editing step. In a '
             'longer video the audio drifts and you will replace it anyway. '
             'Decide early whether you are using Veo for the picture or for the '
             'sound, because the prompting is different.'),
            ('Is there any fine control?',
             'No. No timeline, no layering, no keyframe control. If you need '
             'exact timing, this is the wrong tool.'),
        ],
    },

    'chatgpt-guide': {
        'intro': (
            '<p>The useful question about ChatGPT\'s free tier is no longer '
            '"is it free" — it is what the free version can actually do, and '
            'where a free alternative does the same job better. The answer '
            'changes every few months, which is why the numbers below carry a '
            'verification date rather than a claim to be permanent '
            'fact.</p>'
            '<p>This guide covers what you get without paying, the tasks where '
            'the free tier hits a wall, and the free alternatives worth using '
            'for each of those tasks.</p>'
        ),
        'sections': [
            ('What the free tier is genuinely good for',
             '<p>Free ChatGPT handles the majority of everyday work well: '
             'drafting and rewriting text, summarising long documents, '
             'explaining a concept, brainstorming, simple data cleanup, and '
             'short code snippets in common languages.</p>'
             '<p>For these, the free tier is not a compromise worth optimising '
             'around. Sign in and start working.</p>'
             '<p>It is also the best free option for image generation at time '
             'of writing, and it handles file uploads, which most free '
             'alternatives still do not.</p>'),
            ('Where the free tier hits a wall',
             '<p>Three limits come up repeatedly:</p>'
             '<ul class="list-panel"><li><strong>Message caps.</strong> OpenAI '
             'caps free usage per rolling window. The cap varies by model and '
             'is not always published, so treat any figure you read as '
             'approximate and check in-product.</li>'
             '<li><strong>Peak-time fallback.</strong> When demand is high, '
             'OpenAI routes free users to a smaller model. You will notice a '
             'quality drop exactly when you are busiest.</li>'
             '<li><strong>Advanced modes are paid.</strong> Deeper reasoning, '
             'larger context and the strongest models sit behind a '
             'subscription.</li></ul>'
             '<p>The practical response is not to fight the cap. It is to know '
             'which alternative covers the task you keep hitting it on.</p>'),
            ('Free alternatives, matched to the task',
             '<p>Rather than a generic list, here is what to switch to for '
             'specific gaps:</p>'
             '<table class="compare-table"><thead><tr><th>If you need</th>'
             '<th>Try first</th><th>Why</th></tr></thead><tbody>'
             '<tr><td>Long document reasoning</td><td>Gemini</td>'
             '<td>Very large context window on the free tier</td></tr>'
             '<tr><td>Answer with sources</td><td>Perplexity</td>'
             '<td>Built for retrieval rather than recall, so it cites</td></tr>'
             '<tr><td>Open models, no account</td><td>HuggingChat</td>'
             '<td>No signup, wide model choice, good for experimentation</td></tr>'
             '<tr><td>Coding help</td><td>Codeium or Copilot</td>'
             '<td>Purpose-built for code context, free monthly quotas</td></tr>'
             '<tr><td>Long-form drafting</td><td>Claude free tier</td>'
             '<td>Longer coherent output on prose-heavy work</td></tr>'
             '</tbody></table>'
             '<p>Switching tools on a specific task is far more effective than '
             'trying to do everything in one place.</p>'),
            ('A note on privacy',
             '<p>Free tiers across this category generally train on your '
             'conversations by default, and the setting to opt out is usually '
             'buried in account settings rather than surfaced at signup.</p>'
             '<p>Before pasting anything sensitive, check the data controls in '
             'the account settings of whichever tool you are using, and prefer '
             'a local model such as Llama or Mistral through Ollama for '
             'anything you would not paste into a search box.</p>'
             '<p>For the local option, see our <a href="/pages/blog/ollama-local-ai-models-free-hindi">'
             'Hindi guide on running Llama, Mistral and other open models offline with Ollama</a>, '
             'and the <a href="/pages/models-tools">open models category</a> for the full list.</p>'),
        ],
        'verdict': (
            '<p><strong>Who it suits:</strong> almost everyone, as a default '
            'starting point for text work, image generation and file handling.</p>'
            '<p><strong>Who it does not suit:</strong> anyone whose work '
            'regularly hits the message cap, or who cannot use a hosted tool '
            'for confidential material.</p>'
        ),
        'faqs': [
            ('Is free ChatGPT as good as the paid plan?',
             'No. The free tier is enough for everyday work — drafting, '
             'summarising, explaining, short code snippets. What improves on '
             'the paid tier is deeper reasoning and a larger context, and '
             'neither is needed for most daily work.'),
            ('What should I do when I hit the limit?',
             'Pick a free alternative for the same task rather than depending '
             'on one tool. For long documents try Gemini, for answers with '
             'sources try Perplexity, and for coding pick a free coding '
             'assistant.'),
            ('Can I put confidential material into it?',
             'Not on a hosted tool. Account settings do carry data controls, '
             'but the cleanest route is to run a local model on your own '
             'machine. Our <a href="/pages/models-tools">open models page</a> '
             'covers the offline options.'),
            ('Can you generate images on the free plan?',
             'Yes, and file uploads work too — both features most free '
             'alternatives still do not offer. If you need images alongside '
             'text plus uploads, free ChatGPT is the easy starting point.'),
        ],
    },

    'claude-guide': {
        'intro': (
            '<p>Claude\'s free tier is genuinely competitive, but it competes '
            'on a different axis to ChatGPT. It is less capable of casual '
            'breadth and considerably better on long, structured prose. Knowing '
            'which side of that line your work falls on is the whole decision, '
            'so this guide compares them by task rather than by benchmark '
            'score.</p>'
            '<p>It also covers the free limits that actually bind, the coding '
            'use case where Claude has a real edge, and how the paid tiers '
            'compare if you do end up paying.</p>'
        ),
        'sections': [
            ('The one-sentence difference',
             '<p>ChatGPT is the broader tool; Claude is the more careful one. '
             'For short, varied, everyday requests across many topics, '
             'ChatGPT wins on range. For a single long document where the '
             'structure and the reasoning have to hold from the first paragraph '
             'to the last, Claude is usually the better tool.</p>'
             '<p>If your work is "write me a 1,500 word analysis of this '
             'quarterly report and keep every claim traceable", that is Claude '
             'territory. If it is "help me with twelve unrelated small '
             'questions today", that is ChatGPT territory.</p>'),
            ('Where Claude is measurably better',
             '<p><strong>Long coherent documents.</strong> Claude holds a '
             'through-line across a long piece of writing in a way that shows '
             'up most clearly in the final third, where weaker models tend to '
             'restart or contradict themselves.</p>'
             '<p><strong>Editing and rewriting.</strong> Given an existing '
             'draft and an instruction, Claude tends to make the requested '
             'change without rewriting unrelated parts.</p>'
             '<p><strong>Coding.</strong> For multi-file reasoning, refactoring '
             'and explaining unfamiliar code, Claude is consistently ahead of '
             'the free ChatGPT tier. See our <a href="/pages/blog/claude-code-free-trial-kaise-le">'
             'Claude Code free access guide</a> for the CLI and API side.</p>'),
            ('Free limits, honestly',
             '<p>Free Claude gives you a meaningful amount of usage, and it '
             'resets on a rolling window. Exact figures change, so verify '
             'in-product before planning around them.</p>'
             '<p>The limit that catches people is not the message count — it '
             'is that the strongest reasoning modes sit behind a paid plan. On '
             'free you get good writing, not the deepest analysis.</p>'
             '<p>Our <a href="/pages/blog/claude-fable-5-free-hindi">Hindi '
             'guide on Claude free access</a> covers the access options in '
             'more detail.</p>'),
             ('One job, one right tool',
              '<table class="compare-table"><thead><tr><th>Your task</th><th>What to choose</th><th>Why</th></tr></thead><tbody>'
              '<tr><td>A long document where structure and reasoning both have to hold</td><td>Claude</td><td>Long coherent output</td></tr>'
              '<tr><td>Editing or rewriting without disturbing the rest</td><td>Claude</td><td>Targeted changes</td></tr>'
              '<tr><td>Multi-file coding, refactoring, unfamiliar code</td><td>Claude</td><td>Clear edge on coding</td></tr>'
              '<tr><td>Mixed day-to-day work, file uploads, image generation</td><td>ChatGPT</td><td>The widest range</td></tr>'
              '<tr><td>A very large context in a single pass</td><td>Gemini</td><td>Context window size</td></tr>'
              '<tr><td>Material that must not leave your machine</td><td>Local model</td><td>Data stays on your own machine</td></tr>'
              '</tbody></table>'),
            ('Which to actually pick',
             '<p>A practical split:</p>'
             '<ul class="list-panel"><li><strong>Choose Claude</strong> for '
             'long documents, careful editing, code explanation, and anything '
             'where an unearned claim would be expensive.</li>'
             '<li><strong>Choose ChatGPT</strong> for breadth, file uploads, '
             'image generation, and general day-to-day help.</li>'
             '<li><strong>Choose Gemini</strong> when your context is bigger '
             'than the other two will take in one go.</li>'
             '<li><strong>Choose a local model</strong> when the material '
             'cannot leave your machine.</li></ul>'
             '<p>There is no single best free AI assistant. There is a best '
             'one for the task in front of you, and it is usually not the same '
             'tool every day.</p>'),
        ],
        'verdict': (
            '<p><strong>Who it suits:</strong> writers, researchers and '
            'developers whose work is long-form and precision-sensitive.</p>'
            '<p><strong>Who it does not suit:</strong> anyone wanting the '
            'widest possible capability set in one free tool, or deep '
            'reasoning on the strongest modes without paying.</p>'
        ),
        'faqs': [
            ('Free Claude or free ChatGPT — which one?',
             'Look at the type of work. ChatGPT has the wider range — file '
             'uploads, image generation, small everyday questions. Claude holds '
             'up better on long structured documents and on editing. Neither '
             'is the best choice for everything.'),
            ('What should I choose for the cheapest possible work?',
             'It depends on what you are doing. Both handle small routine '
             'tasks well. The real decision arrives when your work is '
             'not all one type, and then keeping both is better than committing '
             'to one.'),
            ('Can I put a confidential document into Claude?',
             'Not on a hosted tool if you need a guarantee. Run it on a local '
             'model instead and the data stays on your own machine. A cloud '
             'model is the right call when you specifically want the output to '
             'live there.'),
            ('Does the Claude free plan include everything?',
             'No. Writing quality is good on free, but the deepest reasoning '
             'sits in the paid modes. Do not plan around the free plan as if it '
             'were complete.'),
        ],
    },
}

EXPANDED_GUIDES = {k: v for k, v in _EXPANDED_BODIES.items()}


# ─── Per-tool guide bodies, written in four independent files ────────────────
# The four original expanded guides live above. The remaining 23 were written
# as separate modules so they could be drafted and reviewed in parallel without
# anyone editing this file at the same time. Every one of them replaced the
# shared ~190-word skeleton, which is the shape Google's "scaled content abuse"
# policy targets.
def _load_guide_groups():
    import importlib
    import importlib.util
    import sys
    guide_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                             'guide_content')
    merged = {}
    for name in ('group_a', 'group_b', 'group_c', 'group_d'):
        path = os.path.join(guide_dir, f'{name}.py')
        if not os.path.exists(path):
            continue
        spec = importlib.util.spec_from_file_location(f'_muftai_{name}', path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = module
        spec.loader.exec_module(module)
        merged.update(getattr(module, 'GUIDES', {}))
    return merged


EXPANDED_GUIDES.update(_load_guide_groups())

# Derived, not hand-maintained: anything without real long-form copy is noindex.
# With all 27 guides now carrying original bodies, nothing should be excluded —
# INDEXED_GUIDES is kept as the override list for future tools.
NOINDEX_GUIDES = {f"{t['slug']}-guide" for t in TOOLS
                  if f"{t['slug']}-guide" not in INDEXED_GUIDES
                  and f"{t['slug']}-guide" not in EXPANDED_GUIDES}



# ─── Markdown-authored posts ─────────────────────────────────────────────────
# generate_site.py and publish_post.py both used to own sitemap.xml,
# pages/blog.html and _redirects. publish_post.py appended to them, and
# generate_site.py rebuilt them from its own data — which did not include the
# content/blog/*.md posts. Whichever script ran last won, so a full regen
# silently dropped all 25 Hindi posts from the sitemap and the blog index.
#
# generate_site.py is now the single owner of those three files. It reads the
# Markdown front matter here, and publish_post.py only writes the post HTML.

MD_CONTENT_DIR = os.path.join(ROOT_DIR, 'content', 'blog')
MD_SOURCE_RECORDS_PATH = os.path.join(ROOT_DIR, 'content', 'hindi-source-records.json')
try:
    with open(MD_SOURCE_RECORDS_PATH, encoding='utf8') as _md_sources_file:
        MD_SOURCE_RECORDS = json.load(_md_sources_file)
except (OSError, ValueError):
    MD_SOURCE_RECORDS = {'checked': '', 'records': {}}

_MD_FIELDS = ('slug', 'title', 'meta_title', 'meta_description', 'published',
              'primary_keyword', 'secondary_keywords', 'keywords')


def parse_md_front_matter(path):
    """Read the flat `key: value` front matter block. Returns a dict."""
    with open(path, 'r', encoding='utf-8') as f:
        raw = f.read()
    if not raw.lstrip().startswith('---'):
        return None
    parts = raw.split('---', 2)
    if len(parts) < 3:
        return None
    meta = {}
    for line in parts[1].strip().splitlines():
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        key, _, value = line.partition(':')
        if value.strip():
            meta[key.strip()] = value.strip()
    return meta


def load_markdown_blogs():
    """Every content/blog/*.md post, newest first, as a blog-index record."""
    if not os.path.isdir(MD_CONTENT_DIR):
        return []
    out = []
    for fn in sorted(os.listdir(MD_CONTENT_DIR)):
        if not fn.endswith('.md'):
            continue
        try:
            meta = parse_md_front_matter(os.path.join(MD_CONTENT_DIR, fn))
        except OSError:
            continue
        if not meta or not meta.get('slug'):
            continue
        slug = meta['slug']
        out.append({
            'slug': slug,
            'title': meta.get('title') or meta.get('meta_title') or slug,
            'description': meta.get('meta_description', ''),
            'published': meta.get('published', DISPLAY_DATE),
            'modified': meta.get('modified') or MD_SOURCE_RECORDS.get('checked', ''),
            'reading_time': meta.get('reading_time', ''),
            'lang': 'hi-Latn',
            'source': 'md',
        })
    # Newest publish date first, then slug for a stable order
    out.sort(key=lambda b: (_month_key(b['published']), b['slug']), reverse=True)
    return out


def _month_key(date_str):
    """'September 23, 2026' -> (2026, 9) so sorting is chronological."""
    months = {m: i for i, m in enumerate(
        ['January', 'February', 'March', 'April', 'May', 'June', 'July',
         'August', 'September', 'October', 'November', 'December'], start=1)}
    parts = [p.strip() for p in date_str.replace(',', '').split()]
    if len(parts) == 3 and parts[0] in months:
        try:
            return (int(parts[2]), months[parts[0]])
        except ValueError:
            pass
    return (0, 0)


MARKDOWN_BLOGS = load_markdown_blogs()
MD_SLUGS = {b['slug'] for b in MARKDOWN_BLOGS}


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



# ─── CV builder cluster ──────────────────────────────────────────────────────
# The four /cv-builder sub-pages were hand-written stubs: roughly 130 words
# each, no Open Graph or Twitter tags at all (so every share of them rendered
# as a bare URL), no structured data, and almost no links between them. They
# are the site's best asset — a real working tool — buried behind one nav item,
# so they get proper pages, schema, images and cross-links here.

CV_HERO_IMAGE = 'page-cv-builder'

CV_GUIDE_PAGES = [
    {
        'slug': 'ats-resume-guide',
        'title': 'ATS Resume Guide: Keywords, Format and Mistakes',
        'h1': 'ATS resume guide: keywords, format aur common galtiyan',
        'eyebrow': 'ATS Resume Guide',
        'intro': '<p>Applicant tracking system kisi resume ko isliye reject nahi karte ki woh burha likha gaya hai. Reject karte hain isliye ki woh padha hi nahi ja sakta — image ke andar ka text, do-column layout jo ulat-pheir parse hota hai, ya woh file jise parser khol hi nahi paata.</p><p>Jo log "ATS problem" kehte hain, uska zyadatar hissa formatting ki problem hai, aur woh lagbhag das minute me theek ho jaati hai.</p><p>Neeche bataya gaya hai ki parser actually kya padhta hai, kya structure expect karta hai, aur woh konsi galtiyan chup-chaap reject karwa deti hain.</p>',
        'description': 'A practical ATS resume guide covering keyword matching, simple formatting, sections and common mistakes to avoid.',
        'caption': 'ATS resume guide — parser kya padhta hai, sahi file format, standard section headings, aur paanch silent killers.',
        'sections': [
            ('ATS actually karta kya hai',
             '<p>ATS koi AI judge nahi hai. Woh ek parser hai plus ek search index. Parser aapki file ko plain text tak utaarta hai, usse fields me todta hai, aur unhe job description se milata hai. Company me us raw text ko padhne wala koi aksar hota hi nahi — recruiter usse banaya hua rendered view padhta hai.</p>'
             '<p>Isliye problem yeh nahi hoti ki "aapka resume burha judge hua". Problem hoti hai yeh ki "parser ne experience ka field khaali bana diya", aur resume kisi insaan tak pahunchta hi nahi. Isi liye saaf, predictable layout sundar design se jeet jaata hai.</p>'),
            ('Design se zyada file format ki baat hai',
             '<p>Jab tak posting na kahe, PDF me save kijiye, aur dhyan rakhiye ki text select ho sake. Agar aap apne PDF ka text select karke copy kar sakte hain, toh parser bhi padh sakta hai. Agar text image ke andar hai, parser ko kuch nahi dikhta.</p>'
             '<p>Ek asal exception: kuch applicant tracking systems docx format ko PDF se zyada sambhalte hain, kyunki Word files me labelled styles hote hain. Agar kisi job me likha ho "preferred format: docx", toh docx hi bhejiye, chahe aap PDF bhejna chahte rahein.</p>'),
            ('Standard section headings rakhiye',
             '<p>Parser wo heading text dhoondhta hai jo use pehchan me aata hai. Aam naam rakhiye, apna koi naya naam mat godo:</p>'
             '<ul class="list-panel"><li>Professional Summary ya Summary</li>'
             '<li>Work Experience ya Experience</li>'
             '<li>Education</li>'
             '<li>Skills</li>'
             '<li>Certifications, agar aapke paas hain</li></ul>'
             '<p>"My Journey So Far" portfolio ke liye bahut accha heading hai. Parser use experience field se nahi jodega. Yehi ek sabse bada faayda hai, aur iske liye ek paisa nahi lagta.</p>'),
            ('Job description ko seedha mirror kijiye',
             '<p>Posting padhiye, usme bataye gaye tools, methods aur responsibilities pehchan lijiye, aur confirm kar lijiye ki aapke paas jo sach me hain woh aapke resume me kahin dikh rahe hain &mdash; aam taur par summary aur skills section me. Uske baad ruk jijiye.</p>'
             '<p>Keywords ki bharamat nahi kijiye. Jo resume "project management project management project management" baar baar likhta hai, woh us recruiter ko spam jaisa lagta hai jo use kholta hai, aur parser matching par uska koi measurable fayda bhi nahi hota. Vocabulary mirror kijiye, frequency nahi.</p>'),
            ('Paanch silent killers se bachiye',
             '<ol class="list-panel">'
             '<li><strong>Image ya text box me text.</strong> Khaali parse ka sabse aam wajah.</li>'
             '<li><strong>Headers, footers aur sidebars.</strong> Bahut se parsers inhe poora chhod dete hain, isliye wahan rakha hua naam ya key skill system ke liye exist hi nahi karta.</li>'
             '<li><strong>Multi-column layouts.</strong> Parser aksar left column ko seedha upar se neeche padhta hai, phir right ko, jisse aapka experience aur skills aapas me ulat-pheir jaate hain.</li>'
             '<li><strong>Layout ke liye tables.</strong> Aksar chhoot jaate hain, aur kabhi ulat-pheir order me parse hote hain.</li>'
             '<li><strong>Unusual file names.</strong> "final_FINAL_v2_rahul_new.docx" kisi ko kuch nahi batata. "Rahul-Sharma-Product-Designer.pdf" chhota, muft ka jeet hai.</li></ol>'),
            ('Bhejne se pehle check kar lijiye',
             '<p>Do check me paanch minute lagte hain. Pehla: apna export hua PDF kholiye, saara text select karke plain editor me paste kijiye, aur seedha padh kar dekhiye. Agar order ulat-pheir hai, toh parser ko wahi ulat-pheir dikhega. Doosra: pasted text me job description ke teen sabse zaroori requirements dhoondhiye — agar wahan nahi hain aur sach hain, toh add kar dijiye.</p>'
             '<p>Uske baad, agar doosri raai chahiye, toh use <a href="/cv-builder/">{SITE_NAME} CV Builder</a> ke free checker se chalaiye. Woh poora aapke browser me chalta hai, isliye kuch upload nahi hota.</p>'),
        ],
        'related': ['resume-tips-hindi', 'templates', 'sample-resumes'],
    },
    {
        'slug': 'resume-tips-hindi',
        'title': 'Resume Tips in Hindi: Strong CV Kaise Banaye',
        'h1': 'Resume tips in Hindi: strong CV kaise banaye',
        'eyebrow': 'Hindi Resume Guide',
        'lang': 'hi',
        'intro': '<p>Ek resume ki taakat us mein likhi baatein nahi, us mein likhi gayi <em>sakshya</em> (evidence) hoti hai. "Social media handle kiya" sabhi likhte hain. "Organic reach 40% badhaaya, 4 mahine mein" sirf wahi likh sakta hai jo sach ho. Neeche wale steps ko follow karein — har step mein ek farq dikhega, aur total waqt aapke paas jitna hai.</p>',
        'description': 'Hindi mein practical resume tips: CV format, achievements, skills aur fresher resume banane ka simple guide.',
        'sections': [
            ('1. Job ke hisaab se headline likhiye',
             '<p>"Marketing Executive" ya "Junior Front-end Developer" jaise clear role title se shuru karein. Role title vague na ho — "Doer of Things" ya "Hardworking Professional" kuch nahi batata. Har application ke liye summary aur skills ko job description ki language se match karein, lekin sirf wahi jo sach hai.</p>'),
            ('2. Duties nahi, achievements dikhaiye',
             '<p>Yeh sabse bada farak hai. Ek line mein teen kaam karein: <strong>kya kiya, kaise kiya, aur kya result hua</strong>.</p>'
             '<ul class="list-panel">'
             '<li><em>Weak:</em> Social media content banaya.</li>'
             '<li><em>Strong:</em> Instagram content calendar banaya aur 4 mahine mein organic reach 40% badhaaya.</li>'
             '<li><em>Weak:</em> Team ko sales support kiya.</li>'
             '<li><em>Strong:</em> 3 sales agents ko CRM process train kiya; monthly conversion 18% se 24% hua.</li></ul>'
             '<p>Sirf wahi numbers likhein jo aapka apna hain. Interview mein koi bhi ek number verify kar sakta hai, aur aapko farak pata chal jayega.</p>'),
            ('3. CV short aur readable rakhiye',
             '<p>Fresher ke liye ek page lagbhag hamesha kaafi hota hai. Do saal ke experience ke baad do page reasonable hai. Waise bhi: 7 saal se zyada purani experience hat dijiye, kyunki woh aapko aaj define nahi karti.</p>'
             '<p>Simple headings rakhein, relevant skills upar rakhein, aur latest experience pehle. Gaps ko cover karne ke liye "freelance" ya "family responsibilities" chhota sa mention karna accha hai — silence se behtar hai, kyunki recruiter khud sochta hai.</p>'),
            ('4. Skills ko do tareeke se likhiye',
             '<p>Sirf list mat likhiye. Har skill ke saath uska <em>context</em> dijiye:</p>'
             '<ul class="list-panel"><li><em>Weak:</em> Python, SQL, Excel</li>'
             '<li><em>Strong:</em> Python (pandas) — monthly sales data ka automated report banaya; SQL — 8 reporting queries maintain kiye; Excel — pivot tables aur VLOOKUP</li></ul>'
             '<p>Format ki bhi jaanch karein: parser ko simple, single-column layout dikhna chahiye. Multi-column CV bhi visually sundar lagta hai, lekin bohot se ATS usse khaali padh lete hain. [ATS resume guide](/cv-builder/ats-resume-guide) mein poora detail hai.</p>'),
            ('5. Free builder se PDF export kijiye',
             '<p>MuftAI CV Builder mein skills, sections aur ATS-friendly template customize karke watermark-free PDF export kar sakte hain. Poori cheez aapke browser mein chalti hai — koi login nahi, koi upload nahi, aapka data aapke device par hi rehta hai. Aap multiple versions save kar sakte hain, to har role ke liye alag CV bana kar ek hi master resume se compare kar sakte hain.</p>'
             '<p>Export karne ke baad ek kaam zaroor karein: PDF ko kholiye, saara text select karke paste kijiye, aur line by line padhiye. Jo text sahi order mein aata hai, wahi ATS ko bhi sahi milega.</p>'),
        ],
        'related': ['ats-resume-guide', 'templates', 'sample-resumes'],
    },
    {
        'slug': 'templates',
        'title': 'Free Resume Templates for Freshers and Jobs',
        'h1': 'Apne role ke hisaab se sahi resume template chuniye',
        'eyebrow': 'Free ATS-Friendly Templates',
        'intro': '<p>Template sirf typography aur section order decide karta hai — woh aapka content nahi likh sakta. Jo karta hai woh hai formatting ke decisions hata dena, aur formatting hi woh jagah hai jahan zyadatar resumes padhne layak nahi reh jaate.</p><p>Neeche har layout me ek hi text column hai, section headings standard hain aur text select hota hai, isliye koi bhi applicant tracking system ko bhejne layak hai.</p><p>Role ke sabse qareeb wala chuniye, phir har line apne asli kaam se badal dijiye.</p>',
        'description': 'Browse free ATS-friendly resume templates for freshers, corporate jobs, creative roles and government applications. Choose a template and start building your CV.',
        'caption': 'Free ATS-friendly resume templates — fresher, corporate, design aur government roles ke liye sahi layout chuniye.',
        'sections': [
            ('Aapke liye kaunsa template hai',
             '<p>Galat template chunne ki wajah se hi zyada resumes reject hote hain. Isliye pehle '
             '<strong>role</strong> chuniye, phir layout. Role ke against galat layout dikhta hai — '
             'bade design ki zaroorat nahi, sahi padhne layak structure ki hai.</p>'
             '<table class="compare-table"><thead><tr><th>Aapka role</th><th>Template</th><th>Kyun</th></tr></thead><tbody>'
             '<tr><td>Student / fresher</td><td>Minimal ya Modern</td><td>Ek page kaafi hai, aur simple structure parser ko sahi order mein padhne deta hai.</td></tr>'
             '<tr><td>Corporate / operations</td><td>Corporate ya Professional</td><td>Upar se neeche ka clear order recruiter ko 5 second mein summary de deta hai.</td></tr>'
             '<tr><td>Design / marketing</td><td>Creative</td><td>Portfolio link ka space milta hai, phir bhi single-column structure bana rehta hai.</td></tr>'
             '<tr><td>Government / academic</td><td>Professional ya Minimal</td><td>Strict parser walay portals yahi do tolerate karte hain.</td></tr>'
             '</tbody></table>'),
            ('Har layout me kya common hai',
             '<p>Paanchon templates me teen cheezein jaan-boojh kar same rakhi hain, aur yahi wajah hai ki woh kaam karti hain:</p>'
             '<ul class="list-panel">'
             '<li><strong>Ek text column.</strong> Koi do-column layout nahi, koi sidebar nahi.</li>'
             '<li><strong>Standard section headings.</strong> Summary, Experience, Education, Skills — apna koi creative naam nahi.</li>'
             '<li><strong>Selectable text.</strong> Koi text image ke andar nahi, koi text box nahi.</li>'
             '</ul>'
             '<p>Ye teenon cheezein hi ATS parser ko woh dete hain jo wo dhoondh raha hota hai. '
             'Jo layout in teenon ko todta hai, wo sundar lag sakta hai par reject ho sakta hai.</p>'),
            ('Ek rule jo sabse zyada nuksaan deta hai',
             '<p>Naam, email aur top skills ko header ya footer me mat rakhiye. Bahut se parsers un '
             'regions ko poora ignore kar dete hain — matlab aapka naam parser ke paas hota hi nahi. '
             'Aapko jo important lagta hai, software ko wahan nahi dikhta.</p>'
             '<p>Isi tarah multi-column layout bhi avoid kijiye: parser aksar left column ko pehle '
             'aur phir right column padhta hai, jisse aapka experience aur skills aapas mein ulat-pheir '
             'jaate hain.</p>'),
            ('Export karne ke baad do minute ka test',
             '<p>PDF kholiye, saara text select karke paste kijiye, aur line by line padhiye. Jo order '
             'aapko sahi lage, wahi order parser ko milega.</p>'
             '<ol class="list-panel">'
             '<li>Text select hota hai ya nahi? Agar nahi, parser ko bhi nahi milega.</li>'
             '<li>Kya naam, role aur shuruaat ke teen skills normal text me hain?</li>'
             '<li>Kya file ka naam aapka naam aur role batata hai, "final_v3_new" nahi?</li>'
             '</ol>'
             '<p>Aapki job ki description ke teen sabse zaroori requirements is pasted text me '
             'dhoondhiye. Nahi hain aur sach hain toh add kijiye.</p>'
             '<p>Aapke role ke liye sahi structure <a href="/cv-builder/sample-resumes">sample resumes</a> '
             'page par hai, aur format ki poori baat <a href="/cv-builder/ats-resume-guide">ATS resume guide</a> me.</p>'),
        ],
        'related': ['ats-resume-guide', 'sample-resumes', 'resume-tips-hindi'],
    },
    {
        'slug': 'sample-resumes',
        'title': 'Role-Wise Resume Samples: Designer, Developer, Sales and Marketing',
        'h1': 'Popular roles ke liye sample resume ideas',
        'eyebrow': 'Role-Wise Examples',
        'intro': '<p>Inhe text ki tarah copy mat kijiye, structure ki tarah lijiye. Har role me jo pattern kaam karta hai woh wahi teen hisson wali line hai: kaam aapka tha, aapne kaise kiya, aur isse kya badla. Bas farak yeh hai ki aap kis evidence se shuru karte hain — designer user behaviour ka farak aage rakhta hai, developer reliability aur performance, salesman pipeline aur revenue. Shape copy kijiye, phir apne asal facts usme bhariye.</p>',
        'description': 'Role-wise resume examples and achievement ideas for designers, developers, marketers, sales professionals and managers.',
        'caption': 'Role-wise resume examples — designer, developer, marketing, sales aur manager roles ke liye achievement ideas.',
        'sections': [
            ('Ek line ka formula',
             '<p>Har role me wahi kaam karta hai, sirf evidence badalta hai. Har achievement line '
             'teen hisson se bani hoti hai: <strong>aapne kya kiya, kaise kiya, aur isse kya badla</strong>.</p>'
             '<table class="compare-table"><thead><tr><th>Role</th><th>Evidence par focus</th></tr></thead><tbody>'
              '<tr><td>Product designer</td><td>Research, product decisions, design system, aur user behaviour ka farak (activation, task completion, accessibility).</td></tr>'
              '<tr><td>Software developer</td><td>Ship kiye gaye features, reliability, performance, collaboration. Technology ki list nahi — woh problem batayiye jo aapka code solve karta hai.</td></tr>'
             '<tr><td>Marketing</td><td>Channel, audience, campaign ka purpose, aur qualified leads / conversion / engagement jaisa measurable outcome.</td></tr>'
             '<tr><td>Sales aur manager</td><td>Territory, account type, pipeline ownership, coaching aur leadership — sab par sach me numbers.</td></tr>'
             '</tbody></table>'),
            ('Sach wale numbers likhiye, bade nahi',
             '<p>Har sample me impressive numbers hote hain, aur unhe copy karna dono taur par '
             'obvious hai aur risky. Interviewer ek sawaal pooch kar pakad leta hai: "us 40% '
             'increase se pehle baseline kya tha?"</p>'
             '<p>Apne numbers likhiye, chhote bhi sahi hain. "Support tickets 30 se 12 per week '
             'kam kiye" — ye borrowed "revenue 300% badhaya" se behtar line hai, kyunki pehli '
             'survive karti hai aur doosri nahi.</p>'
             '<p>Har role ke liye kaam ka structure <a href="/cv-builder/templates">templates</a> '
             'page par hai, aur export karne ke baad ka do-minute test wahi page par hai.</p>'),
            ('Fresher hai toh number kahan se laayein?',
             '<p>Yeh sabse zyada poochha jaane wala sawaal hai, aur jawaab saaf hai: '
             '<strong>aapki koi bhi cheez count ho sakti hai.</strong></p>'
             '<ul class="list-panel">'
             '<li>Kisi project ya assignment me kitne ghante lage?</li>'
             '<li>Kitne logon ne use kiya, ya kitne members ko manage kiya?</li>'
             '<li>Process me kya badla — kitne errors kam, kitna time bacha?</li>'
             '<li>Koi certificate, rank, ya participation tha koi?</li>'
             '</ul>'
             '<p>In par se koi bhi ek line apne CV ko bhaarak banati hai. Fresher CV ki asli '
             'kamzori number nahi, structure aur length hai — <a href="/cv-builder/resume-tips-hindi">'
             'Hindi resume tips</a> me dono bataye gaye hain.</p>'),
        ],
        'related': ['templates', 'ats-resume-guide', 'resume-tips-hindi'],
    },
]

_CV_RELATED_TITLES = {p['slug']: p['h1'] for p in CV_GUIDE_PAGES}


def generate_cv_guide_pages():
    """Regenerate the four /cv-builder sub-pages with full metadata, schema,
    an image, and a real internal-linking cluster between them."""
    for page in CV_GUIDE_PAGES:
        slug = page['slug']
        lang = page.get('lang', 'en')
        image = og_image_url(f'cv-{slug}')
        ensure_dir(os.path.join(ROOT_DIR, 'images', 'og'))
        build_og_image(f'cv-{slug}', page['eyebrow'], page['h1'], page['description'][:130],
                       accent='#10b981')
        canonical = url_for(f'cv-builder/{slug}')
        bc = [('Home', '/'), ('CV Builder', '/cv-builder/'),
              (truncate_title(page['h1'], 40), f'/cv-builder/{slug}')]

        faq = [
            (f'Is the {SITE_NAME} CV Builder really free?',
             'Yes. Creating, previewing and exporting a resume is free, with no signup and no watermark on the exported PDF.'),
            ('Will my resume pass ATS screening?',
             'The builder produces clean, selectable text in a single column with standard section headings, which is what parsers need. Screening outcomes also depend on the employer and on how closely your experience matches the role.'),
            ('Where is my resume data stored?',
             'In your browser, on your device. Nothing is uploaded to a server, and you can clear it at any time from your browser settings.'),
        ]
        extra = ''.join([
            render_json_ld(breadcrumb_schema(bc)),
            render_json_ld({
                '@context': 'https://schema.org', '@type': 'WebPage',
                'name': page['h1'], 'url': canonical,
                'description': page['description'], 'inLanguage': lang,
                'isPartOf': {'@type': 'WebSite', 'url': BASE_URL + '/'},
                'dateModified': ISO_DATE,
            }),
            render_json_ld(image_object_schema(image, page['h1'])),
            render_json_ld({
                '@context': 'https://schema.org', '@type': 'SoftwareApplication',
                'name': f'{SITE_NAME} CV Builder', 'url': BASE_URL + '/cv-builder/',
                'applicationCategory': 'BusinessApplication',
                'applicationSubCategory': 'Resume Builder',
                'operatingSystem': 'Any modern web browser',
                'image': og_image_url(CV_HERO_IMAGE),
                'description': 'Free Hindi and English ATS-friendly CV and resume builder with live preview and PDF export. Runs entirely in the browser.',
                'isAccessibleForFree': True,
                'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'INR',
                           'availability': 'https://schema.org/InStock'},
            }),
            render_json_ld(faq_schema(faq)),
        ])

        sections_html = ''.join(
            f'<h2>{heading}</h2>{body}' for heading, body in page['sections'])
        related = [(truncate_title(_CV_RELATED_TITLES[r], 52), f'/cv-builder/{r}')
                   for r in page['related']]
        related_html = render_related_cards(related, heading='Aur CV Builder guides')
        # The FAQPage schema above is only valid if the same questions and answers
        # are visible on the page. These four pages shipped the schema with no
        # rendered FAQ at all, so the block is now emitted from the same `faq`
        # list — one source, so schema and visible text cannot drift apart.
        faq_html = tool_faq_block(faq, heading='Aksar poochhe jaane wale sawaal')

        body = f'''<section class="article-hero"><span class="eyebrow">{page['eyebrow']}</span>
<h1>{page['h1']}</h1>{page['intro']}
{render_verified_note()}</section>
<article class="article glass-card">
{render_figure('/' + f'images/og/cv-{slug}.png', page['h1'], page.get('caption', page['description']))}
{sections_html}
{faq_html}
<footer class="blog-footer"><p>Try karne ka time hai? <a href="/cv-builder/">{SITE_NAME} ka free CV Builder</a> poora aapke browser me chalta hai — na koi signup, na koi upload, na koi watermark.</p></footer>
{render_author_box()}
</article>
{related_html}'''

        content = render_head(page['title'] + f' | {SITE_NAME}', page['description'],
                              f'cv-builder/{slug}', breadcrumbs=bc, og_image=image,
                              lang=lang, in_language=lang, extra_links=extra)
        content = content.replace('<link rel="stylesheet" href="/assets/styles.css">',
                                  '<link rel="stylesheet" href="/assets/styles.css">\n'
                                  '<link rel="stylesheet" href="/cv-builder/assets/styles.css">')
        content += body + render_footer()
        write_file(os.path.join(ROOT_DIR, 'cv-builder', f'{slug}.html'), content)
        ALL_PAGES.append({'path': f'cv-builder/{slug}.html',
                          'title': truncate_title(page['h1'], 40),
                          'priority': '0.7', 'lastmod': ISO_DATE})


def patch_cv_builder_index():
    """The CV builder app page is hand-written, so it is patched rather than
    generated. Its og:image pointed at assets/og-image.svg, which no social
    platform renders — every share of the site's best asset showed as blank."""
    path = os.path.join(ROOT_DIR, 'cv-builder', 'index.html')
    if not os.path.exists(path):
        return False
    with open(path, 'r', encoding='utf-8') as f:
        html = f.read()
    original = html
    png = BASE_URL + '/' + og_image_path(CV_HERO_IMAGE)
    html = html.replace(BASE_URL + '/assets/og-image.svg', png)
    if 'twitter:image' not in html:
        html = html.replace(
            f'<meta property="og:image" content="{png}">',
            f'<meta property="og:image" content="{png}">'
            f'<meta property="og:image:type" content="image/png">'
            f'<meta property="og:image:width" content="1200">'
            f'<meta property="og:image:height" content="630">'
            f'<meta name="twitter:card" content="summary_large_image">'
            f'<meta name="twitter:title" content="Free CV Builder - ATS Friendly Resume Maker | MuftAI">'
            f'<meta name="twitter:image" content="{png}">', 1)
    if html != original:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(html)
        return True
    return False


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



# Truthful descriptions of the implemented site, not claims of completed testing.
_POLICY_UPDATES = {
    'cookie-policy': ('Browser storage and advertising', '''<h2>Storage used by MuftAI</h2><p>Search can save up to five submitted or selected searches in this browser. The CV builder saves resume drafts in browser local storage. Local storage is different from cookies. Dismissing the storage notice also saves a local preference.</p><h2>Control your stored data</h2><p>Remove saved resumes using the builder controls, or clear this site's stored data in your browser settings. Clearing site data also removes saved drafts and preferences. Keep an exported copy of anything you need first.</p><h2>Advertising and analytics</h2><p>The site includes Google AdSense code, which may use cookies or contact Google even when no ad appears. GA4 is not installed. The Dismiss notice button only hides the informational notice; it does not accept, reject or change advertising consent.</p><p>Where Google presents an advertising privacy message, use its controls for those choices. Browser settings also control cookies. The informational notice is not a certified consent-management platform. <a href="https://support.google.com/adsense/answer/13554116?hl=en">Google's regional consent requirements</a> apply separately.</p><p>Updated 8 October 2026 to describe the current implementation.</p>'''),
    'privacy-policy': ('How site features handle information', '''<h2>Browsing</h2><p>MuftAI is hosted on Cloudflare Pages. Hosting and third-party services may process request information such as IP address, browser and requested URL. External tool links take you to providers with their own policies.</p><h2>Search and resumes</h2><p>Site search runs in your browser. Recent searches and resume drafts can be saved in local storage. The CV builder does not upload your resume through its own form. A resume share link contains encoded resume data in its URL fragment; share it only with intended recipients. Anyone with that link can read its contents.</p><h2>Chat</h2><p>Messages you submit to the assistant are sent to the site's chat service and its AI provider. Do not put confidential resume details, passwords or other sensitive information in chat.</p><h2>Feedback form</h2><p>If you use the Feedback button or the <a href="/pages/feedback">feedback page</a>, what you type is emailed to the site owner. Only three things are sent: your message, the page you were on, and your email address if you chose to give one so a reply is possible. Nothing is saved in the browser, nothing is stored in a database and nothing is sent to analytics. Please do not include sensitive personal data, passwords or payment details in a feedback message.</p><h2>Advertising</h2><p>Google AdSense code is included and may make third-party requests. GA4 is not installed. Advertising privacy controls are separate from the site's dismissible storage notice. See the <a href="/pages/cookie-policy">Cookie Policy</a> and <a href="https://policies.google.com/privacy">Google Privacy Policy</a>.</p><h2>Your controls</h2><p>Use the CV builder's draft controls or your browser's site-data settings to remove locally saved information. Save a copy before clearing data. Use the <a href="/pages/contact">contact page</a> or the <a href="/pages/feedback">feedback form</a> for site enquiries.</p><p>Updated 8 October 2026. This describes the site's implementation; it does not certify the practices of third-party services.</p>'''),
    'editorial-policy': ('Sources, corrections and testing status', '''<h2>Current review status</h2><p>MuftAI's existing library is being reviewed. Some pages have dated official sources; older pages still need claim-by-claim checks. Inclusion in the directory does not mean a tool was independently tested, is permanently free, or is suitable for every reader.</p><h2>Evidence labels</h2><p><strong>Sources checked</strong> means the listed provider pages were read on the stated date. It does not establish account-level availability. <strong>Hands-on tested</strong> will be used only when an actual input, output, plan, platform and test date can be shown. A suggested prompt is not a test result.</p><h2>What a useful listing must explain</h2><p>Separate ongoing free allowances, one-time trials and paid access. Identify platform and billing basis, link the relevant provider document, and state what remains unknown. Free export does not by itself prove commercial-use permission.</p><h2>Dates and corrections</h2><p>Publication dates are retained. Content review dates change only when that content is checked or materially revised, not merely when the site is rebuilt. Report an error with the page URL, exact claim and an official source through the <a href="/pages/contact">contact page</a>.</p><h2>Publishing identity and AI</h2><p>MuftAI Editorial Team is a provisional collective publishing name. No personal qualifications or individual authors are invented. AI assists research, drafting, source comparison and code changes; the site owner reviews proposed changes before production publication. Read the <a href="/pages/ai-content-disclosure">AI disclosure</a>.</p><p>Updated 8 October 2026.</p>'''),
    'ai-content-disclosure': ('How AI contributes to MuftAI', '''<h2>AI-assisted work</h2><p>AI assists with research, comparing provider documentation, drafting and revising content, formatting, and website code. This can still produce mistakes. The site owner reviews proposed changes before production publication.</p><h2>Research is not product testing</h2><p>Reading an official page does not mean a free account or tool output was tested. Reviewed pages state their source-check date and limitations. Suggested prompts and workflows are proposals until actual outputs and conditions are recorded.</p><h2>Images and identity</h2><p>Generated overview cards are illustrations, not product screenshots or proof of tool use. MuftAI Editorial Team is a provisional publishing identity; no invented author names or credentials are used.</p><h2>Existing content</h2><p>Older material remains in the review queue. Do not interpret an article date or byline as a guarantee that every claim is current. The <a href="/pages/editorial-policy">editorial policy</a> explains the evidence standard and corrections process.</p><p>Updated 8 October 2026.</p>''')
}
for _page in POLICY_PAGES:
    if _page['slug'] in _POLICY_UPDATES:
        _summary, _body = _POLICY_UPDATES[_page['slug']]
        _page.update(summary=_summary, summary_hi=_summary, content=_body, modified='2026-10-08')
        POLICY_FAQS[_page['slug']] = []

# A real, reproducible test of the local CV product, with explicit limits.
for _cv_page in CV_GUIDE_PAGES:
    if _cv_page['slug'] == 'ats-resume-guide':
        _cv_page.update(intro='<p>MuftAI ka checker ek writing aid hai. Yeh employer ke applicant tracking system se connected nahi hai, aur hiring outcome predict nahi karta. Neeche apni file aur job requirements check karne ka practical tareeqa hai.</p>', caption='Resume checklist and limits of the MuftAI keyword checker.')
        _cv_page['sections'] = [
            ('MuftAI match score ka matlab', '<p>Builder ka checker English job-description words ko aapke saved resume text mein dhoondhta hai. Kuch common words hata kar matching words ka percentage dikhata hai. Yeh synonyms, context, Hindi keywords ya employer-specific scoring ko reliably evaluate nahi karta. High score ko ATS approval mat samjhiye.</p>'),
            ('Job posting ko pehle padhiye', '<p>Employer ka requested file format, language, length aur required information follow kijiye. MuftAI PDF export karta hai; agar employer kisi aur format ki maang kare toh us format mein file taiyar kijiye.</p>'),
            ('Keywords sachche experience se jodiye', '<p>Teen relevant requirements chuniye. Har requirement ke saamne apne actual project, skill ya achievement ka example likhiye. Missing keyword sirf tab add kijiye jab woh aapke experience ko sach mein describe karta ho.</p>'),
            ('PDF ko do tarah se check kijiye', '<p>Download khol kar naam, email, headings, page breaks aur Hindi matra dekhiye. Phir text ko plain-text editor mein paste karke missing words aur reading order dekhiye. Yeh useful spot-check hai; ek reader ka result har ATS ka result nahi batata.</p><p>Hamare fictional Hindi PDF test mein PDFium ne naam sahi extract kiya; pypdf mein spacing aur joining differences dikhe. <a href="/cv-builder/assets/sample-hindi-test.pdf">Test PDF dekhein</a>.</p>'),
            ('Application preview dekhiye', '<p>Agar employer portal uploaded file ka preview ya extracted fields dikhata hai, toh unhe apni file se compare kijiye aur galti sudhariye. Submit karne se pehle actual job instructions aur personal details dobara check kijiye.</p>')]
    if _cv_page['slug'] == 'templates':
        _cv_page.update(eyebrow='Resume Templates', description='Choose a MuftAI resume layout, replace sample details and inspect the exported PDF before applying.', intro='<p>MuftAI builder mein Modern, Minimal, Corporate, Creative aur Professional layouts hain. Preview mein apne content ke saath compare kijiye. Kisi template ko universal ATS-compatible ya kisi government portal ke liye approved nahi maana gaya hai.</p>', caption='Choose a layout and verify your exported document.')
        _cv_page['sections'] = [
            ('Layout kaise chunein', '<p>Same resume content ke saath do layouts compare kijiye. Jisme headings, contact details aur relevant experience aasani se padh sakein, use starting point rakhiye. Har template ka actual PDF inspect kijiye; naam se compatibility assume mat kijiye.</p>'),
            ('Sample ko replace kijiye', '<p>Default naam, company, dates, education, skills aur achievements example hain. Har section apni sachchi information se badliye, aur irrelevant optional sections hataiye. Photo optional hai; role aur employer ki instructions ko priority dijiye.</p>'),
            ('Export aur local draft', '<p>Export PDF browser ka print dialog kholta hai. Save as PDF select kijiye aur browser headers/footers band rakhiye. Draft isi browser ki local storage mein save hota hai; browser data clear hone par draft kho sakta hai. Share link resume data carry karta hai, isliye use sirf intended recipient ke saath share kijiye.</p>'),
            ('Test ki seema', '<p>8 October 2026 ka Chromium test ek fictional Hindi naam aur English email wale one-page export ka tha. Har layout, browser, long resume ya ATS ka test nahi hua. <a href="/cv-builder/assets/sample-hindi-test.pdf">Fictional test PDF</a> aur <a href="/cv-builder/ats-resume-guide">checker limitations</a> dekhein.</p>')]
    if _cv_page['slug'] == 'resume-tips-hindi':
        _cv_page['sections'][2] = ('3. CV relevant aur readable rakhiye', '<p>Length employer ki instructions aur relevant experience ke hisaab se rakhiye. Purana experience sirf age ki wajah se mat hataiye; dekhiye ki woh is role ke liye useful evidence deta hai ya nahi. Clear headings aur recent relevant work se shuru kijiye.</p>')
        _cv_page['sections'][3] = ('4. Skills ke saath context dijiye', '<p>Sirf tool names ki list ke badle apna actual use batayein. Misal: Excel mein monthly sales report banaya. Yeh illustrative wording hai; apne project aur result se badliye. <a href="/cv-builder/ats-resume-guide">Keyword checker ki limitations</a> bhi padhiye.</p>')
        _cv_page['sections'][4] = ('5. Export karke dobara padhiye', '<p>Builder ke resume fields aur drafts browser mein handle hote hain. Share link banane par resume data link mein hota hai. PDF save karke matra, line breaks, contact details aur page count check kijiye. Copy/paste spot-check helpful hai, lekin har ATS mein same result ki guarantee nahi.</p>')
        _cv_page['sections'].insert(0, ('Hindi PDF save karne ka tareeqa', '<p>Hindi text fields mein type kijiye, preview dekhiye, phir Export PDF chuniye. Browser ke print dialog mein Save as PDF select kijiye; browser headers/footers band rakhiye. Download khol kar naam, matra, line breaks aur page count check kijiye.</p><p>8 October 2026 ko Windows Chromium mein fictional Hindi naam aur English email ke saath ek-page PDF banaya gaya. Checked reader mein Hindi aur English text extract hua, lekin alag PDF parsers ne text alag tarah nikala. Yeh har ATS ke liye compatibility guarantee nahi hai.</p><p><a href="/cv-builder/assets/sample-hindi-test.pdf">Fictional test PDF dekhein</a>. Is sample ka naam, employment aur achievements example data hain; apne resume mein sirf apni sachchi details rakhein.</p>'))

def _trust_page(path, title, body, image_key):
    content = render_head(title + ' | MuftAI', 'Who publishes MuftAI and how source checks differ from actual tool tests.', path,
                          breadcrumbs=[('Home','/'),(title,href_for(path))], extra_links=render_json_ld(AUTHOR_SCHEMA), og_image=og_image_url(image_key))
    content += f'<section class="section-panel"><h1>{title}</h1>'
    content += render_figure('/' + og_image_path(image_key), 'MuftAI editorial overview', 'Illustrative editorial card, not a portrait or product test.')
    content += '<div class="glass-card policy-copy">' + body + '</div></section>' + render_footer()
    write_file(os.path.join(ROOT_DIR,path),content)
    ALL_PAGES.append({'path':path,'title':title,'priority':'0.4','lastmod':'2026-10-08'})

def generate_about_page():
    _trust_page('pages/about.html', 'About MuftAI', '''<p>MuftAI helps readers compare AI tools and understand free-access restrictions. Its audience includes students, freelancers and creators using English or Hindi/Hinglish.</p><h2>Who publishes this site</h2><p>MuftAI Editorial Team is the provisional publishing identity chosen by the site owner. It does not imply a particular team size, individual author or professional qualification.</p><h2>What is checked</h2><p>Updated listings link to official sources and say when those sources were read. Access in a particular country or account, output quality and export restrictions require separate tests. Where no test has been performed, the page says so.</p><h2>What is still being improved</h2><p>The existing content library is under review. Older claims may be outdated, and a directory listing is not a guarantee of free access. Tool comparisons will gain real prompts, outputs and screenshots as those tests become available.</p><p>Read the <a href="/pages/editorial-policy">editorial policy</a>, <a href="/pages/ai-content-disclosure">AI disclosure</a> and <a href="/pages/contact">contact page</a>.</p>''', 'page-about')

def generate_author_page():
    _trust_page(f'author/{AUTHOR_SLUG}.html', AUTHOR_NAME, '''<p>This is MuftAI's provisional collective publishing name. No personal biography, qualifications or headshot are claimed.</p><h2>Evidence you can inspect</h2><p>A source check records a provider URL and date. A hands-on test requires an actual input and output, platform, plan and limitations. These labels must not be substituted for each other.</p><h2>Current status</h2><p>The reviewed listings identify documentation checks. Original product tests and screenshots will be added only when they have actually been performed. Existing articles remain subject to correction.</p><p><a href="/pages/editorial-policy">Editorial standards</a> · <a href="/pages/about">About MuftAI</a> · <a href="/pages/contact">Corrections</a></p>''', 'page-about')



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


