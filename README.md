# Tamil Pro Video Editor — Claude Skill

A reusable Claude skill for turning your Tamil script + your own voice-over into polished Shorts, Reels and landscape YouTube videos.

## Reference style
The supplied reference clip is a vertical 9:16, bright stylized 3D cartoon explainer with clean environments and expressive characters. This skill uses those broad qualities as a visual direction; it does **not** copy the source clip, its characters or exact shots.

## Install in Claude
1. Unzip this folder.
2. In Claude, open **Customize / Skills** (or the Skills section available in your Claude account).
3. Choose **Add skill** / **Upload skill** and upload the folder as a ZIP if ZIP upload is supported.
4. Enable `Tamil Pro Video Editor`.
5. Start a new task and attach your Tamil script and voice-over audio.

If Claude asks for a skill folder, upload the unzipped `Tamil_Pro_Video_Editor_Skill` folder. Menu labels can vary by Claude version.

## How to use
Example prompt:

> Use Tamil Pro Video Editor. My script and Tamil voice-over are attached. Make a 9:16 YouTube Short, around the supplied voice-over length. Use clean premium 3D cartoon explainer visuals, dynamic but readable Tamil captions, meaningful SFX and subtle VFX. Keep my original voice. No background music. Deliver the final MP4 and SRT.

For landscape:

> Make a 16:9 YouTube video from my attached Tamil script and voice-over. Use a professional documentary/explainer visual style, clear Tamil captions, motion graphics, SFX and subtle VFX.

## Input package
Recommended project structure:
```text
project/
  script.txt
  voiceover.mp3
  assets/
    scene_01.mp4
    scene_02.mp4
    ...
    sfx/
      whoosh.wav
      pop.wav
  edit_plan.json
  captions.srt
```

## Included FFmpeg assembly helper

Requirements:
- Python 3.9+
- FFmpeg + ffprobe installed and available on PATH

Probe files:
```bash
python scripts/probe_media.py voiceover.mp3
python scripts/probe_media.py scene_01.mp4
```

Assemble:
```bash
python scripts/assemble_video.py edit_plan.json --output final_video.mp4
```

### `edit_plan.json` schema
```json
{
  "format": "short",
  "voiceover": "voiceover.mp3",
  "music": null,
  "music_volume": 0.08,
  "captions": "captions.srt",
  "clips": [
    {"file": "assets/scene_01.mp4", "start": 0, "duration": 4.2},
    {"file": "assets/scene_02.mp4", "start": 4.2, "duration": 3.8}
  ],
  "sfx": [
    {"file": "assets/sfx/whoosh.wav", "time": 3.9, "volume": 0.35}
  ]
}
```
Clip durations should add up to the voice-over duration. If the total is shorter, the last clip is extended; if longer, it is trimmed. SFX times are seconds from the start. Paths are relative to the JSON file's directory.

The helper scales/crops visuals to the selected aspect ratio, overlays subtitles when provided, mixes voice-over with optional low-level music and SFX, and exports H.264/AAC MP4. For complex animated typography, tracked motion, advanced compositing or generated scenes, use Claude's available video tools/editor in addition to this helper.
