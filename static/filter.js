// Client-side filter for the search page and the expression bank. Nothing leaves the browser.
(function () {
  var q = document.getElementById('q'), kind = document.getElementById('kind');
  var rows = [].slice.call(document.querySelectorAll('.row'));
  var chips = [].slice.call(document.querySelectorAll('[data-chip]'));
  var params = new URLSearchParams(location.search);
  var cur = params.get('kind') || 'all';
  if (q && params.get('q')) q.value = params.get('q').trim().slice(0, 200);
  if (kind) kind.value = cur;
  function run() {
    var terms = (q ? q.value : '').toLowerCase().split(/\s+/).filter(Boolean), n = 0;
    var k = kind ? kind.value : cur;
    rows.forEach(function (r) {
      var ok = (k === 'all' || r.dataset.kind === k || (k === 'expression' && r.classList.contains('expr'))) &&
        terms.every(function (t) { return r.dataset.text.indexOf(t) > -1; });
      r.hidden = !ok; if (ok) n++;
    });
    chips.forEach(function (c) { c.setAttribute('aria-pressed', c.dataset.chip === cur ? 'true' : 'false'); });
    document.querySelectorAll('#status .n').forEach(function (el) { el.textContent = n; });
  }
  if (q) q.addEventListener('input', run);
  if (kind) kind.addEventListener('change', function () { cur = kind.value; run(); });
  chips.forEach(function (c) { c.addEventListener('click', function () { cur = c.dataset.chip; run(); }); });
  run();
})();
