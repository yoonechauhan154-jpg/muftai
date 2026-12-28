/* MuftAI feedback form: opens the dialog, validates locally, posts to
   /api/feedback. No external scripts, no fonts, no storage, no analytics.
   The recipient address and the API key live in Cloudflare environment
   variables and are never present in this file. */
(function () {
  'use strict';
  var UNIQUE = 'Feedback is temporarily unavailable. Please use the Contact page.';
  var started = Date.now();

  var dialog = document.getElementById('muftaiFeedbackDialog');
  var toggle = document.getElementById('muftaiFeedbackToggle');
  if (!dialog || !toggle) { return; }
  var card = dialog.querySelector('.muftai-feedback-card');
  var closeBtn = document.getElementById('muftaiFeedbackClose');
  var lastFocus = null;

  function status(form, message, kind) {
    var box = form.querySelector('[data-muftai-status]');
    if (!box) { return; }
    box.textContent = message || '';
    box.className = 'muftai-feedback-status' + (kind ? ' is-' + kind : '');
  }

  function field(form, name) { return form.querySelector('[name="' + name + '"]'); }

  function currentPage() {
    return window.location.pathname + window.location.search;
  }

  function open(type) {
    var form = dialog.querySelector('[data-muftai-feedback]');
    if (!form) { return; }
    lastFocus = document.activeElement;
    var select = field(form, 'type');
    if (select && type) { select.value = type; }
    var page = field(form, 'page');
    if (page) { page.value = currentPage(); }
    status(form, '');
    dialog.hidden = false;
    toggle.setAttribute('aria-expanded', 'true');
    var message = field(form, 'message');
    (message || closeBtn || toggle).focus();
  }

  function close() {
    dialog.hidden = true;
    toggle.setAttribute('aria-expanded', 'false');
    if (lastFocus && lastFocus.focus) { lastFocus.focus(); }
  }

  toggle.addEventListener('click', function () { open(''); });
  if (closeBtn) { closeBtn.addEventListener('click', close); }
  dialog.addEventListener('click', function (event) {
    if (event.target === dialog) { close(); }
    if (event.target && event.target.hasAttribute('data-muftai-cancel')) { close(); }
  });

  document.addEventListener('keydown', function (event) {
    if (dialog.hidden) { return; }
    if (event.key === 'Escape') { close(); return; }
    if (event.key !== 'Tab') { return; }
    var focusable = card ? card.querySelectorAll(
      'a[href], button:not([disabled]), input:not([disabled]), select:not([disabled]), textarea:not([disabled])') : [];
    if (!focusable.length) { return; }
    var first = focusable[0];
    var last = focusable[focusable.length - 1];
    if (event.shiftKey && document.activeElement === first) {
      event.preventDefault(); last.focus();
    } else if (!event.shiftKey && document.activeElement === last) {
      event.preventDefault(); first.focus();
    }
  });

  document.addEventListener('click', function (event) {
    var opener = event.target && event.target.closest && event.target.closest('.muftai-feedback-open');
    if (opener) {
      event.preventDefault();
      open(opener.getAttribute('data-feedback-type') || '');
    }
  });

  function submit(form) {
    var button = form.querySelector('[data-muftai-submit]');
    var message = (field(form, 'message').value || '').trim();
    var email = (field(form, 'email').value || '').trim();
    if (message.length < 10 || message.length > 2000) {
      status(form, 'Please write between 10 and 2000 characters.', 'error');
      field(form, 'message').focus();
      return;
    }
    if (email && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) {
      status(form, 'That reply email does not look right.', 'error');
      field(form, 'email').focus();
      return;
    }
    if (button.disabled) { return; }
    button.disabled = true;
    status(form, 'Sending…');
    fetch('/api/feedback', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        type: field(form, 'type').value,
        message: message,
        email: email,
        page: currentPage(),
        company: field(form, 'company').value,
        elapsed: Date.now() - started
      })
    }).then(function (response) {
      return response.json().catch(function () { return {}; }).then(function (data) {
        return { ok: response.ok, data: data };
      });
    }).then(function (result) {
      button.disabled = false;
      if (result.ok) {
        form.reset();
        var page = field(form, 'page');
        if (page) { page.value = currentPage(); }
        status(form, 'Thanks — your feedback was sent.', 'ok');
      } else {
        status(form, (result.data && result.data.error) || UNIQUE, 'error');
      }
    }).catch(function () {
      button.disabled = false;
      status(form, UNIQUE, 'error');
    });
  }

  Array.prototype.forEach.call(document.querySelectorAll('[data-muftai-feedback]'), function (form) {
    form.addEventListener('submit', function (event) {
      event.preventDefault();
      submit(form);
    });
  });
}());