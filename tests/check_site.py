"""Run after `hugo`: sanity-check the built site in public/."""
from pathlib import Path
import re
import re
site = Path(__file__).resolve().parents[1] / 'public'
home = (site / 'index.html').read_text()
for cls in ('hero wrap', 'lang-toggle', 'category-nav', 'entry-body', 'expr-grid'):
    assert cls.split()[0] in home, f'missing on home: {cls}'
for page in site.glob('meetings/*/index.html'):
    html = page.read_text()
    assert re.search(r'data-l="?en', html) and re.search(r'data-l="?ko', html), f'{page}: needs both languages'
exp = (site / 'expressions/index.html').read_text()
assert re.search(r'class="?row expr', exp), 'expression bank is empty'
print('ok')
