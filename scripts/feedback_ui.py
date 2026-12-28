"""Shared feedback markup for MuftAI.

Imported by scripts/parts/07_helpers.py (which the generator parts use) and by
scripts/publish_post.py, so the button, the dialog and the footer strip are
byte-identical on every page no matter which script rendered it.

The recipient address is deliberately absent from this module. The Pages
Function reads it from the Cloudflare Pages variable FEEDBACK_TO_EMAIL at
request time, so the address never reaches HTML, JS, CSS, JSON or a report.
"""

FEEDBACK_TYPES = ('Problem', 'Complaint', 'Wrong information', 'Suggestion', 'Other')
FEEDBACK_UNAVAILABLE = 'Feedback is temporarily unavailable. Please use the Contact page.'
FEEDBACK_PAGE_PATH = 'pages/feedback.html'
FEEDBACK_WIDGET_MARKER = 'muftai-feedback-fab'


def feedback_form_html(prefix):
    """One labelled, keyboard-usable form. `prefix` keeps ids unique when the
    dialog form and the /pages/feedback page form share one document."""
    options = ''.join(f'<option value="{t}">{t}</option>' for t in FEEDBACK_TYPES)
    return f'''<form class="muftai-feedback-form" data-muftai-feedback novalidate>
<div class="muftai-field"><label for="{prefix}-type">What is this about?</label>
<select id="{prefix}-type" name="type" required>{options}</select></div>
<div class="muftai-field"><label for="{prefix}-message">Your message</label>
<textarea id="{prefix}-message" name="message" rows="5" required minlength="10" maxlength="2000" aria-describedby="{prefix}-hint"></textarea>
<p class="muftai-hint" id="{prefix}-hint">Between 10 and 2000 characters.</p></div>
<div class="muftai-field"><label for="{prefix}-email">Reply email (optional)</label>
<input type="email" id="{prefix}-email" name="email" maxlength="254" autocomplete="email" placeholder="Only if you want a reply"></div>
<div class="muftai-honeypot" aria-hidden="true"><label for="{prefix}-company">Company</label>
<input type="text" id="{prefix}-company" name="company" tabindex="-1" autocomplete="off"></div>
<input type="hidden" name="page" value="">
<p class="muftai-feedback-status" data-muftai-status role="status" aria-live="polite"></p>
<div class="muftai-feedback-actions">
<button type="submit" class="button button-primary" data-muftai-submit>Send feedback</button>
<button type="button" class="button button-secondary" data-muftai-cancel>Cancel</button>
</div>
</form>'''


def feedback_widget_html():
    """The fixed Feedback button and its dialog. Injected into every page,
    including the hand-written CV builder app page."""
    return f'''<button class="muftai-feedback-fab" type="button" id="muftaiFeedbackToggle" aria-haspopup="dialog" aria-expanded="false" aria-controls="muftaiFeedbackDialog">Feedback</button>
<div class="muftai-feedback-dialog" id="muftaiFeedbackDialog" role="dialog" aria-modal="true" aria-labelledby="muftaiFeedbackTitle" hidden>
<div class="muftai-feedback-card">
<div class="muftai-feedback-head"><strong id="muftaiFeedbackTitle">Send feedback</strong>
<button type="button" class="muftai-feedback-close" id="muftaiFeedbackClose" aria-label="Close the feedback form">&#10005;</button></div>
{feedback_form_html('fb')}
<p class="muftai-feedback-privacy">Feedback is emailed straight to the site owner. Please do not send passwords, card numbers or any sensitive personal data.</p>
</div>
</div>
<script defer src="/assets/feedback.js"></script>'''


def render_feedback_strip():
    """Footer strip on every page: a mistake here should be one click to report."""
    return ('<div class="footer-feedback-strip">'
            '<strong>Found a mistake or a problem?</strong> '
            '<a href="/pages/feedback">Send feedback</a>'
            '</div>')


def render_report_error(label='Report an error on this page', fb_type='Wrong information'):
    """Small per-page link on listings and guides. Opens the same dialog with the
    current page URL already filled in, so nobody has to type the address."""
    return ('<p class="report-error"><button type="button" class="muftai-feedback-open" '
            f'data-feedback-type="{fb_type}">{label}</button></p>')