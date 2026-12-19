// EN / 한 toggle. Choice is kept in localStorage; ?lang=en|ko overrides it.
(function () {
  var root = document.documentElement;
  var btn = document.getElementById('lang-toggle');
  function sync(l) {
    root.dataset.lang = l; root.lang = l;
    try { localStorage.setItem('tm-lang', l); } catch (e) {}
    if (btn) btn.setAttribute('aria-pressed', l === 'en' ? 'true' : 'false');
    var t = document.querySelector('meta[name=title-' + l + ']'); if (t) document.title = t.content;
    document.querySelectorAll('[data-ph-' + l + ']').forEach(function (el) { el.placeholder = el.getAttribute('data-ph-' + l); });
    // The table of contents lists headings of both languages; show only the active one.
    document.querySelectorAll('.article-sidebar a[href^="#"]').forEach(function (a) {
      var h = document.getElementById(decodeURIComponent(a.hash.slice(1)));
      var w = h && h.closest('[data-l]');
      var li = a.closest('li'); if (li) li.hidden = !!(w && w.dataset.l !== l);
    });
  }
  sync(root.dataset.lang || 'ko');
  if (btn) btn.addEventListener('click', function () { sync(root.dataset.lang === 'en' ? 'ko' : 'en'); });
})();
