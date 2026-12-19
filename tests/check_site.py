"""Run after `hugo`: sanity-check the built site in public/."""
from pathlib import Path
import re
site = Path(__file__).resolve().parents[1] / 'public'
home = (site / 'index.html').read_text()
for cls in ('hero wrap', 'lang-toggle', 'category-nav', 'entry-body', 'expr-grid'):
    assert cls in home, f'missing on home: {cls}'
for page in site.glob('meetings/*/index.html'):
    html = page.read_text()
    assert 'data-l="en"' in html and 'data-l="ko"' in html, f'{page}: needs both languages'
exp = (site / 'expressions/index.html').read_text()
assert 'class="row expr"' in exp, 'expression bank is empty'
print('ok')
