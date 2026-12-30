"""Coverage gate for the expression bank (local, uses input/ which is never committed).

input/candidates.txt   one phrase per line = everything found worth keeping (from tools/sweep.py + reading)
input/skipped.txt      `phrase | reason`   = candidates deliberately left out
Fails if a candidate is neither in a meeting's expressions nor in skipped.txt.
Pass a meeting folder:  python3 tests/check_coverage.py content/meetings/2026-12-18-...
No input files -> nothing to check (CI).
"""
from pathlib import Path
import re, sys, yaml

root = Path(__file__).resolve().parents[1]
cand = root / 'input/candidates.txt'
if not cand.exists() or len(sys.argv) < 2:
    print('coverage check skipped (no input/candidates.txt or no meeting given)'); sys.exit(0)

def stem(w):
    for suf in ('ing', 'ed', 'es', 's'):
        if w.endswith(suf) and len(w) - len(suf) >= 3:
            return w[:-len(suf)]
    return w
# ignore punctuation and simple inflection (steps/stepped/stepping -> step)
norm = lambda s: ' '.join(stem(w) for w in re.sub(r'[^a-z0-9 ]', ' ', s.lower().replace('’', "'")).split())
text = (Path(sys.argv[1]) / 'index.md').read_text()
fm = yaml.safe_load(re.match(r'---\n(.*?)\n---', text, re.S).group(1))
have = [norm(e['phrase']) for e in fm.get('expressions', [])]
skipped = set()
sk = root / 'input/skipped.txt'
if sk.exists():
    for l in sk.read_text().splitlines():
        if '|' in l and not l.startswith('#'):
            skipped.add(norm(l.split('|')[0]))
missing = []
for line in cand.read_text().splitlines():
    c = norm(line)
    if not c or line.startswith('#'):
        continue
    if any(c in h or h in c for h in have) or c in skipped:
        continue
    missing.append(line.strip())
print(f'{len(have)} expressions, {len(skipped)} skipped with a reason')
if missing:
    print('MISSING from the expression bank (add them, or list them in input/skipped.txt with a reason):')
    print('\n'.join('  - ' + m for m in missing)); sys.exit(1)
print('coverage ok')
