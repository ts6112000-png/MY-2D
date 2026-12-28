---
name: tamil-pro-video-editor
description: Create polished Tamil finance, facts, educational and storytelling videos from a user-provided Tamil script and voice-over. Supports YouTube Shorts, Instagram Reels and landscape YouTube videos, with timed visuals, captions, SFX, motion graphics and VFX.
---

# Tamil Pro Video Editor

## Goal
Turn the user's supplied **Tamil script + voice-over** into a professional, ready-to-publish video. The reference video supplied by the user is a bright, clean, stylized 3D cartoon explainer: readable compositions, expressive characters, clear environments, simple storytelling and frequent visual changes. Use it as a quality/style reference, not as material to copy. Do not reuse its footage, characters, logos, or exact scenes.

## Required inputs
Ask only for missing essentials:
- Tamil script (plain text or document).
- Voice-over audio (WAV/MP3/M4A).
- Output format: `short` (9:16), `reel` (9:16), or `landscape` (16:9). If not stated, ask once.
- Optional: brand logo, character reference images, preferred visual style, music choice.
If the user supplies both script and voice-over, do not ask them to repeat either.

## Workflow
1. **Inspect inputs**
   - Probe audio duration, sample rate and channels.
   - Read the Tamil script and split it into meaningful spoken beats.
   - Listen to/analyze the voice-over when audio tools are available. Align every beat to actual speech pauses and emphasis; never force equal-duration scenes.
   - If speech recognition is available, transcribe the VO in Tamil and compare it with the supplied script. Report uncertain/mismatched words and use the audio as timing truth. Do not silently rewrite the script.
2. **Create an edit plan**
   - Build a shot list with: start/end time, exact Tamil phrase, visual action, camera framing/movement, on-screen text, transition, SFX, VFX and asset prompt.
   - Aim for a visual change every 2–5 seconds for Shorts/Reels and every 3–7 seconds for landscape, but preserve longer shots when the narration needs breathing room.
   - Hook: make the first 1–3 seconds visually clear and attention-grabbing. Do not add new spoken words.
   - Use one visual idea per shot. Keep captions short and readable.
3. **Generate or source visuals**
   - Prefer original visuals generated for this project. Keep characters, clothing, proportions, props, colors and locations consistent across shots.
   - For the user's reference style: bright polished 3D cartoon/explainer look, expressive faces, soft studio lighting, clean geometry, crisp edges, colorful but controlled palette, clear depth and uncluttered backgrounds.
   - For finance topics, use visual metaphors (coins, wallet, bank, calendar, budget board, phone UI) rather than random stock footage.
   - Never invent real financial data, logos, bank screens, or factual labels. Keep numbers exactly as supplied in the script.
   - If no image/video generation tool is configured, create a precise asset-generation prompt pack and use available user-provided assets. Do not pretend that missing footage has been generated.
4. **Edit**
   - Use FFmpeg (or an available professional video editor) to assemble the edit.
   - Preserve voice-over clarity. VO is the primary audio; duck music beneath it. Default music level: very low, or no music if requested.
   - Add tasteful SFX at meaningful visual events: whoosh for transitions, pop for icons/text, click for UI, coin/cash sound for money visuals, impact for emphasis. Avoid constant noisy effects.
   - Add motion graphics: animated titles, number callouts, arrows, outlines, progress bars, charts and simple UI overlays. Keep text inside safe margins.
   - Use subtle VFX: glow, light sweep, particles, speed ramp or camera shake only when motivated. Never overuse.
   - Add Tamil subtitles/captions. Use a Tamil-capable font such as Noto Sans Tamil / Noto Sans Tamil UI / Latha if installed. Check glyph rendering; never output broken boxes.
   - Keep captions away from the bottom UI zones and avoid covering faces or important objects.
5. **Quality control**
   - Verify exact resolution, frame rate, duration, audio sync, clipping, black frames, missing assets, subtitle spelling and safe margins.
   - Watch the full rendered file if playback tools are available. Fix problems before delivery.
   - Export H.264 MP4, AAC audio, 1080p where source assets allow, 30 fps by default. Use high quality settings.
   - Deliver final MP4, subtitle file (SRT), edit plan (JSON/CSV) and any reusable asset prompts.
6. **Final response**
   - State what was created, format/resolution/duration and any limitations.
   - Provide the actual output file links. Never claim an export succeeded unless the file exists and has been checked.

## Format presets
- `short`: 1080x1920, 9:16, 30 fps, MP4 H.264/AAC. Strong opening image, large Tamil captions, safe margins.
- `reel`: 1080x1920, 9:16, 30 fps, MP4 H.264/AAC. Similar to Shorts; avoid platform UI areas.
- `landscape`: 1920x1080, 16:9, 30 fps, MP4 H.264/AAC. More breathing room, wider compositions, captions lower-third but above controls.

## Timing and recognition rules
- The voice-over duration is the master timeline.
- Use speech recognition if available, but manually verify Tamil words against the user's supplied script.
- Align cuts to phrase boundaries, pauses, and emphasized words.
- If the supplied audio and script differ, flag the exact phrase and ask only if it changes the meaning; otherwise preserve spoken audio and note the discrepancy.
- Never speed up or pitch-shift the user's voice unless explicitly requested.
- Do not fabricate narration or add a new voice-over.

## Visual and audio standards
- Crisp, clean, professional output; avoid blurry, stretched, noisy or low-resolution assets.
- Keep a coherent color grade across all scenes.
- Use motion intentionally: gentle push-ins, pans, parallax, animated labels and kinetic typography.
- Sound effects should support meaning and be mixed below the voice. Avoid clipping.
- Use royalty-free/licensed music and SFX only. If licensing is unclear, omit them.
- Do not add background music by default unless the user requests it; when used, keep it subtle.
- For financial content, include a concise educational disclaimer only if the user supplied one or asks for it. Never turn illustrative examples into personal financial advice.

## Tooling
Use installed Claude Code tools, media-generation tools and local command-line utilities available in the environment. Check for `ffmpeg` and `ffprobe` before editing. The included scripts provide media inspection and a basic assembly path. For transcription, use a configured speech-to-text tool; for generated scenes, use a configured image/video generation provider. API keys must come from environment variables or secure settings, never hard-code them.

## Included scripts
- `scripts/probe_media.py`: inspect audio/video metadata.
- `scripts/assemble_video.py`: assemble a sequence of clips, voice-over, optional music, SFX and SRT subtitles using FFmpeg. See README for the input JSON schema.
