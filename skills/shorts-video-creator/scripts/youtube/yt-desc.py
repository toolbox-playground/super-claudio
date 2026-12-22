# Writes youtube/meta.json (long) or youtube/short.json (short) from a small spec, in the channel's
# description pattern: training platform first, then hook, sections, CTA, footer, sources, credits,
# hashtags (max 15) and tags trimmed to fit YouTube's 500 characters.
# Usage: python3 yt-desc.py <folder> [short]
#   reads <folder>/youtube/spec.json (or spec-short.json) and the series brand.json ("youtube" block).
# spec (long):  {"title", "hook", "items": [...], "demo", "chapters": ["0:00 ...", ...], "question",
#                "sources": [...], "credits", "hashtags": [...], "tags": [...]}
# spec (short): {"title", "text", "hashtags": [...], "tags": [...]}
import json, os, sys
d = sys.argv[1]; short = len(sys.argv) > 2 and sys.argv[2] == 'short'
root = os.path.dirname(os.path.abspath(d))
b = {}
for p in (os.path.join(d, 'brand.json'), os.path.join(root, 'brand.json')):
    if os.path.exists(p): b = json.load(open(p)).get('youtube', {}); break
top, footer, short_footer, tagline = b.get('top', ''), b.get('footer', ''), b.get('short_footer', ''), b.get('tagline', '')
spec = json.load(open(os.path.join(d, 'youtube', 'spec-short.json' if short else 'spec.json')))
tags = list(b.get('tags_first', [])) + [t for t in spec['tags'] if t not in b.get('tags_first', [])]
tl = lambda t: sum(len(x) + (2 if ' ' in x else 0) for x in t) + len(t) - 1
while tl(tags) > 495: tags.pop()
if len(spec['hashtags']) > 15: sys.exit('more than 15 hashtags: YouTube ignores all of them')
if short:
    s = top + spec['text'] + '\n\n' + short_footer + ' '.join(spec['hashtags'])
else:
    s = top + spec['hook'] + '\n\n☁️ NESTE VÍDEO\n' + '\n'.join('• ' + i for i in spec['items'])
    if spec.get('demo'): s += '\n\n💻 DEMONSTRAÇÃO PRÁTICA\n' + spec['demo']
    s += '\n\n⏱️ CAPÍTULOS\n' + '\n'.join(spec['chapters'])
    s += '\n\n💬 ' + spec['question'] + '\n\n' + footer
    s += '\n📚 FONTES\n' + '\n'.join('• ' + f for f in spec['sources'])
    if spec.get('credits'): s += '\n\n🖼️ CRÉDITOS DAS IMAGENS\n' + spec['credits']
    s += ('\n\n' + tagline if tagline else '') + '\n\n' + ' '.join(spec['hashtags'])
if len(s.encode()) > 5000: sys.exit(f'description has {len(s.encode())} bytes (limit 5000)')
out = os.path.join(d, 'youtube', 'short.json' if short else 'meta.json')
json.dump({'title': spec['title'], 'description': s, 'tags': tags}, open(out, 'w'), ensure_ascii=False, indent=1)
print(out, f'| {len(s.encode())} bytes | {len(spec["hashtags"])} hashtags | tags {tl(tags)}/500')
