"""Privacy guardrail for a PUBLIC repo. Fails if personal data is about to be published.

Checks content/, data/, layouts/, static/, README and the built public/:
  - emails, phone numbers, Korean resident numbers, card-like numbers
  - Zoom / Meet / Teams meeting links, meeting IDs and passcodes
  - API keys / tokens / private keys
  - local input/blocklist.txt (real names, places, orgs; never committed) found anywhere in content or docs
  - names in roles / speakers / expressions.by that are not registered aliases (data/people.yaml)
Run:  python3 tests/check_privacy.py      (also runs as the pre-commit hook and in CI)
"""
from pathlib import Path
import re, sys
import yaml

root = Path(__file__).resolve().parents[1]
SCAN = ['content', 'data', 'layouts', 'archetypes', 'static', 'public', 'README.md']
EXT = {'.md', '.html', '.yaml', '.yml', '.toml', '.js', '.css', '.txt'}
RULES = {
    'email address': r'[\w.+-]+@[\w-]+(?:\.[\w-]+)+',
    'phone number': r'(?<!\d)(?:\+?82[-. ]?)?0?1[016789][-. ]?\d{3,4}[-. ]?\d{4}(?!\d)|(?<!\d)\(?\d{3}\)?[-. ]\d{3}[-. ]\d{4}(?!\d)|(?<!\d)0\d{1,2}[-. ]\d{3,4}[-. ]\d{4}(?!\d)',
    'resident registration no.': r'(?<!\d)\d{6}-?[1-4]\d{6}(?!\d)',
    'card-like number': r'(?<!\d)(?:\d{4}[- ]){3}\d{4}(?!\d)',
    'meeting link': r'(?:zoom\.us|zoomgov\.com|meet\.google\.com|teams\.microsoft\.com|webex\.com)/\S+',
    'meeting id / passcode': r'(?i)(?:meeting\s*id|passcode|password|비밀번호|암호|회의\s*id)\s*[:：]\s*\S+',
    'secret / token': r'(?i)(?:api[_-]?key|secret|token)\s*[:=]\s*[\'"]?[\w-]{16,}|gh[pousr]_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----',
}
# Documentation may *describe* the rules; only the sample patterns above matter in real content.
problems = []

def files():
    for item in SCAN:
        p = root / item
        for f in ([p] if p.is_file() else sorted(p.rglob('*')) if p.exists() else []):
            if f.is_file() and f.suffix in EXT:
                yield f

for f in files():
    text = f.read_text(errors='ignore')
    for name, rx in RULES.items():
        for m in re.finditer(rx, text):
            line = text.count('\n', 0, m.start()) + 1
            problems.append(f'{f.relative_to(root)}:{line}: {name}: {m.group(0)[:40]!r}')

allowed = set(yaml.safe_load((root / 'data/people.yaml').read_text()) or [])

def names(fm):
    r = fm.get('roles') or {}
    for v in r.values():
        yield from (v if isinstance(v, list) else [v])
    for s in fm.get('speakers') or []:
        yield s.get('name'); yield s.get('evaluator')
    for e in fm.get('expressions') or []:
        yield e.get('by')

for f in sorted((root / 'content').rglob('*.md')):
    text = f.read_text()
    m = re.match(r'---\n(.*?)\n---', text, re.S)
    if not m:
        continue
    for n in names(yaml.safe_load(m.group(1)) or {}):
        if n and n not in allowed:
            problems.append(f'{f.relative_to(root)}: name {n!r} is not an alias registered in data/people.yaml')

# Optional local blocklist: real names / places / orgs that must never appear (input/ is gitignored).
bl = root / 'input/blocklist.txt'
if bl.exists():
    terms = [t.strip() for t in bl.read_text().splitlines() if t.strip() and not t.startswith('#')]
    for f in files():
        text = f.read_text(errors='ignore')
        for t in terms:
            for m in re.finditer(r'(?<![\w])' + re.escape(t) + r'(?![\w])', text, re.I):
                problems.append(f'{f.relative_to(root)}:{text.count(chr(10), 0, m.start()) + 1}: blocklisted term {t!r}')

if problems:
    print('PRIVACY CHECK FAILED — remove or anonymise before publishing:\n')
    print('\n'.join(problems))
    sys.exit(1)
print('privacy check ok')
