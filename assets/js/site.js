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
      if (e.key === 'Escape' && nav.classList.contains('is-open') && !document.querySelector('.sub-toggle[aria-expanded="true"]')) {
        toggle.setAttribute('aria-expanded', 'false');
        nav.classList.remove('is-open');
        toggle.focus();
      }
    });
  }

  /* ---- Menu items that open a small list of links ---- */
  var subToggles = Array.prototype.slice.call(document.querySelectorAll('.sub-toggle'));
  function setSub(btn, open) {
    btn.setAttribute('aria-expanded', String(open));
    var list = document.getElementById(btn.getAttribute('aria-controls'));
    if (list) list.classList.toggle('is-open', open);
  }
  function closeSubs(except) {
    subToggles.forEach(function (b) { if (b !== except && b.getAttribute('aria-expanded') === 'true') setSub(b, false); });
  }
  if (subToggles.length) {
    subToggles.forEach(function (b) {
      b.addEventListener('click', function () {
        var open = b.getAttribute('aria-expanded') === 'true';
        closeSubs(b);
        setSub(b, !open);
      });
      var item = b.parentNode;
      item.addEventListener('focusout', function (e) {
        if (e.relatedTarget && !item.contains(e.relatedTarget)) setSub(b, false);
      });
    });
    document.addEventListener('click', function (e) {
      if (!e.target.closest || !e.target.closest('.has-sub')) closeSubs(null);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key !== 'Escape') return;
      var openBtn = document.querySelector('.sub-toggle[aria-expanded="true"]');
      if (openBtn) { setTimeout(function () { closeSubs(null); openBtn.focus(); }, 0); }
    });
  }

  /* ---- Shop item photos: a small photo shows in the big spot when clicked ---- */
  var mainPic = document.querySelector('[data-product-main]');
  if (mainPic) {
    document.querySelectorAll('[data-product-thumb]').forEach(function (a) {
      a.addEventListener('click', function (e) {
        e.preventDefault();
        var img = a.querySelector('img');
        mainPic.src = a.getAttribute('href');
        if (img) mainPic.alt = img.alt;
        document.querySelectorAll('[data-product-thumb]').forEach(function (b) { b.removeAttribute('aria-current'); });
        a.setAttribute('aria-current', 'true');
      });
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
    /* Words come from "Words around the site" in the editor (data-* on the form). */
    function words(key, fallback) { return form.getAttribute('data-' + key) || fallback; }
    function esc(s) {
      return String(s).replace(/[&<>"']/g, function (c) {
        return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
      });
    }
    function run(q) {
      q = (q || '').trim().toLowerCase();
      list.innerHTML = '';
      if (!q) { status.textContent = words('hint', 'Type a word or two, like "Audi", "migration" or "lessons".'); return; }
      var terms = q.split(/\s+/);
      var hits = index.filter(function (item) {
        var hay = (item.title + ' ' + item.text + ' ' + item.kind).toLowerCase();
        return terms.every(function (w) { return hay.indexOf(w) !== -1; });
      });
      hits.sort(function (a, b) {
        var at = a.title.toLowerCase().indexOf(terms[0]) !== -1 ? 0 : 1;
        var bt = b.title.toLowerCase().indexOf(terms[0]) !== -1 ? 0 : 1;
        return at - bt;
      });
      status.textContent = hits.length === 0
        ? words('none', 'Nothing found for "[words]". Try a different word.').split('[words]').join(q)
        : words(hits.length === 1 ? 'one' : 'many', hits.length === 1 ? '1 result for "[words]".' : '[count] results for "[words]".')
            .split('[words]').join(q).split('[count]').join(String(hits.length));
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
      .catch(function () { status.textContent = words('failed', 'Search could not load. Please try again later.'); });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!index) return;
      var q = input.value;
      history.replaceState(null, '', '?q=' + encodeURIComponent(q));
      run(q);
    });
    input.addEventListener('input', function () { if (index) run(input.value); });
  }
  /* ---- Announcement bar: the close button hides it on this device ---- */
  var announce = document.getElementById('announce');
  var announceClose = announce && announce.querySelector('[data-announce-close]');
  if (announceClose) {
    announceClose.addEventListener('click', function () {
      announce.hidden = true;
      try { localStorage.setItem('tt.announce', announce.getAttribute('data-announce-key') || ''); } catch (e) {}
    });
  }

  /* ---- Events: past ones drop off on the visitor's own calendar day ---- */
  function todayKey() {
    var d = new Date();
    return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
  }
  document.querySelectorAll('[data-events]').forEach(function (sec) {
    var today = todayKey();
    var cards = sec.querySelectorAll('[data-event-end]');
    var shown = 0;
    cards.forEach(function (c) {
      if (!sec.hasAttribute('data-show-past') && c.getAttribute('data-event-end') < today) c.hidden = true;
      else shown++;
    });
    var empty = sec.querySelector('.events-empty');
    if (empty) empty.hidden = shown > 0;
  });

  /* ---- Countdown to a date ---- */
  document.querySelectorAll('[data-countdown]').forEach(function (sec) {
    var m = /^(\d{4})-(\d{2})-(\d{2})T(\d{1,2}):(\d{2})/.exec(sec.getAttribute('data-countdown') || '');
    if (!m) return;
    var target = new Date(+m[1], +m[2] - 1, +m[3], +m[4], +m[5]).getTime();
    var clock = sec.querySelector('[data-countdown-clock]');
    var done = sec.querySelector('[data-countdown-done]');
    var parts = {};
    ['d', 'h', 'm', 's'].forEach(function (k) { parts[k] = sec.querySelector('[data-cd="' + k + '"]'); });
    function tick() {
      var left = Math.max(0, Math.floor((target - Date.now()) / 1000));
      if (left === 0) { clock.hidden = true; done.hidden = false; return false; }
      clock.hidden = false; done.hidden = true;
      parts.d.textContent = Math.floor(left / 86400);
      parts.h.textContent = Math.floor(left % 86400 / 3600);
      parts.m.textContent = Math.floor(left % 3600 / 60);
      parts.s.textContent = left % 60;
      return true;
    }
    if (tick()) { var timer = setInterval(function () { if (!tick()) clearInterval(timer); }, 1000); }
  });

  /* ---- Embeds: load the other site only after the visitor clicks ---- */
  document.querySelectorAll('[data-embed-load]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var box = btn.closest('[data-embed-src]');
      var frame = document.createElement('iframe');
      frame.src = box.getAttribute('data-embed-src');
      frame.title = box.getAttribute('data-embed-title') || '';
      frame.loading = 'lazy';
      frame.allow = 'autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture';
      frame.setAttribute('allowfullscreen', '');
      frame.referrerPolicy = 'strict-origin-when-cross-origin';
      box.innerHTML = '';
      box.appendChild(frame);
      frame.focus();
    });
  });

  /* ---- Gentle fade-in while scrolling (Theme > Fade in) ---- */
  if (root.getAttribute('data-fade') === 'on' && 'IntersectionObserver' in window &&
      !(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches)) {
    var seen = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('is-visible'); seen.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px' });
    document.querySelectorAll('main > section, main > div > section, main > .divider').forEach(function (el) {
      if (el.getBoundingClientRect().top > window.innerHeight) { el.classList.add('fade-ready'); seen.observe(el); }
    });
  }
})();

/* Press kit: Copy buttons copy a bio's words. If copying is refused, the
   words are selected instead, ready for Ctrl+C or Cmd+C. */
(function () {
  function oldCopy(text) {
    var ta = document.createElement('textarea');
    ta.value = text; ta.setAttribute('readonly', ''); ta.style.position = 'fixed'; ta.style.opacity = '0';
    document.body.appendChild(ta); ta.select();
    var ok = false;
    try { ok = document.execCommand('copy'); } catch (e) { ok = false; }
    document.body.removeChild(ta);
    return ok;
  }
  function selectWords(el) {
    var range = document.createRange(); range.selectNodeContents(el);
    var sel = window.getSelection(); sel.removeAllRanges(); sel.addRange(range);
  }
  document.querySelectorAll('[data-copy]').forEach(function (btn) {
    var target = document.getElementById(btn.getAttribute('data-copy'));
    if (!target) return;
    btn.hidden = false;
    var first = btn.firstChild ? btn.firstChild.nodeValue : '';
    function done() {
      if (btn.firstChild) btn.firstChild.nodeValue = btn.getAttribute('data-copied') || 'Copied';
      setTimeout(function () { if (btn.firstChild) btn.firstChild.nodeValue = first; }, 2000);
    }
    function fallback(text) { if (oldCopy(text)) { done(); } else { selectWords(target); } }
    btn.setAttribute('aria-live', 'polite');
    btn.addEventListener('click', function () {
      var text = target.innerText.trim();
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(text).then(done, function () { fallback(text); });
      } else {
        fallback(text);
      }
    });
  });
})();
