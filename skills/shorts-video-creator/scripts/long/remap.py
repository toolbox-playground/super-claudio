# Re-times the scenes of a short for the audio of its long version.
# Usage: python3 remap.py <short-folder> <long-folder> > <long-folder>/cenas-short.js
# Aligns the short's spoken words with the long's (difflib, runs of 3+ words) and moves every
# time in A('word', t) / N('word', t) and in maps {word: t}[ to the matching second of the long,
# interpolating between matched words. Arrays with fixed times and absolute-time helpers are NOT
# touched: fix those by hand, then run check-anchors.py.
import re, sys, os, difflib, bisect
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _voice import norm, words
s, l = words(sys.argv[1]), words(sys.argv[2])
sw, lw = [norm(w['word']) for w in s], [norm(w['word']) for w in l]
pairs = []
for a, b, n in difflib.SequenceMatcher(None, sw, lw, autojunk=False).get_matching_blocks():
    if n >= 3:
        pairs += [(s[a + k]['startMs'] / 1000, l[b + k]['startMs'] / 1000) for k in range(n)]
if not pairs: sys.exit('no common passage between the two narrations')
xs = [p[0] for p in pairs]
def mp(t):
    t = float(t); i = bisect.bisect_left(xs, t)
    if i <= 0: return pairs[0][1] - (pairs[0][0] - t)
    if i >= len(xs): return pairs[-1][1] + (t - pairs[-1][0])
    (x0, y0), (x1, y1) = pairs[i - 1], pairs[i]
    if (y1 - y0) - (x1 - x0) > 1.5:  # a gap the long filled with new text: snap to the nearer side
        return y0 + (t - x0) if t - x0 < x1 - t else y1 - (x1 - t)
    return y0 + (t - x0) * (y1 - y0) / max(x1 - x0, 1e-6)
src = os.path.join(sys.argv[1], 'cenas.js' if os.path.exists(os.path.join(sys.argv[1], 'cenas.js')) else 'scenes-body.js')
js = open(src).read()
js = re.sub(r"\b(A|N)\('([^']*)', ([\d.]+)\)", lambda m: f"{m.group(1)}('{m.group(2)}', {round(mp(m.group(3)), 2)})", js)
js = re.sub(r"\{([^{}]*)\}\[", lambda m: '{' + re.sub(r"(:\s*)([\d.]+)", lambda k: k.group(1) + str(round(mp(k.group(2)), 2)), m.group(1)) + '}[', js)
print(js)
print(f'// remap: {len(pairs)} words matched', file=sys.stderr)
