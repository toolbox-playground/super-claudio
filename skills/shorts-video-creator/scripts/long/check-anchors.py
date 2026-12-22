# Before rendering: does every anchor A('word', t) / N('word', t) / {word: t}[ in cenas.js exist in the audio?
# The render fails with "palavra não encontrada" when the word is not said after t - 3 s.
# Usage: python3 check-anchors.py <folder>
# It does NOT catch a common word ("Sem", "Mas", "Quem") that matches an earlier occurrence:
# give nth even to words that look unique, and look at the contact sheet.
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _voice import norm, words
d = sys.argv[1]
occ = {}
for w in words(d): occ.setdefault(norm(w['word']), []).append(w['startMs'] / 1000)
js = open(f'{d}/cenas.js').read()
pairs = [(m.group(2), float(m.group(3)), m.group(1)) for m in re.finditer(r"\b(A|N)\('([^']*)', ([\d.]+)\)", js)]
for m in re.finditer(r"\{([^{}]*)\}\[", js):
    for k in re.finditer(r"'?([^',{}:]+?)'?\s*:\s*([\d.]+)", m.group(1)): pairs.append((k.group(1).strip(), float(k.group(2)), 'map'))
bad = 0
for w, t, kind in pairs:
    ts = occ.get(norm(w), [])
    if not [x for x in ts if x >= (t - .05 if kind == 'N' else t - 3)]:
        bad += 1; print(f'MISSING {kind} {w!r} near {t}s (said at: {[round(x, 1) for x in ts]})')
print('ok' if not bad else f'{bad} anchor(s) to fix')
