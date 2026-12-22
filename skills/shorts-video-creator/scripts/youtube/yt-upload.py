# Upload and schedule videos on YouTube with the official YouTube Data API v3.
# Read references/youtube-publishing.md first. Run from the series folder (the parent of the
# video folders), with the venv that has the Google client libraries:
#
#   python3 -m venv .venv-yt && .venv-yt/bin/pip install google-api-python-client google-auth-oauthlib
#   .venv-yt/bin/python $SK/scripts/youtube/yt-upload.py auth                 # once: authorize the channel
#   .venv-yt/bin/python $SK/scripts/youtube/yt-upload.py canal                # which channel is authorized
#   .venv-yt/bin/python $SK/scripts/youtube/yt-upload.py up <folder> [--video f.mp4] [--publish-at ISO] [--playlist ID] [--dry-run]
#   .venv-yt/bin/python $SK/scripts/youtube/yt-upload.py up <folder> --short vertical.mp4 [--publish-at ISO] [--playlist ID]
#   .venv-yt/bin/python $SK/scripts/youtube/yt-upload.py atualiza <folder> <videoId>     # re-apply meta.json + cover
#   .venv-yt/bin/python $SK/scripts/youtube/yt-upload.py agenda <videoId> <ISO>          # (re)schedule an uploaded video
#   .venv-yt/bin/python $SK/scripts/youtube/yt-upload.py playlists                    # list the channel's playlists and ids
#   .venv-yt/bin/python $SK/scripts/youtube/yt-upload.py playlist <videoId> <playlistId>
#   .venv-yt/bin/python $SK/scripts/youtube/yt-upload.py categoria <videoId> 28
#
# Long video: <folder>/youtube/meta.json ({title, description, tags}) + <folder>/youtube/capa.jpg.
# Short: <folder>/youtube/short.json (same keys); no cover (YouTube ignores it on Shorts).
# Every video goes up PRIVATE. With --publish-at it stays private and YouTube publishes it at that
# time (ISO with offset, e.g. 2027-01-19T10:00:00-03:00). Schedule only with the creator's OK.
# Credentials live only in the OS keychain (services below); nothing secret is printed or written.
# brand.json "youtube.playlist" (id from `playlists`) adds every upload to that playlist without --playlist.
# Every upload is appended to youtube-uploads.json in the series folder: read it before picking dates.
import datetime, json, os, subprocess, sys
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

SCOPES = ['https://www.googleapis.com/auth/youtube.upload', 'https://www.googleapis.com/auth/youtube']
USER = os.environ['USER']
CLIENT_SVC = os.environ.get('YT_CLIENT_SVC', 'youtube-oauth-client')  # OAuth client JSON (Desktop app)
TOKEN_SVC = os.environ.get('YT_TOKEN_SVC', 'youtube-oauth-token')     # channel token, written by `auth`
ROOT = os.getcwd()
LOG = os.path.join(ROOT, 'youtube-uploads.json')


def brand():  # brand.json of the series: {"youtube": {"description_starts_with": "🎓", "category": "28", "language": "pt-BR"}}
    p = os.path.join(ROOT, 'brand.json')
    return (json.load(open(p)).get('youtube') or {}) if os.path.exists(p) else {}


def kc_get(svc):
    r = subprocess.run(['security', 'find-generic-password', '-a', USER, '-s', svc, '-w'], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else None


def kc_set(svc, val):
    subprocess.run(['security', 'add-generic-password', '-a', USER, '-s', svc, '-U', '-w', val], check=True, capture_output=True)


def creds(interactive=False):
    tok = kc_get(TOKEN_SVC)
    c = Credentials.from_authorized_user_info(json.loads(tok), SCOPES) if tok else None
    if c and c.valid:
        return c
    if c and c.expired and c.refresh_token:
        c.refresh(Request()); kc_set(TOKEN_SVC, c.to_json()); return c
    if not interactive:
        sys.exit('Channel not authorized. Run: yt-upload.py auth')
    client = kc_get(CLIENT_SVC) or sys.exit(f'Missing the OAuth client JSON in the keychain service {CLIENT_SVC}')
    flow = InstalledAppFlow.from_client_config(json.loads(client), SCOPES)
    c = flow.run_local_server(port=0, open_browser=False, prompt='select_account consent',
                              authorization_prompt_message='Open this link in the browser signed in as the CHANNEL OWNER:\n{url}',
                              success_message='Channel authorized. You can close this tab.')
    kc_set(TOKEN_SVC, c.to_json())
    return c


def yt(interactive=False):
    return build('youtube', 'v3', credentials=creds(interactive), cache_discovery=False)


def canal(y):
    r = y.channels().list(part='snippet,status', mine=True).execute()
    for ch in r.get('items', []):
        print(f"channel: {ch['snippet']['title']} | id {ch['id']} | longUploads: {ch['status'].get('longUploadsStatus')}")
    if not r.get('items'):
        print('no channel in this authorization (wrong Google account?)')


def tlen(tags):  # YouTube counts quotes around a tag with spaces and the comma between tags
    return sum(len(t) + (2 if ' ' in t else 0) for t in tags) + len(tags) - 1


def load_meta(d, name):
    p = os.path.join(d, 'youtube', name)
    if not os.path.exists(p): sys.exit(f'missing {p} (write youtube/spec.json and run yt-desc.py)')
    return check_meta(json.load(open(p)))


def check_meta(meta):
    pre = brand().get('description_starts_with')
    if pre and not meta['description'].startswith(pre): sys.exit(f'the description must open with {pre!r} (the training platform)')
    if len(meta['title']) > 100: sys.exit('title over 100 characters')
    if len(meta['description'].encode()) > 5000: sys.exit('description over 5000 bytes')
    if tlen(meta['tags']) > 495: sys.exit(f"tags over 500 characters ({tlen(meta['tags'])})")
    if sum(1 for w in meta['description'].split() if w.startswith('#')) > 15: sys.exit('more than 15 hashtags: YouTube ignores all of them')
    return meta


def find_video(d):
    name = os.path.basename(os.path.normpath(d))
    for f in (f'{name}.mp4', f'longo-{name}.mp4', f'short-{name}.mp4'):
        if os.path.exists(os.path.join(d, f)): return os.path.join(d, f)
    sys.exit(f'no video found in {d}; pass --video')


def add_to_playlist(y, vid, pl):
    y.playlistItems().insert(part='snippet', body={'snippet': {'playlistId': pl, 'resourceId': {'kind': 'youtube#video', 'videoId': vid}}}).execute()
    print('added to playlist', pl)


def up(y, d, publish_at=None, dry=False, short=None, video=None, playlist=None):
    b = brand()
    if short:
        video, meta, capa = short, load_meta(d, 'short.json'), None
    else:
        video, meta = video or find_video(d), load_meta(d, 'meta.json')
        capa = os.path.join(d, 'youtube', 'capa.jpg')
        if not os.path.exists(capa): sys.exit(f'missing {capa}')
        if os.path.getsize(capa) > 2 * 1024 * 1024: sys.exit('cover over 2 MB')
    if not os.path.exists(video): sys.exit(f'missing {video}')
    status = {'privacyStatus': 'private', 'selfDeclaredMadeForKids': False, 'embeddable': True, 'license': 'youtube', 'publicStatsViewable': True}
    if publish_at: status['publishAt'] = publish_at
    lang = b.get('language', 'pt-BR')
    body = {'snippet': {'title': meta['title'], 'description': meta['description'], 'tags': meta['tags'],
                        'categoryId': b.get('category', '28'), 'defaultLanguage': lang, 'defaultAudioLanguage': lang},
            'status': status}
    print(json.dumps({'video': video, 'capa': capa, **body}, ensure_ascii=False, indent=1))
    if dry:
        print('dry-run: nothing sent'); return
    req = y.videos().insert(part='snippet,status', body=body,
                            media_body=MediaFileUpload(video, chunksize=8 * 1024 * 1024, resumable=True, mimetype='video/mp4'))
    resp = None
    while resp is None:
        st, resp = req.next_chunk()
        if st: print(f'  sent {int(st.progress() * 100)}%', flush=True)
    vid = resp['id']
    print('uploaded:', vid)
    if capa:
        try:
            y.thumbnails().set(videoId=vid, media_body=MediaFileUpload(capa, mimetype='image/jpeg')).execute(); print('cover applied')
        except Exception as e:
            print('cover NOT applied (the channel may need phone verification):', str(e)[:300])
    if playlist:
        add_to_playlist(y, vid, playlist)
    log = json.load(open(LOG)) if os.path.exists(LOG) else []
    log.append({'pasta': os.path.basename(os.path.normpath(d)), 'tipo': 'short' if short else 'longo', 'id': vid, 'url': f'https://youtu.be/{vid}',
                'title': meta['title'], 'publishAt': publish_at, 'privacy': 'private', 'enviado_em': datetime.datetime.now().isoformat(timespec='seconds')})
    json.dump(log, open(LOG, 'w'), ensure_ascii=False, indent=1)
    print(f'https://studio.youtube.com/video/{vid}/edit')


def atualiza(y, d, vid):
    meta = load_meta(d, 'meta.json')
    cur = y.videos().list(part='snippet', id=vid).execute()['items'][0]['snippet']
    cur.update({'title': meta['title'], 'description': meta['description'], 'tags': meta['tags']})
    y.videos().update(part='snippet', body={'id': vid, 'snippet': cur}).execute()
    capa = os.path.join(d, 'youtube', 'capa.jpg')
    if os.path.exists(capa):
        y.thumbnails().set(videoId=vid, media_body=MediaFileUpload(capa, mimetype='image/jpeg')).execute()
    print('updated:', f'https://studio.youtube.com/video/{vid}/edit')


def opt(a, name):
    return a[a.index(name) + 1] if name in a else None


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: sys.exit(open(__file__).read().split('import ')[0])
    cmd = a[0]
    if cmd == 'auth':
        canal(yt(interactive=True))
    elif cmd == 'canal':
        canal(yt())
    elif cmd == 'up':
        d = a[1] if os.path.isabs(a[1]) else os.path.join(ROOT, a[1])
        dry = '--dry-run' in a
        up(None if dry else yt(), d, opt(a, '--publish-at'), dry, opt(a, '--short'), opt(a, '--video'), opt(a, '--playlist') or brand().get('playlist'))
    elif cmd == 'atualiza':
        atualiza(yt(), os.path.join(ROOT, a[1]), a[2])
    elif cmd == 'agenda':
        y = yt(); st = y.videos().list(part='status', id=a[1]).execute()['items'][0]['status']
        st.update({'privacyStatus': 'private', 'publishAt': a[2], 'license': 'youtube'})
        y.videos().update(part='status', body={'id': a[1], 'status': st}).execute(); print('scheduled', a[1], a[2])
    elif cmd == 'playlists':
        y = yt(); r = y.playlists().list(part='snippet,contentDetails', mine=True, maxResults=50).execute()
        for p in r.get('items', []): print(p['id'], '|', p['snippet']['title'], '|', p['contentDetails']['itemCount'], 'videos')
    elif cmd == 'playlist':
        add_to_playlist(yt(), a[1], a[2])
    elif cmd == 'categoria':
        y = yt(); sn = y.videos().list(part='snippet', id=a[1]).execute()['items'][0]['snippet']
        sn['categoryId'] = a[2]; y.videos().update(part='snippet', body={'id': a[1], 'snippet': sn}).execute(); print('category', a[2])
    else:
        sys.exit(f'unknown command {cmd}')
