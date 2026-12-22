# Renders <folder>/youtube/capa.html (1280x720, built on templates/youtube-cover.css) to capa.jpg for YouTube.
# Usage: python3 cover.py <folder> [capa-A.html]   -> <folder>/youtube/capa.jpg (under 2 MB)
# Make two options (capa-A.html, capa-B.html), render both, let the creator pick, then render the pick.
import os, subprocess, sys
from PIL import Image
d = os.path.abspath(sys.argv[1]); src = os.path.join(d, 'youtube', sys.argv[2] if len(sys.argv) > 2 else 'capa.html')
png = os.path.splitext(src)[0] + '.png'
chrome = os.environ.get('CHROME', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
subprocess.run([chrome, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files',
                '--virtual-time-budget=5000', '--window-size=1280,720', f'--screenshot={png}', f'file://{src}'], capture_output=True, check=True)
jpg = os.path.join(d, 'youtube', 'capa.jpg' if len(sys.argv) <= 2 else os.path.splitext(os.path.basename(src))[0] + '.jpg')
Image.open(png).convert('RGB').resize((1280, 720)).save(jpg, quality=90)
kb = os.path.getsize(jpg) // 1024
print(jpg, kb, 'KB', '(OVER 2 MB!)' if kb > 2048 else '')
