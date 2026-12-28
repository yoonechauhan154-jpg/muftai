// The build sets this attribute to the content-fingerprinted search index.
const muftaiSearchIndexUrl = document.currentScript?.dataset.searchIndex || '/assets/search-index.json';
window.addEventListener('DOMContentLoaded', function () {
  const toggle = document.getElementById('mobileToggle');
  const menu = document.getElementById('mobile-menu');
  const setMenu = function (open, restoreFocus = false) {
    if (!toggle || !menu) return;
    menu.hidden = !open;
    toggle.setAttribute('aria-expanded', String(open));
    toggle.textContent = open ? 'Close menu' : 'Menu';
    if (restoreFocus) toggle.focus();
  };
  if (toggle && menu) {
    setMenu(false);
    toggle.addEventListener('click', () => setMenu(menu.hidden));
    menu.addEventListener('click', event => { if (event.target.closest('a')) setMenu(false); });
    document.addEventListener('click', event => {
      if (!menu.hidden && !menu.contains(event.target) && !toggle.contains(event.target)) setMenu(false);
    });
    document.addEventListener('keydown', event => {
      if (event.key === 'Escape' && !menu.hidden) { event.preventDefault(); setMenu(false, true); }
    });
    window.matchMedia('(max-width: 900px)').addEventListener('change', () => setMenu(false));
  }

  // Dismisses an informational storage notice; this is not an advertising CMP.
  const notice = document.getElementById('consentBanner');
  const dismiss = document.getElementById('consentAccept');
  const noticeKey = 'muftaiStorageNoticeDismissed';
  if (notice && dismiss) {
    let dismissed = false;
    try { dismissed = localStorage.getItem(noticeKey) === 'yes'; } catch (_) {}
    notice.hidden = dismissed;
    dismiss.addEventListener('click', () => {
      try { localStorage.setItem(noticeKey, 'yes'); } catch (_) {}
      notice.hidden = true;
    });
  }

  const input = document.getElementById('siteSearch');
  const results = document.getElementById('searchResults');
  if (!input || !results) return;
  const clear = document.getElementById('clearSearch');
  const status = document.getElementById('searchStatus');
  const suggested = document.getElementById('trendingSearches');
  const recent = document.getElementById('recentSearches');
  const key = 'muftaiRecentSearches';
  let index = [];
  let loaded = false;
  let failed = false;
  const normalize = value => String(value).normalize('NFKC').toLocaleLowerCase().trim();
  const readRecent = () => {
    try {
      const value = JSON.parse(localStorage.getItem(key) || '[]');
      return Array.isArray(value) ? value.filter(item => typeof item === 'string').slice(0, 5) : [];
    } catch (_) { return []; }
  };
  function renderTags(container, values) {
    if (!container) return;
    container.replaceChildren();
    for (const value of values) {
      const button = document.createElement('button');
      button.type = 'button'; button.className = 'search-tag'; button.textContent = value;
      button.addEventListener('click', () => { input.value = value; render(); remember(); input.focus(); });
      container.append(button);
    }
    if (!values.length) container.textContent = 'No recent searches yet.';
  }
  function remember() {
    const query = input.value.trim().slice(0, 160);
    if (!query) return;
    const values = [query, ...readRecent().filter(item => normalize(item) !== normalize(query))].slice(0, 5);
    try { localStorage.setItem(key, JSON.stringify(values)); } catch (_) {}
    renderTags(recent, values);
  }
  function hint(text) {
    const p = document.createElement('p'); p.className = 'search-hint'; p.textContent = text;
    results.replaceChildren(p);
  }
  function render() {
    const query = normalize(input.value);
    if (clear) clear.hidden = !query;
    if (status) status.textContent = '';
    if (!query) { hint('Search tools, guides, categories or CV resources.'); return; }
    if (failed) { hint('Search could not load. Please reload, or browse the categories using the menu.'); return; }
    if (!loaded) { hint('Loading search…'); return; }
    const words = query.split(/\s+/);
    const matches = index.filter(item => words.every(word => normalize(`${item.name} ${item.category} ${item.description}`).includes(word)))
      .sort((a, b) => Number(normalize(b.name).includes(query)) - Number(normalize(a.name).includes(query)));
    if (status) status.textContent = `${matches.length} result${matches.length === 1 ? '' : 's'}`;
    results.replaceChildren();
    if (!matches.length) { hint('No matching pages. Try a tool name or a shorter phrase.'); return; }
    for (const item of matches) {
      const link = document.createElement('a'); link.className = 'search-result'; link.href = item.url;
      for (const [tag, text] of [['strong', item.name], ['span', item.category], ['p', item.description]]) {
        const node = document.createElement(tag); node.textContent = text; link.append(node);
      }
      link.addEventListener('click', remember); results.append(link);
    }
  }
  renderTags(suggested, ['Hindi', 'CV builder', 'Ollama', 'HuggingChat', 'Runway']);
  renderTags(recent, readRecent());
  input.value = new URLSearchParams(location.search).get('q') || '';
  render();
  input.addEventListener('input', render);
  input.addEventListener('keydown', event => {
    if (event.key === 'Enter') { event.preventDefault(); remember(); }
  });
  input.addEventListener('focus', () => input.closest('.search-page')?.classList.add('focused'));
  input.addEventListener('blur', () => input.closest('.search-page')?.classList.remove('focused'));
  clear?.addEventListener('click', () => { input.value = ''; render(); input.focus(); });
  document.addEventListener('keydown', event => {
    const target = event.target;
    const editing = target instanceof HTMLElement && (target.matches('input, textarea, select') || target.isContentEditable);
    if (((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === 'k') || (event.key === '/' && !editing)) {
      event.preventDefault(); input.focus();
    }
    if (event.key === 'Escape' && target === input) { input.value = ''; render(); }
  });
  fetch(muftaiSearchIndexUrl).then(response => {
    if (!response.ok) throw new Error('Search index unavailable');
    return response.json();
  }).then(data => {
    if (!Array.isArray(data)) throw new Error('Invalid search index');
    index = data.filter(item => typeof item.name === 'string' && typeof item.description === 'string' &&
      typeof item.category === 'string' && typeof item.url === 'string' && /^\/(?!\/)/.test(item.url));
    loaded = true; render();
  }).catch(() => { failed = true; render(); });
});

// Motion layer: scroll reveal, card spotlight + gentle tilt. Transform/opacity only.
window.addEventListener('DOMContentLoaded', function () {
  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var targets = document.querySelectorAll(
    '.section-panel, .category-card, .tool-card, .blog-card, .faq-item, .compare-table, .content-figure, .related-link');
  if (!reduced && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
    targets.forEach(function (el, i) {
      el.classList.add('reveal');
      el.style.setProperty('--d', (i % 4) * 80 + 'ms');
      io.observe(el);
    });
  }
  if (!reduced && window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
    document.querySelectorAll('.category-card, .tool-card, .blog-card').forEach(function (card) {
      card.addEventListener('pointermove', function (ev) {
        var r = card.getBoundingClientRect();
        var x = (ev.clientX - r.left) / r.width, y = (ev.clientY - r.top) / r.height;
        card.style.setProperty('--mx', (x * 100) + '%');
        card.style.setProperty('--my', (y * 100) + '%');
        card.style.transform = 'perspective(900px) rotateX(' + ((0.5 - y) * 5).toFixed(2) +
          'deg) rotateY(' + ((x - 0.5) * 5).toFixed(2) + 'deg) translateY(-5px)';
      });
      card.addEventListener('pointerleave', function () { card.style.transform = ''; });
    });
  }
});
