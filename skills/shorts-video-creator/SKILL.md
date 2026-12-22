---
name: super-claudio:shorts-video-creator
description: >
  Animated storytelling videos for social media, end to end, in three modes: (1) SHORT —
  Instagram Reels, TikTok and YouTube Shorts, vertical, 1–2 min, never over 2:00; (2) LONG —
  the 4–5 min horizontal YouTube version of a short (same analogy, hook and cartoon, script
  ~2.2x, punch + numbered trailer in the first seconds); (3) PUBLISH — upload to YouTube by
  the official API, always private, with description, tags, cover and playlist, and
  schedule weeks of Shorts and long videos in one run. Style: an everyday analogy told as an
  SVG cartoon with recurring characters, "X é como se fosse Y", a visual punch at the turn,
  real terminal output, a healthy meme and a share CTA, narrated in the creator's cloned
  ElevenLabs voice with word-synced captions, rendered by the HTML engine. Trigger on: "cria
  um short sobre", "faz um reels explicando", "short com desenho animado", "short com
  analogia", "próximo short da série", "faz os próximos 5 shorts", "planeja mais shorts",
  "versão longa do short", "vídeo de 5 minutos do short", "faz o longo do short",
  "próximo lote de longos", "sobe no YouTube", "agenda os shorts", "programa os vídeos no
  YouTube", "capa do YouTube", "descrição e tags do vídeo", "make a short explaining",
  "long version of the short", "schedule my shorts on YouTube". Do NOT trigger for: course
  lessons or any sober technical video without cartoon/analogy (use
  course-and-video-creator), talking-head videos the creator records (use
  create-script-and-slides-for-videos), or generic media/AI video generation (use
  generic-media-content-creation).
---

# Shorts Video Creator — animated storytelling shorts, their long versions, and YouTube

A short is not a small lesson. It is a **story the viewer recognises from daily life,
mapped piece by piece onto a technical concept**, drawn as a cartoon with movement, then
the real thing on screen, a laugh, and a share. Everything in this skill exists because a
creator rated a version 7 and the fixed version 10. It was built on a series of 60 shorts,
their long versions and a YouTube channel scheduled weeks ahead.

## Three modes — pick one from the request

| Mode | What comes out | Read |
|---|---|---|
| **1. Short** | vertical 1080×1920, 1–2 min (**never over 2:00**), Reels/TikTok/Shorts | the stage references below |
| **2. Long** | horizontal 1920×1080, 4–5 min, the long version **of an existing short** | `references/long-video.md` (+ the stage references) |
| **3. Publish** | uploads to YouTube (private), metadata, cover, playlist, schedule | `references/youtube-publishing.md` |

A long never exists without its short: same theme, same analogy, same hook, same
signature image. A new topic starts as a short.

## This skill vs `course-and-video-creator` — never mix them

| | **shorts-video-creator** (this) | **course-and-video-creator** |
|---|---|---|
| Purpose | reach, share, bring people to the platform | teach a course or a standalone lesson |
| Opening | the whole analogy first ("Imagina o seguinte cenário") | the concept or the command, directly |
| Register | storytelling, a joke, a meme, "até sua avó entende" | sober, serious, technical |
| Visual | SVG cartoon with recurring characters + real images + real terminal | real interfaces, architecture, terminal demos; **no cartoon** |
| Length | short ≤ 2:00; long 4–5 min | whatever the teaching needs, no cap |
| Format | vertical short; horizontal long with the stage on the right | horizontal lesson |
| Ends with | share CTA + the platform | the next lesson |

If the creator asks for a course lesson, do not bring analogies, cartoons or memes into
it; if they ask for a short, do not make it a lecture. Both share only the render engine
(`../course-and-video-creator/scripts/studio/render-tpage.mjs`) and the voice settings.

## Stage references (shorts and longs)

| Stage | Reference |
|---|---|
| Planning a series or the next N shorts | `references/series-planning.md` |
| Writing the script (hook, de-para, wording, sources, length) | `references/script-rules.md` |
| Audio, alignment, build, render, mux, speed-up, reorder | `references/pipeline.md` |
| Drawing the scenes (characters, props, movement, diagrams, punch, meme) | `references/cartoon-and-scenes.md` |
| The long version (script ×2.2, punch, trailer, horizontal, reuse of scenes) | `references/long-video.md` |
| Uploading, metadata, cover, playlist, scheduling | `references/youtube-publishing.md` |
| Before handing anything over | `references/review-checklist.md` |

Series settings (kicker, footer, site, YouTube description blocks, tags, playlist) live in
the series `brand.json`; start from `templates/brand.example.json` and replace the
creator's data. Nothing personal is hard-coded in the scripts.

## The shape of every short

1. **Hook = the whole analogy first.** Story → de-para → the story's ending, in one block.
   Or, when an analogy would be unclear on first hearing, a sourced factual hook followed
   by the analogy. Never split the de-para from the story.
2. **The turn:** "No desenvolvimento de software é igual." / "Na computação em nuvem é
   igual." — with a ~2 s visual punch: the concept name written big + real logos.
3. **De-para, always with a connector:** "X no [mundo] é como se fosse Y no [código]",
   then explain Y right away. Never "X é Y".
4. **How it works**, technical and correct, with the full name of every term.
5. **The tools that solve it**, introduced from the problem ("as ferramentas de segurança que
   resolvem isso são…"), never a loose "Os nomes reais:"; and **real terminal output** you ran.
6. **CTA:** "Compartilha com aquele colega que…" with a healthy joke, then the creator's
   catalog/site.

Length: 1–2 min vertical, **never over 2:00**. The 4–5 min horizontal version is mode 2,
`references/long-video.md`.

## Pipeline per short (details in `references/pipeline.md`)

1. Script: `narration/aula.txt` (spoken words only), `script.md` (scenes + a source per
   claim), `display.json` (spoken → shown substitutions).
2. **Self-review** with `references/review-checklist.md` before showing anyone.
3. Approval gate — skipped only when the creator explicitly asked for an unattended batch.
4. Audio: `scripts/tts.py` (ElevenLabs v4 with-timestamps), then `scripts/voice.py`.
   Over 2:00 → speed up with `atempo` and scale the timestamps; never pay for a re-take.
5. Real demo: run the commands, save outputs in `demo/`, tear down what you started.
6. Scenes: `scenes.js` = `templates/cartoon-header.js` + `templates/cartoon-props.js` +
   `templates/motion-kit.js` + your `scenes-body.js`; `scripts/build.py` writes `index.html`.
7. Stills at every beat → contact sheets → look at them → fix → full render → mux →
   phone copy (crf 24, faststart).

## Batch mode (the creator is away)

When the creator asks for several shorts unattended ("faz os próximos 5, eu reviso
amanhã"): pick them from the approved plan in order, write all scripts first, run the
checklist on each, then produce **one at a time**: audio → check duration → demo → scenes
→ stills reviewed → render. A failed step stops that short, not the batch. Hand over a
summary per short: file, duration, credits, what to look at, any judgement call you made.
Never generate audio for a script that failed the checklist.

**A batch never lowers the visual density.** An overnight batch of ten came back rated 5–6
("parada, tosca, só quadradinhos, parece Remotion") and was redone: every block needs a real
image or a character doing the action, and something moving at every second. Budget the
same scene work per short as for a single one; if time is short, deliver fewer shorts.

## Batch sizes

Shorts in batches of **5**; long videos in batches of **3** (a batch of 10 shorts came back
rated 5–6). Hand over each video as it finishes; copy to the creator's final folder only
after an explicit approval ("ok, continue" is not one).

## Rules that are never negotiable

- Never a number or percentage without a citable primary source; open the page and quote it.
- Never a photo of a real person; cite name + quote as text.
- Never real games, shows or brands drawn as cartoon characters or imitated; for an
  analogy, make an original one (e.g. the game "Cidade Neon"). But when the short is
  **about** a real product in the news (a game launch, an outage, a leak), show its
  official images (the publisher's site or press kit) with the credit on screen: a news
  short about GTA 6 with no picture of GTA 6 looks broken.
- Terminal output is always real output you produced.
- Never echo or ask for the API key; read it from the OS keychain.
- YouTube uploads are always private; a publish date only with the creator's OK; YouTube
  credentials live only in the OS keychain.
