# Publishing on YouTube: upload, metadata, cover, scheduling

Everything here goes through the **official YouTube Data API v3** with
`scripts/youtube/yt-upload.py`. Do not use unofficial APIs or browser automation to
upload: they put the channel at risk. **Every video goes up private. A publish date is
set only with the creator's explicit OK**, and never publish (make public) on your own.

## One-time setup (per machine and channel)

1. In Google Cloud (any project of the creator's company account): enable *YouTube Data
   API v3*; OAuth consent screen **Internal** when the channel belongs to a Workspace
   domain (then the token does not expire after 7 days); create an OAuth client of type
   **Desktop app**. It is free and needs no card. The creator does these clicks; you
   guide.
2. Put the client JSON in the OS keychain, never in a file of the repo or the chat. The
   creator runs:
   ```bash
   security add-generic-password -a "$USER" -s youtube-oauth-client -w "$(cat ~/Downloads/client_secret_*.json)"
   ```
   then deletes the downloaded file.
3. Python env, in the series folder:
   ```bash
   python3 -m venv .venv-yt && .venv-yt/bin/pip install google-api-python-client google-auth-oauthlib
   ```
4. `.venv-yt/bin/python $SK/scripts/youtube/yt-upload.py auth` prints a link. It must be
   opened **signed in as the channel owner** (or the brand account's manager). Being an
   admin of the channel in Studio is **not** enough for the API: the first try on the
   reference channel landed on an empty personal channel. `canal` confirms which channel
   the token reaches. The token goes to the keychain (`youtube-oauth-token`).

## Metadata (`youtube/meta.json` for a long, `youtube/short.json` for a short)

Write `youtube/spec.json` (or `spec-short.json`) and let `scripts/youtube/yt-desc.py`
build the final JSON from it plus the `youtube` block of the series `brand.json`
(`templates/brand.example.json`). The pattern the reference channel approved:

- **Title**: up to 100 characters, says the subject and the analogy in full words
  ("Docker explicado como um navio cargueiro"). Shorts: same idea with an emoji.
- **Description opens with the training platform** (the reason every video exists is to
  bring students to it): `🎓 APRENDA …` + catalog link on the first lines. `yt-upload.py`
  refuses a description that does not start with `youtube.description_starts_with`.
- Long video, in order: hook (2 lines) → ☁️ NESTE VÍDEO (bullets) → 💻 DEMONSTRAÇÃO
  PRÁTICA → ⏱️ CAPÍTULOS → 💬 a question for the comments → 👍 like/subscribe → free
  classes, GitHub labs, social links → 📚 FONTES (every link opened and returning 200) →
  🖼️ CRÉDITOS DAS IMAGENS → tagline → hashtags.
- **Chapters**: first at `0:00`, at least 3, at least 10 s apart; take the times from the
  word timings of the narration (`voice.<name>.json`) at the first word of each block;
  merge blocks that end up closer than 10 s.
- **Hashtags: at most 15** (above 15 YouTube ignores all of them); the first 3 show above
  the title. Use all 15.
- **Tags**: fill ~480 of the 500 characters, brand tags first (they are cut last), then
  the theme in Portuguese and beginner phrasings. YouTube counts the quotes around a tag
  with spaces and the commas; `yt-desc.py` and `yt-upload.py` both do that math.
- Short description: platform line, 2–3 lines on the theme, community link, hashtags
  `#Shorts` + 5 of the theme + the brand ones. **No link to the long version** — a link to
  a long that is still private opens a private video. The creator links them in Studio
  ("related video") once the long is out; the API cannot set that.
- Status set by the script: private, category **28 (Science & Technology)** unless the
  brand says otherwise, not made for kids, standard license, embeddable, pt-BR.

## Cover (long videos only; YouTube ignores covers on Shorts)

1280×720 JPG under 2 MB, built in HTML on `templates/youtube-cover.css` and rendered with
`scripts/youtube/cover.py` (headless Chrome). What the reference channel approved after
rejecting cartoon covers:

- **Realistic, not a cartoon**: a dark real photo of the analogy's world + the real
  technical element (logo, terminal card with real output) + a small meme/emoji badge.
- Anton in caps, the keyword in yellow `#FFD60A`, a cyan neon badge, the brand corner.
- The title spelled out ("Computação em nuvem explicada com churrasco"), never a loose
  label ("Nuvem no churrasco").
- A recurring character uses its **official art**.
- Only free-licence images: Pexels or Wikimedia Commons (check with `file` that the
  download is really a JPEG). Never Freepik Premium, never a real person's photo (hands
  are fine).
- Make two options (capa-A/capa-B) and show the creator a contact sheet of the batch's
  covers before uploading.

## Upload

```bash
Y=".venv-yt/bin/python $SK/scripts/youtube/yt-upload.py"
$Y up L07-dns-agenda --dry-run                                  # shows the exact body; nothing sent
$Y up L07-dns-agenda --publish-at 2027-01-19T10:00:00-03:00     # long: video + cover, private + scheduled
$Y up 07-dns --short "<final folder>/short-07-dns.mp4" --publish-at 2027-01-20T12:00:00-03:00
$Y agenda <videoId> <ISO>        # move the date of an uploaded video
$Y atualiza <folder> <videoId>   # re-apply title/description/tags/cover
$Y playlists                     # find the playlist id; put it in brand.json youtube.playlist
```

- A vertical video up to 3 minutes becomes a Short automatically.
- **Every upload goes into the series playlist** (`youtube.playlist` in `brand.json`, or
  `--playlist`). Forgetting it was a mistake the creator had to point out.
- Every upload is logged in `youtube-uploads.json` in the series folder (folder, type, id,
  title, publishAt). **Read it before picking dates**, and check what is already public on
  the channel: a video uploaded earlier by hand may already cover a slot.
- Upload only files from the creator's approved final folder.

## The scheduling trick: a whole month in one run

YouTube publishes a private video by itself at its `publishAt`. So you do not post every
day: **upload everything private with future `publishAt` dates in one background run**,
and the channel fills itself for weeks. On the reference channel, 31 uploads and 27
re-schedules fit in one day's quota.

- The default quota is 10,000 units a day per Google Cloud project; `playlistItems.insert`
  costs 50. If the quota runs out the call fails, nothing is charged, and the rest goes up
  the next day (quota resets at midnight Pacific time).
- Agree the calendar with the creator first and write it down. The reference channel:
  - long videos **Tue, Thu, Fri, Sat at 10:00 (America/Sao_Paulo)**; Mon and Wed were
    kept for videos the creator records on camera;
  - Shorts **one a day, every day, at 12:00**, independent of the long ones, rotating
    themes (security, AI, basics) so no theme repeats on consecutive days, dated themes
    on their day (Black Friday short on Black Friday);
  - no long videos on 31/12, 01/01 and 02/01 ("nobody watches"); Shorts kept going.
- Write dates with the offset (`-03:00`). Before the run, print the full calendar (date →
  file → title) for the creator's OK. That OK is what authorises the `publishAt`.
- Run uploads in the background, one at a time, and report the list of ids and dates.

## Instagram

There is no scheduling in the Instagram Graph API; posting by script needs a Professional
account and a Meta developer app with `instagram_business_content_publish`, plus a machine
that is on at posting time. The official no-code route is Meta Business Suite (manual,
with its own scheduler). Not implemented here: offer it, do not build it unasked.
