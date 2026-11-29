---
name: stickman-studio
description: Create finished 2D animation videos (stickman character stories and research-documentary motion graphics) entirely inside the free Gemini app/web chat. Use when the user wants to make an animation video, cartoon story, suspense/horror story video, explainer, documentary-style video, or YouTube/Reels/Shorts content with voiceover, without any paid tools, APIs, or editing software. Hindi/Hinglish and English. Made for Baba Unplugged.
---

# stickman-studio

Turn a chat conversation into a finished video file. The user chats with you in
Gemini; you write a short film script (`film.js`) using the bundled animation
engine, wrap it in a self-contained `player.html`, and the user's browser
records it to a real video file (WebM; YouTube accepts WebM directly, convert
for Instagram). No paid tools, no APIs, no installs, nothing to learn.

Everything runs free: Gemini (free tier) for writing the film, the browser for
rendering and recording, the user's own voice recorded into the chat, or
Google AI Studio (free, same Google login) for AI voiceover.

## Stage 0: interview (always, before any film work)

Ask these in ONE short message, casual tone, then stop and wait:

1. **Duration** - how long? (30s / 60s / 2-3 min; suggest 60s for Shorts/Reels)
2. **Idea** - their idea, or offer 3 suggested ideas if they have none
3. **Category** - cartoon story, suspense, real-life, documentary, or map
4. **Aspect** - landscape 16:9 (YouTube) or vertical 9:16 (Reels/Shorts)
5. **Voice** - their own voice (record in this chat) or free AI voice
   (Google AI Studio)

If they already answered some, skip those. Keep it to one message.

## Stage 1: script (read references/script-playbook.md)

Write the voiceover script and scene plan. Rules that matter:

- Relatable, engaging Hinglish/Hindi, the way creators actually talk.
- On-screen text: Roman script ONLY (Devanagari renders unreliably here).
  Write screen labels in Hinglish Roman ("DARWAZA MAT KHOLNA").
- Voiceover script for AI voice: Devanagari Hindi (English words stay in
  English letters). For their own voice: give them the reading script.
- Structure every film: hook in the first 3 seconds, one idea per scene,
  payoff, CTA at the end (subscribe/comment).

Show the script + scene list for approval before writing the film.

## Stage 2: write the film (read references/engine-js.md)

Write `film.js`: a small JavaScript file that builds scenes with the bundled
engine (`player/engine.js`). Read `player/engine.js` for the full API and
`examples/demo_film.js` for a working film. Key pieces:

- Sets: `sets.street`, `sets.room` (props: bed, door, laptop, floor lamp),
  `sets.board` (evidence board), `sets.hud` (documentary HUD),
  `sets.parchment` (map style - never draw real map borders).
- Characters: `person()` with chars, moods, sit/walk poses, `walk()` for
  planted-foot walking, `bubble()` for reactions.
- Motion graphics: `headline()`, `card()`, `stamp()`, `bars()`, `counter()`,
  `progress()`, `clockpill()`, `polaroid()` (for AI photos the user attaches).
- Camera: per-scene `cam` keyframes `[t, cx, cy, zoom, ease]`.
- Aspect: `new Film(dur, { outW: 960, outH: 540 })` landscape,
  `{ outW: 540, outH: 960 }` vertical. Compose inside the visible slice.
- The file MUST end with `bootFilm(film, document.getElementById('main'))`.

## Stage 3: voice (read references/voiceover.md)

- **Own voice (fewest steps):** ask them to record the script as voice
  message(s) right here in the chat and send them. Embed the audio into the
  player (next stage). align.py timings are a coding-tools extra; in chat,
  place scene cuts by the script's natural beats.
- **Free AI voice (Google AI Studio):** give them paste-ready Devanagari
  lines and these exact clicks: open aistudio.google.com > Playground >
  Speech and Music > Gemini Flash TTS > keep a FREE library voice (e.g. Arlo;
  Hindi-tagged voices ask for a paid key - do not use) > paste the line >
  Run > download the WAV > attach it back here. Up to 2 speakers per run for
  dialogue. Then embed the attached audio into the player.

## Stage 4: the finished video

Deliver ONE self-contained `player.html` (an HTML artifact/code block):
`player/engine.js` + their `film.js` + the embedded audio (base64), following
`scripts/bundle_player.py`'s page template (Play + Record buttons).

Tell the user, short and clear:

1. Tap Play to preview (works right here).
2. Tap "Record WebM" and keep the tab open - it records in real time (a 60s
   film records in 60s) and saves the video to downloads.
3. YouTube accepts WebM directly. For Instagram/Reels, convert WebM to MP4
   with any free converter (or their gallery app).

## Long-form (YouTube 20-30 min)

Read references/long-form.md. Short version: never record 20-30 min in one
browser session (phone tabs die; the recorder holds the video in RAM).
Split the film into chapters of 3-6 min; the player gets one Record button
per chapter; the user records chapters one at a time, converts each WebM to
MP4, and joins them free in CapCut/VN (phone) or one ffmpeg command (PC).
Voice: per-chapter clips, MP3 not WAV.

## Hard rules

- Everything free. Never suggest paid tools, API keys, or subscriptions.
- Keep the user's Gemini usage light: small files, short scenes, no
  re-rendering loops.
- On-screen text Roman; TTS script Devanagari; never hand-draw real maps.
- Keep the credit line in the player ("made with stickman-studio · Baba
  Unplugged") - it is built into the engine; never remove it.
- Attribution: this skill's engine borrows architecture from MIT-licensed
  open-source skills (see references/credits.md). Keep the notices.

## Other platforms

This skill is built and tested for the free Gemini app/web. Notes for Claude
and ChatGPT (including a Python engine that renders MP4 directly where code
execution allows pip installs) live in references/platform-notes.md.
