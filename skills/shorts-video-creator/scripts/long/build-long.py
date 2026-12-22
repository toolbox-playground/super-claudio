# Assembles the long video's scenes: the short's scenes (re-timed by remap.py) plus new ones, in a given order.
# Usage: python3 build-long.py <long-folder> id1,id2,...
# Reads <long>/cenas-short.js and <long>/novas.js, writes <long>/cenas.js. A block starts at a
# "// ------" or "// @@" comment and is named by the id in its S.push({id: '...'}).
import re, sys
d, order = sys.argv[1], sys.argv[2].split(',')
def blocks(src):
    parts = re.split(r'\n(?=// (?:-{6,}|@@))', '\n' + src)
    head, out = parts[0], {}
    for p in parts[1:]:
        m = re.search(r"S\.push\(\{id: '([^']+)'", p)
        if m: out[m.group(1)] = re.sub(r'^// @@\S*\n?', '', p)
        else: head += '\n' + p
    return head, out
hs, bs = blocks(open(f'{d}/cenas-short.js').read())
hn, bn = blocks(open(f'{d}/novas.js').read())
allb = {**bs, **bn}
miss = [i for i in order if i not in allb]
if miss: sys.exit(f'missing: {miss}; available: {list(allb)}')
open(f'{d}/cenas.js', 'w').write(hs.strip() + '\n' + hn.strip() + '\n\n' + '\n'.join(allb[i].rstrip() + '\n' for i in order))
print('ok', len(order), 'scenes')
