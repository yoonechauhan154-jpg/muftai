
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
