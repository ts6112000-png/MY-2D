#!/usr/bin/env python3
"""Print media metadata using ffprobe."""
import json, subprocess, sys, shutil
if len(sys.argv) < 2:
    raise SystemExit("Usage: python probe_media.py <media-file>")
if not shutil.which("ffprobe"):
    raise SystemExit("ffprobe not found. Install FFmpeg and ensure ffprobe is on PATH.")
p = subprocess.run(["ffprobe","-v","error","-show_streams","-show_format","-of","json",sys.argv[1]],capture_output=True,text=True)
if p.returncode:
    raise SystemExit(p.stderr)
data=json.loads(p.stdout)
fmt=data.get("format",{})
print(json.dumps({
 "file":sys.argv[1],
 "duration_seconds":float(fmt.get("duration",0) or 0),
 "format":fmt.get("format_name"),
 "streams":[{k:s.get(k) for k in ("codec_type","codec_name","width","height","r_frame_rate","sample_rate","channels","pix_fmt")} for s in data.get("streams",[])]
},indent=2,ensure_ascii=False))
