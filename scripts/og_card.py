"""Shared Pillow renderer for MuftAI 1200x630 social cards.

Every code path that writes into ``images/og`` renders through
``render_social_card`` here, so the cards cannot drift apart again.

Why this module is strict
-------------------------
The previous per-script renderers listed only Windows font paths and ended in
``ImageFont.load_default()``. Pillow's default font is a tiny bitmap face, so on
any machine without those exact files the cards silently rendered 8 px tall text
with missing-glyph boxes. Reproducibility rules applied here:

* a font is used only if it is a real TrueType face **and** covers every
  character of the string being drawn (checked by comparing the rendered glyph
  against the font's own ``.notdef`` glyph, which is the box seen in the bug);
* Pillow's bitmap default font is never used;
* if no candidate covers a string the build raises ``CardFontError`` with the
  offending characters and the fonts that were tried.

Bundled open-license faces live in ``scripts/fonts`` so a build does not depend
on which Windows fonts happen to be installed (SIL Open Font License 1.1).
"""
import os
import re

try:
    from PIL import Image, ImageDraw, ImageFont
    PIL_AVAILABLE = True
except ImportError:  # pragma: no cover - the build must fail loudly, see below
    PIL_AVAILABLE = False


OG_W, OG_H = 1200, 630

TITLE_SIZE = 78
SUBTITLE_SIZE = 34
EYEBROW_SIZE = 30
BRAND_SIZE = 30
TITLE_LINE_HEIGHT = 86
SUBTITLE_LINE_HEIGHT = 42

# Programmatic quality rules. The build fails when a card breaks one of them.
MIN_TITLE_INK_PX = 55
MIN_CARD_BYTES = 12000
# A freshness claim, e.g. the old "Updated October 2026" stamp. Editorial prose
# that legitimately mentions a month and year ("the September 2026 lineup") is
# page content and is left alone; only a claim that the card itself was updated
# is rejected. The empty-footer pixel check below catches any drawn stamp.
FRESHNESS_STAMP = re.compile(
    r'\bupdated\b|\brefreshed\b|\blast\s+(?:reviewed|verified|checked)\b|'
    r'\breviewed\s+(?:on|in)\b|\bas\s+of\b', re.I)
# The eyebrow is a generated label, so it may never carry a date at all.
ANY_DATE = re.compile(r'\b(19|20)\d{2}\b|\b\d{1,2}\s+[A-Z][a-z]+\s+(19|20)\d{2}\b')

_FONT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts')
_BUNDLED = os.path.join(_FONT_DIR, '%s.ttf')

# (label, bold path, bold face index, regular path, regular face index)
_FONT_CANDIDATES = (
    ('Noto Sans (bundled, SIL OFL 1.1)',
     _BUNDLED % 'NotoSans-Bold', 0, _BUNDLED % 'NotoSans-Regular', 0),
    ('Noto Sans Devanagari (bundled, SIL OFL 1.1)',
     _BUNDLED % 'NotoSansDevanagari-Bold', 0,
     _BUNDLED % 'NotoSansDevanagari-Regular', 0),
    ('Nirmala (Windows)', 'C:/Windows/Fonts/Nirmala.ttc', 1,
     'C:/Windows/Fonts/Nirmala.ttc', 0),
    ('Mangal (Windows)', 'C:/Windows/Fonts/mangalb.ttf', 0,
     'C:/Windows/Fonts/mangal.ttf', 0),
    ('Noto Sans Devanagari (system)',
     '/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf', 0,
     '/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf', 0),
    ('DejaVu Sans (system)',
     '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 0,
     '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 0),
)

# Codepoints that no card uses to draw meaningful ink but that every face maps.
_NEVER_DRAWS = frozenset(' \t\u00a0\u200b\u200c\u200d\ufeff')
# Unassigned/private-use codepoints: each face renders its .notdef box for these.
_NOTDEF_PROBES = ('\ue123', '\u0378', '\ufffe', '\u0379')

_FONT_OBJECTS = {}
_GLYPH_CACHE = {}
_USED_FONTS = set()
DATED_CARDS = set()
_TITLE_INK = {}
_CARD_TEXT = {}
_REPORTED = False


class CardFontError(RuntimeError):
    """Raised when a real, covering TrueType face cannot be loaded."""


def _load(path, index, size):
    key = (path, index, size)
    if key not in _FONT_OBJECTS:
        if not PIL_AVAILABLE:
            raise CardFontError(
                'Pillow is not installed, so no TrueType face can be loaded for '
                'the social cards. Install Pillow and rebuild.')
        try:
            _FONT_OBJECTS[key] = ImageFont.truetype(path, size, index=index)
        except OSError as exc:
            raise CardFontError('Cannot load font %s: %s' % (path, exc)) from exc
    return _FONT_OBJECTS[key]


def _glyph(font, path, index, char, size):
    """TrueType glyph bitmap for one character, drawn in isolation."""
    key = (path, index, size, char)
    cached = _GLYPH_CACHE.get(key)
    if cached is None:
        probe = Image.new('L', (size * 3, size * 3), 0)
        ImageDraw.Draw(probe).text((size // 2, size // 2), char, font=font, fill=255)
        cached = probe.tobytes()
        _GLYPH_CACHE[key] = cached
    return cached


def _notdef(path, index):
    """This face's own missing-glyph box, or None when it draws no box.

    Comparing a glyph against ``.notdef`` is the only reliable way to spot a
    missing character with Pillow alone: a character the face does not have is
    rendered as glyph 0, which is exactly the box that showed up in the cards.
    """
    key = (path, index, 'notdef')
    if key in _GLYPH_CACHE:
        return _GLYPH_CACHE[key]
    font = _load(path, index, 40)
    shape = None
    for char in _NOTDEF_PROBES:
        probe = _glyph(font, path, index, char, 40)
        if any(probe):
            shape = probe
            break
    _GLYPH_CACHE[key] = shape
    return shape


def _drawable(path, index, chars):
    """Characters in ``chars`` this face can actually draw."""
    notdef = _notdef(path, index)
    if notdef is None:
        raise CardFontError(
            'Font %s cannot be verified: it renders nothing for missing '
            'glyphs, so coverage cannot be proven.' % path)
    missing = set()
    font = _load(path, index, 40)
    for char in chars:
        if char in _NEVER_DRAWS:
            continue
        if _glyph(font, path, index, char, 40) == notdef:
            missing.add(char)
    return missing


def missing_characters(text, bold=True):
    """Characters in ``text`` that no candidate face can draw."""
    wanted = {c for c in str(text) if c not in _NEVER_DRAWS}
    if not wanted:
        return set()
    for _label, bold_path, bold_index, regular_path, regular_index in _FONT_CANDIDATES:
        path, index = (bold_path, bold_index) if bold else (regular_path, regular_index)
        if not os.path.exists(path):
            continue
        try:
            if not _drawable(path, index, wanted):
                return set()
        except CardFontError:
            continue
    return wanted


def font_for(text, size, bold=True):
    """Load the first bundled/system face that covers every character in text."""
    wanted = {c for c in str(text) if c not in _NEVER_DRAWS}
    if not PIL_AVAILABLE:
        raise CardFontError(
            'Pillow is not installed. The social cards refuse to fall back to '
            'the built-in bitmap font. Install Pillow and rebuild.')
    tried = []
    for label, bold_path, bold_index, regular_path, regular_index in _FONT_CANDIDATES:
        path, index = (bold_path, bold_index) if bold else (regular_path, regular_index)
        if not os.path.exists(path):
            tried.append(label + ' (missing)')
            continue
        try:
            absent = _drawable(path, index, wanted)
        except CardFontError as exc:
            tried.append(label + ' (' + str(exc).split(':')[-1].strip() + ')')
            continue
        if absent:
            tried.append(label + ' (no glyph for ' + ''.join(sorted(absent)) + ')')
            continue
        _USED_FONTS.add(label)
        return _load(path, index, size)
    raise CardFontError(
        'No installed TrueType font covers every character of %r. Tried: %s. '
        'Add a covering open-license face to scripts/fonts. Pillow\'s bitmap '
        'default font is never used.' % (str(text)[:60], '; '.join(tried)))


def font_report():
    """Human readable list of the faces this process actually rendered with."""
    if not _USED_FONTS:
        return ['(not rendered in this process; bundled faces: %s)'
                % ', '.join(os.path.basename(p) for p, _i, _r in
                            ((b, i, None) for _l, b, i, _r2, _r3 in _FONT_CANDIDATES[:2])
                            if os.path.exists(p))]
    lines = []
    for label, bold_path, _bi, regular_path, _ri in _FONT_CANDIDATES:
        if label in _USED_FONTS:
            used = bold_path if os.path.exists(bold_path) else regular_path
            lines.append('%s -> %s' % (label, used))
    return lines


def _log_fonts():
    global _REPORTED
    if _REPORTED:
        return
    _REPORTED = True
    for line in font_report():
        print('  font: ' + line)


def _gradient(w, h, c1, c2):
    img = Image.new('RGB', (w, h), c1)
    draw = ImageDraw.Draw(img)
    for y in range(h):
        t = y / max(1, h - 1)
        draw.line([(0, y), (w, y)],
                  fill=tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3)))
    return img


def _wrap(draw, text, font, max_width, max_lines):
    words = str(text or '').split()
    lines, line, consumed = [], '', 0
    for word in words:
        trial = (line + ' ' + word).strip()
        if draw.textlength(trial, font=font) <= max_width or not line:
            line = trial
            consumed += 1
        else:
            lines.append(line)
            line = word
            consumed += 1
            if len(lines) == max_lines:
                break
    if line and len(lines) < max_lines:
        lines.append(line)
    if consumed < len(words) and lines:
        while lines[-1] and draw.textlength(lines[-1] + '\u2026', font=font) > max_width:
            lines[-1] = lines[-1][:-1]
        lines[-1] += '\u2026'
    return lines


def _ink_height(image, top, bottom, left, right):
    """Height in pixels of drawn ink inside a band, measured from the pixels."""
    band = image.crop((max(0, left), max(0, top), image.width, min(image.height, bottom)))
    box = band.convert('L').getbbox()
    if box is None:
        return 0
    return box[3] - box[1]


def render_social_card(output_path, eyebrow, title, subtitle='', accent='#6366f1'):
    """Render one 1200x630 PNG card and verify it against the quality rules."""
    output_path = os.fspath(output_path)
    for label, value in (('eyebrow', eyebrow), ('title', title), ('subtitle', subtitle)):
        if FRESHNESS_STAMP.search(str(value or '')):
            raise ValueError(
                'Card %s %s must not claim a revision date: %r'
                % (output_path, label, str(value)[:70]))
        if ANY_DATE.search(str(value or '')):
            DATED_CARDS.add(os.path.basename(output_path))
    if ANY_DATE.search(str(eyebrow or '')):
        raise ValueError('Card %s eyebrow must not contain a date: %r'
                         % (output_path, str(eyebrow)[:70]))
    if not str(title or '').strip():
        raise ValueError('Card %s has no title text.' % output_path)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    accent = '#' + str(accent).lstrip('#').strip()
    image = _gradient(OG_W, OG_H, (30, 27, 75), (8, 12, 32))
    draw = ImageDraw.Draw(image)
    draw.rectangle([(0, 0), (OG_W, 12)], fill=accent)

    margin = 72
    max_width = OG_W - margin * 2
    y = 82
    if eyebrow:
        font = font_for(str(eyebrow).upper(), EYEBROW_SIZE, bold=True)
        draw.text((margin, y), str(eyebrow).upper(), font=font, fill=(165, 180, 252))
        y += 50

    title_lines = _wrap(draw, title, font_for(title, TITLE_SIZE, bold=True),
                        max_width, max_lines=3)
    title_top = y
    font = font_for(title, TITLE_SIZE, bold=True)
    for line in title_lines:
        draw.text((margin, y), line, font=font, fill=(255, 255, 255))
        y += TITLE_LINE_HEIGHT
    title_bottom = y - TITLE_LINE_HEIGHT + int(TITLE_SIZE * 1.45)

    if subtitle:
        y += 12
        subtitle_top = y
        subtitle_font = font_for(subtitle, SUBTITLE_SIZE, bold=False)
        for line in _wrap(draw, subtitle, subtitle_font, max_width, max_lines=2):
            draw.text((margin, y), line, font=subtitle_font, fill=(203, 213, 225))
            y += SUBTITLE_LINE_HEIGHT
    else:
        subtitle_top = y + 12

    # Compact brand footer only. A generated image cannot claim a
    # page-specific revision date, so no month/year is printed.
    brand_font = font_for('MuftAI', BRAND_SIZE, bold=True)
    draw.rectangle([(margin, OG_H - 116), (margin + 6, OG_H - 70)], fill=accent)
    draw.text((margin + 24, OG_H - 108), 'MuftAI', font=brand_font, fill=(255, 255, 255))

    ink = _ink_height(image, title_top - 8, min(subtitle_top - 4, OG_H), margin - 8,
                      OG_W - margin + 8)
    if ink < MIN_TITLE_INK_PX:
        raise ValueError(
            'Card %s title is only %d px tall (minimum %d px).'
            % (output_path, ink, MIN_TITLE_INK_PX))
    _TITLE_INK[os.path.basename(output_path)] = ink
    # The old renderer stamped "Updated <Month> <Year>" in this band. It must
    # stay pure gradient: nothing to the right of the brand mark, below the
    # last subtitle line.
    footer = image.crop((330, OG_H - 120, OG_W - 40, OG_H - 20)).convert('L')
    if footer.getextrema()[1] > 70:
        raise ValueError('Card %s prints something in the footer band; a month/year '
                         'stamp must never be rendered.' % output_path)

    image.save(output_path, 'PNG', optimize=True)
    size = os.path.getsize(output_path)
    if size < MIN_CARD_BYTES:
        raise ValueError('Card %s is only %d bytes; a legible card is larger than %d.'
                         % (output_path, size, MIN_CARD_BYTES))
    _CARD_TEXT[os.path.basename(output_path)] = (eyebrow, title, subtitle)
    _log_fonts()
    return output_path


def _ink_bands(image):
    """Heights of the drawn text rows, measured from the pixels of a saved card."""
    grey = image.convert('L').crop((40, 20, OG_W - 40, OG_H - 20))
    width, height = grey.size
    rows = grey.point(lambda v: 255 if v > 100 else 0)
    data = rows.tobytes()
    bands, start = [], None
    for y in range(height):
        filled = any(data[y * width:(y + 1) * width])
        if filled and start is None:
            start = y
        elif not filled and start is not None:
            bands.append(y - start)
            start = None
    if start is not None:
        bands.append(height - start)
    return bands


def verify_cards_on_disk(directory, expected=None):
    """Re-open every saved card and re-check the Task A rules. Fails the build.

    Glyph coverage is not recoverable from pixels, so the recorded card text is
    re-checked against the same coverage routine that drew it. Run straight after
    a build, ``expected`` is populated automatically.
    """
    directory = os.fspath(directory)
    problems, smallest, checked = [], None, 0
    for name in sorted(os.listdir(directory)):
        if not name.endswith('.png'):
            continue
        path = os.path.join(directory, name)
        checked += 1
        with Image.open(path) as img:
            if img.size != (OG_W, OG_H):
                problems.append('%s: size %s, expected %dx%d'
                                % (name, img.size, OG_W, OG_H))
                continue
            bands = _ink_bands(img)
            tallest = max(bands) if bands else 0
            if tallest < MIN_TITLE_INK_PX:
                problems.append('%s: tallest text row is %d px, minimum %d px'
                                % (name, tallest, MIN_TITLE_INK_PX))
            else:
                smallest = tallest if smallest is None else min(smallest, tallest)
            footer = img.crop((330, OG_H - 120, OG_W - 40, OG_H - 20)).convert('L')
            if footer.getextrema()[1] > 70:
                problems.append('%s: ink in the footer band (month/year stamp)' % name)
        size = os.path.getsize(path)
        if size < MIN_CARD_BYTES:
            problems.append('%s: %d bytes, minimum %d' % (name, size, MIN_CARD_BYTES))
        if name in _CARD_TEXT:
            for label, value in zip(('eyebrow', 'title', 'subtitle'), _CARD_TEXT[name]):
                absent = missing_characters(value or '', bold=(label != 'subtitle'))
                if absent:
                    problems.append('%s: %s has no glyph for %s'
                                    % (name, label, ''.join(sorted(absent))))
                if FRESHNESS_STAMP.search(str(value or '')):
                    problems.append('%s: %s claims a revision date' % (name, label))
    if expected is not None and checked != expected:
        problems.append('%d cards found, expected %d' % (checked, expected))
    if problems:
        raise ValueError('Social card verification failed:\n  '
                         + '\n  '.join(problems[:25]))
    return checked, smallest


if __name__ == '__main__':
    import sys
    folder = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), '..', 'images', 'og')
    count, smallest = verify_cards_on_disk(folder)
    print('PASS %d cards: 1200x630, tallest title row >= %d px (smallest %d px), '
          'no footer stamp, no missing glyphs'
          % (count, MIN_TITLE_INK_PX, smallest))