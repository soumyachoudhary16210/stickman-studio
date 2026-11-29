# stickman-studio

**Make finished 2D animation videos just by chatting in the free Gemini app.**
Stickman character stories and research-documentary motion graphics, with
Hindi/Hinglish voiceover, no paid tools, no APIs, no editing software.

Made for **Baba Unplugged**.

You chat with Gemini about your idea; the skill writes a small animation
script, wraps it in a self-contained `player.html`, and your browser records
it into a real video file. Works for landscape (YouTube) and vertical
(Reels/Shorts).

## Install in Gemini (free app or web, one time)

1. Download `stickman-studio.zip` from this repo (open the zip file above and hit
   Download). It holds the full skill: SKILL.md, player engine, references, scripts,
   examples.
2. In Gemini: open the skills manager (Gem Apps/skills), choose
   "Upload a skill", and select the zip. (Gemini supports zip uploads up to
   100MB; this one is tiny.)
3. Start a chat and say what video you want. The skill interviews you
   (duration, idea, category, landscape/vertical, your voice or free AI
   voice), writes the script with you, then hands you the video player.

## Making a video (per video, ~5-10 min)

1. Answer the interview; approve the script and scene list.
2. Voice: record your own voice right in the chat, or do one 2-minute side
   trip to Google AI Studio (free, same Google login) for an AI voiceover -
   the skill gives you the exact lines to paste and where to click.
3. Open the player it gives you, tap Play to preview, tap Record WebM.
   A 60s film records in 60s and lands in your downloads.
4. Upload to YouTube as-is (WebM works) or convert to MP4 for Instagram.

## What's inside

- `SKILL.md` - the interview and the whole workflow (this is what Gemini reads)
- `player/engine.js` - the browser animation engine (sets, characters,
  motion-graphics kit, camera)
- `scripts/` - the Python twin engine + voice/alignment/bundling tools for
  coding tools and the Claude app (see references/platform-notes.md)
- `references/` - script playbook, style bible, motion craft, voiceover
  routes, engine references, platform notes, credits
- `examples/` - demo films in both engines

## Categories

Cartoon story, suspense, real-life, documentary, map. Hindi/Hinglish and
English. On-screen text Roman; TTS scripts Devanagari.

## License

MIT - see LICENSE. Engine architecture adapted from MIT-licensed /stickman
(michxlai) and TechCM 2d-animation; details in references/credits.md.
