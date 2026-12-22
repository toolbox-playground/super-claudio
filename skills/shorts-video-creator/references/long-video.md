# The long version: a 4–5 min horizontal YouTube video of a short

Every long video is **the short's own long version**: same theme, same analogy, same hook
and same signature image, with more "how it works", more of the source and a demo. Someone
who saw the short must recognise the long in the first seconds. It is still a cartoon
explainer — never the sober lesson of `course-and-video-creator`.

Made for 60 shorts → their long pairs on the creator's channel (Nov 2026): three pilots
approved, then produced in batches of three.

## Before writing

1. Open the short's `narration/aula.txt`, `script.md` and its contact sheet. Write down
   **the opening sentence and the signature image** (the creator's own illustration, the
   meme, the recurring character). Both go into the first seconds of the long.
2. Check the short's voice in `audio/registro.json` and use the same voice for the long.
3. A short with a weak analogy may get a better one in the long; say so before writing.

## Script (`narration/aula.txt`, ~4,000–4,300 characters ≈ 4–4.5 min)

The short's script grown about **2.2×**, in this order:

1. **The short's signature** (first ~5 s): the short's own opening sentence over its
   signature image. In a long that is already recorded, cut that sentence out of the
   short's audio (same voice, zero credits) at a silence and splice it in front.
2. **The punch** (~10 s): "Se você quer entender [broad theme] e [what it has to do with
   your work], esse vídeo foi feito pra você." On screen, a fast montage of the **real
   technical images** that will appear in the video, with text chips. Retention on the
   channel is 30–60 s on average: this first minute decides the video.
3. **The factual hook** of the short, with its source.
4. **The trailer:** "Neste vídeo, você vai ver…" with 4–6 concrete items that name the
   technical terms (GPU, FinOps, cache hit…), ending on "o mais importante pra quem trabalha
   com tecnologia" and on the real test. On screen: the current item's image big, plus a
   row of numbered thumbnails lighting up one by one.
5. **"Imagina o seguinte cenário"** — the whole analogy, the turn ("No desenvolvimento de
   software é igual") with its visual punch, and the de-para, exactly as in the short.
6. **How it works**, in steps, with the full name of every term.
7. **More of the source**: what happened, who said it, the date with the year.
8. **Demo**: real commands, real output (the short's demo, extended).
9. **Cuidados**: what goes wrong and how teams avoid it.
10. **"Resumindo"** in 3–4 lines, then the same CTA as the short and the platform.

**Images of the punch and the trailer are always of the technical subject, never of the
analogy.** In the first 15 s the viewer has not heard the analogy yet: a chef on screen
while the voice says "cache and CDN" makes no sense (rejected on L49). The analogy appears
from "Imagina o seguinte cenário" on — the one exception is the short's signature image in
the opening seconds, and the trailer item that names the analogy.

Every other script rule of the short applies (`script-rules.md`): full names, no number
without a source, dates with the year, tools introduced from the problem, the agent runs
the commands, a healthy joke.

## Visual

- **1920×1080, horizontal**: the stage (960×900) on the **right** carries the same scenes as
  the short; the title and the captions go on the **left**. Build with
  `HORIZONTAL=1 python3 $SK/scripts/build.py …` (injects `templates/horizontal.css`).
- **Reuse the short's scenes** and add new ones for the new blocks:
  ```bash
  python3 $SK/scripts/long/remap.py <short> <long> > <long>/cenas-short.js   # re-time the short's scenes
  # write <long>/novas.js: punch, trailer, how it works, source, demo, cuidados, resumo
  python3 $SK/scripts/long/build-long.py <long> sig,punch,trailer,imagina,…   # order of the blocks
  python3 $SK/scripts/long/check-anchors.py <long>                             # before EVERY render
  ```
  `remap.py` moves `A('word', t)`, `N('word', t)` and `{word: t}[` maps; arrays with fixed
  times and absolute-time helpers (`mvk`, `kb`) must be fixed by hand. A short without
  scene files (older ones) gets all its scenes written new in `novas.js`, in the same style.
- **The 15-second rule holds**: a remapped scene that now lasts more than ~15 s gets real
  images inside it, not a split. Real photos: Wikimedia Commons API (1280 px thumbnails) or
  DuckDuckGo images; never a photo of a person as the background of a quote or of the
  summary.
- **Anchors:** a common word ("Sem", "Mas", "Quem", "Ferramenta", "Terceiro,") matches its
  first occurrence and the scene covers the whole video. Always give `nth`, even when a word
  looks unique, and look at the contact sheet. `N(w, t)` needs t slightly **before** the
  word (t − 0.12), or it jumps to the next occurrence.
- **Shifting times after splicing audio:** the numbers inside `A()`/`N()` and the
  `'word', t` pairs in arrays are different things; one regex that catches both shifts twice.

## Audio

- Same voice and settings as the short; **no speed-up** (the 2:00 limit is the short's).
  `XI=… VOICE_ID=… [STABILITY=… CLONE_STRENGTH=…] python3 $SK/scripts/tts.py <long>`, then
  `VOICE_NAME=<name> python3 $SK/scripts/voice.py <long>`.
- One long costs ~5,000 characters. **Before a batch, check the account's remaining
  credits**; when a partner's key runs out, stop and ask which voice continues (do not
  switch voices silently in the middle of a series).
- Changing an already-recorded long (adding the punch, the signature): generate **only the
  new sentences**, splice with ffmpeg at a silence (`silencedetect`), merge the timestamps
  and shift the scene times. A punch cost 240 credits instead of ~2,000 for a full re-take.
- Before paying for audio, transcribe a test of tricky acronyms with faster-whisper
  (`course-and-video-creator/scripts/source/read-video.sh` installs it) — e.g. "IA" for a
  voice that reads it as English.

## Batches, render and hand-over

- **Batches of 3, always.** Of 5 worked for shorts; of 10 the quality fell (few frames,
  little movement). Do not grow the batch to go faster.
- Render takes ~40 min per 4-min video: queue them in the background, one at a time
  (`render-tpage.mjs … --size 1920x1080 --workers 4`), mux the audio, and send each video
  as it finishes.
- Phone copy: `-vf scale=1280:-2 -crf 30 -movflags +faststart` (~8–9 MB). crf 24 at 1080p
  passes 40 MB and does not reach the phone.
- Keep a plan of the series (which shorts have a long, voice, batch, status) and update it
  at every batch. Approved longs go to the creator's final folder as
  `longo-L<nn>-<slug>.mp4`.
- Not every short needs a long: about half is the expectation.
