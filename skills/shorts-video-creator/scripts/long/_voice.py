# Shared helper: the word timings of a folder (voice.<name>.json written by scripts/voice.py).
import glob, json, re, sys, unicodedata

norm = lambda x: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', x.lower()).encode('ascii', 'ignore').decode())

def words(d):
    files = sorted(glob.glob(f'{d}/voice.*.json'))
    if not files: sys.exit(f'{d}: no voice.<name>.json (run scripts/voice.py first)')
    return json.load(open(files[0]))['captions']['aula']
