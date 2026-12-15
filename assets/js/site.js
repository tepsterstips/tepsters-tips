/* Tepsters Tips: small site behaviors. No tracking cookies, no pop-ups. */
(function () {
  'use strict';
  var root = document.documentElement;

  /* ---- Mobile menu ---- */
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('site-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = toggle.getAttribute('aria-expanded') === 'true';
      toggle.setAttribute('aria-expanded', String(!open));
      nav.classList.toggle('is-open', !open);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('is-open')) {
        toggle.setAttribute('aria-expanded', 'false');
        nav.classList.remove('is-open');
        toggle.focus();
      }
    });
  }

  /* ---- Display options: text size and contrast ---- */
  var panel = document.getElementById('display-panel');
  var opener = document.querySelector('[data-display-toggle]');
  function save(key, value) {
    try { value ? localStorage.setItem(key, value) : localStorage.removeItem(key); } catch (e) {}
  }
  function syncButtons() {
    var t = root.getAttribute('data-text') || '';
    var c = root.getAttribute('data-contrast') || '';
    document.querySelectorAll('[data-text-size]').forEach(function (b) {
      b.setAttribute('aria-pressed', String(b.getAttribute('data-text-size') === t));
    });
    document.querySelectorAll('[data-contrast-mode]').forEach(function (b) {
      b.setAttribute('aria-pressed', String(b.getAttribute('data-contrast-mode') === c));
    });
  }
  function setPanel(open) {
    if (!panel || !opener) return;
    panel.hidden = !open;
    opener.setAttribute('aria-expanded', String(open));
    if (open) { var first = panel.querySelector('button[aria-pressed="true"]'); if (first) first.focus(); }
  }
  if (panel && opener) {
    opener.addEventListener('click', function () { setPanel(panel.hidden); });
    panel.querySelectorAll('[data-text-size]').forEach(function (b) {
      b.addEventListener('click', function () {
        var v = b.getAttribute('data-text-size');
        v ? root.setAttribute('data-text', v) : root.removeAttribute('data-text');
        save('tt.textSize', v); syncButtons();
      });
    });
    panel.querySelectorAll('[data-contrast-mode]').forEach(function (b) {
      b.addEventListener('click', function () {
        var v = b.getAttribute('data-contrast-mode');
        v ? root.setAttribute('data-contrast', v) : root.removeAttribute('data-contrast');
        save('tt.contrast', v); syncButtons();
      });
    });
    var closer = panel.querySelector('[data-display-close]');
    if (closer) closer.addEventListener('click', function () { setPanel(false); opener.focus(); });
    panel.addEventListener('keydown', function (e) { if (e.key === 'Escape') { setPanel(false); opener.focus(); } });
    syncButtons();
  }

  /* ---- Count clicks on YouTube / Amazon links (only if visitor counts are on) ---- */
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('[data-track]');
    if (!a || !window.goatcounter || !window.goatcounter.count) return;
    window.goatcounter.count({
      path: 'click-' + a.getAttribute('data-track'),
      title: a.getAttribute('href') || '',
      event: true
    });
  });

  /* ---- Site search (search page only) ---- */
  var form = document.getElementById('search-form');
  if (form) {
    var input = document.getElementById('search-input');
    var list = document.getElementById('search-results');
    var status = document.getElementById('search-status');
    var index = null;
    function esc(s) {
      return String(s).replace(/[&<>"']/g, function (c) {
        return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
      });
    }
    function run(q) {
      q = (q || '').trim().toLowerCase();
      list.innerHTML = '';
      if (!q) { status.textContent = 'Type a word or two, like "Audi", "migration" or "lessons".'; return; }
      var words = q.split(/\s+/);
      var hits = index.filter(function (item) {
        var hay = (item.title + ' ' + item.text + ' ' + item.kind).toLowerCase();
        return words.every(function (w) { return hay.indexOf(w) !== -1; });
      });
      hits.sort(function (a, b) {
        var at = a.title.toLowerCase().indexOf(words[0]) !== -1 ? 0 : 1;
        var bt = b.title.toLowerCase().indexOf(words[0]) !== -1 ? 0 : 1;
        return at - bt;
      });
      status.textContent = hits.length === 0
        ? 'Nothing found for "' + q + '". Try a different word.'
        : hits.length + (hits.length === 1 ? ' result' : ' results') + ' for "' + q + '".';
      list.innerHTML = hits.slice(0, 40).map(function (h) {
        var ext = /^https?:/.test(h.url);
        return '<li><span class="kind">' + esc(h.kind) + '</span><br><a href="' + esc(h.url) + '"' +
          (ext ? ' rel="noopener"' : '') + '>' + esc(h.title) + (ext ? ' <span class="sr-only">(opens on YouTube)</span>' : '') +
          '</a>' + (h.text ? '<p>' + esc(h.text.slice(0, 180)) + (h.text.length > 180 ? '…' : '') + '</p>' : '') + '</li>';
      }).join('');
    }
    fetch(form.getAttribute('data-index'))
      .then(function (r) { return r.json(); })
      .then(function (data) {
        index = data;
        var q = new URLSearchParams(location.search).get('q') || '';
        input.value = q;
        run(q);
      })
      .catch(function () { status.textContent = 'Search could not load. Please try again later.'; });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!index) return;
      var q = input.value;
      history.replaceState(null, '', '?q=' + encodeURIComponent(q));
      run(q);
    });
    input.addEventListener('input', function () { if (index) run(input.value); });
  }
})();
