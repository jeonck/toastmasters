"""Sweep a pasted meeting script for expression CANDIDATES (a safety net, not the final pick).

Usage:  python3 tools/sweep.py input/script.txt > input/sweep.txt
The script may interleave English and Korean lines; only lines without Hangul are scanned.
It lists, with line numbers, every line that holds a likely idiom / phrasal verb / collocation /
rare word, so that NOTHING is judged only from memory. Then triage each hit:
put the ones to include into input/candidates.txt (one phrase per line) and the ones you drop
into input/skipped.txt as `phrase | reason`, and run tests/check_coverage.py.
"""
import re, sys
from pathlib import Path

PARTICLES = 'up|off|out|over|on|in|down|away|back|through|along|into|around|across|apart|aside|by'
PATTERNS = {
    'phrasal verb': rf"\b(?:get|got|step|steps|stepped|kick|kicking|kicked|pull|pulled|turn|turned|split|take|took|come|came|go|going|went|put|set|pick|picked|break|bring|brought|look|looked|work|worked|make|made|move|moving|moved|wrap|wrapping|call|called|call on|check|checking|sign|show|give|gave|let|keep|kept|run|running|cut|fall|fell|end|ended|carry|hold|held|fill|filling|filled|figure|point|pointed|run|reach|catch|drop|pass|stand|stay|try|use)\s+(?:\w+\s+)?(?:{PARTICLES})\b",
    'be + adj + prep': r"\b(?:is|are|am|was|were|be|been)\s+(?:very\s+|really\s+|so\s+|well[- ])?\w+(?:ed|ive|ous|ful|able|ant|ent)?\s+(?:in|at|of|with|about|to|for|on)\b",
    'idiom frame': r"\b(?:in retrospect|that said|all is said|off and on|on board|in plenty of|in the (?:near|long) \w+|a (?:bit|lot|couple|few) of|kind of|sort of|a little (?:late|bit)|my jam|the lore|time is \w+|take it away|over to you|back to you|hell of|a brave soul|time honou?red|break the tie|cast (?:a|my) vote|call(?:ing)? (?:this )?meeting to order|filler words?|presiding officer)\b",
    'quantity/colloc': r"\b(?:make|made|take|took|give|gave|do|did|keep|kept|have|had)\s+(?:a|an|the|my|our|your)?\s*\w+\b",
    'contraction/spoken': r"\b(?:gonna|wanna|gotta|kinda|y'all|you guys|you know|I mean|stuff like|and etc)\b",
}
RARE = re.compile(r"\b[a-z]{8,}\b")
COMMON = set('''because everyone something somebody different important together tonight evening
 yourself himself herself ourselves everybody actually definitely absolutely obviously certainly
 especially completely immediately information experience communication understand understanding
 presentation recording question questions suggestion description remember thinking thought
 speaking speaker speakers meeting meetings toastmasters toastmaster table topics evaluation
 evaluator grammarian communicator communicating starting beginning wonderful interesting
 favorite probably possible between another through without already against anything everything
 whatever sometimes sometime someone anyone anybody holiday holidays christmas family friend
 children children's husband really maybe perhaps whether however therefore sentence'''.split())

def main(path):
    lines = Path(path).read_text(errors='ignore').splitlines()
    n = 0
    for i, line in enumerate(lines, 1):
        if not line.strip() or re.search(r'[가-힣]', line):
            continue
        hits = []
        for name, rx in PATTERNS.items():
            for m in re.finditer(rx, line, re.I):
                hits.append(f'{name}: "{m.group(0)}"')
        rare = sorted({w for w in RARE.findall(line.lower()) if w not in COMMON})
        if rare:
            hits.append('long/rare word: ' + ', '.join(rare))
        if hits:
            n += 1
            print(f'L{i}: {line.strip()}')
            for h in hits:
                print(f'      - {h}')
    print(f'\n# {n} lines flagged. Triage EVERY one: include (candidates.txt) or skip with a reason (skipped.txt).', file=sys.stderr)

if __name__ == '__main__':
    main(sys.argv[1])
