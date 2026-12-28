#!/usr/bin/env python3
"""Basic FFmpeg assembler for a voice-over-led edit plan."""
import argparse, json, subprocess, shutil, tempfile, os, sys
from pathlib import Path

PRESETS={"short":(1080,1920),"reel":(1080,1920),"landscape":(1920,1080)}
def run(cmd):
    p=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
    if p.returncode: raise RuntimeError(p.stderr[-5000:])
def probe_duration(path):
    p=subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","default=noprint_wrappers=1:nokey=1",str(path)],capture_output=True,text=True)
    if p.returncode: raise RuntimeError(p.stderr)
    return float(p.stdout.strip())
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("plan")
    ap.add_argument("--output",default="final_video.mp4")
    a=ap.parse_args()
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        raise SystemExit("Install FFmpeg (ffmpeg + ffprobe) and add them to PATH.")
    plan_path=Path(a.plan).resolve()
    base=plan_path.parent
    plan=json.loads(plan_path.read_text(encoding="utf-8"))
    fmt=plan.get("format","short")
    if fmt not in PRESETS: raise SystemExit("format must be short, reel, or landscape")
    w,h=PRESETS[fmt]
    def path(v): 
        p=Path(v); return p if p.is_absolute() else base/p
    vo=path(plan["voiceover"])
    if not vo.exists(): raise SystemExit(f"Voice-over not found: {vo}")
    total=probe_duration(vo)
    clips=plan.get("clips",[])
    if not clips: raise SystemExit("No clips supplied in clips[]")
    with tempfile.TemporaryDirectory() as td:
        td=Path(td); normalized=[]
        # Normalize each clip into the selected frame size and a common frame rate.
        for i,c in enumerate(clips):
            src=path(c["file"])
            if not src.exists(): raise SystemExit(f"Clip not found: {src}")
            dur=float(c.get("duration",0))
            if dur<=0: raise SystemExit(f"Clip {i+1} needs positive duration")
            out=td/f"clip_{i:03d}.mp4"
            vf=f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},fps=30,format=yuv420p"
            run(["ffmpeg","-y","-v","error","-stream_loop","-1","-i",str(src),"-t",str(dur),"-vf",vf,"-an","-c:v","libx264","-preset","medium","-crf","18",str(out)])
            normalized.append(out)
        concat=td/"concat.txt"
        concat.write_text("".join(f"file '{str(p).replace(chr(39), chr(39)+chr(92)+chr(39)+chr(39))}'\n" for p in normalized),encoding="utf-8")
        silent=td/"visual.mp4"
        run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",str(concat),"-t",str(total),"-c","copy",str(silent)])
        inputs=["-i",str(silent),"-i",str(vo)]
        filters=["[1:a]aresample=48000,volume=1.0[vo]"]
        mix_inputs=["[vo]"]
        idx=2
        music=plan.get("music")
        if music:
            mp=path(music)
            if mp.exists():
                inputs += ["-stream_loop","-1","-i",str(mp)]
                vol=float(plan.get("music_volume",0.08))
                filters.append(f"[{idx}:a]aresample=48000,volume={vol}[music]")
                mix_inputs.append("[music]"); idx+=1
        for j,s in enumerate(plan.get("sfx",[])):
            sp=path(s["file"])
            if not sp.exists(): continue
            inputs += ["-i",str(sp)]
            delay=max(0,int(float(s.get("time",0))*1000))
            vol=float(s.get("volume",0.3))
            filters.append(f"[{idx}:a]aresample=48000,volume={vol},adelay={delay}|{delay}[sfx{j}]")
            mix_inputs.append(f"[sfx{j}]"); idx+=1
        filters.append("".join(mix_inputs)+f"amix=inputs={len(mix_inputs)}:duration=first:dropout_transition=0,alimiter=limit=0.95[aout]")
        cap=plan.get("captions")
        vf=[]
        if cap and path(cap).exists():
            cp=str(path(cap)).replace("\\","/").replace(":","\\:")
            vf.append(f"subtitles='{cp}':force_style='FontName=Noto Sans Tamil,FontSize=18,Outline=2,Shadow=1,Alignment=2,MarginV=180'")
        cmd=["ffmpeg","-y","-v","error"]+inputs+["-filter_complex",";".join(filters),"-map","0:v:0","-map","[aout]"]
        if vf: cmd += ["-vf",vf[0]]
        out=Path(a.output).resolve(); out.parent.mkdir(parents=True,exist_ok=True)
        cmd += ["-t",str(total),"-r","30","-c:v","libx264","-preset","slow","-crf","18","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart",str(out)]
        run(cmd)
        print(f"Exported: {out}")
        print(f"Duration: {probe_duration(out):.2f}s | Resolution: {w}x{h} | Format: {fmt}")
if __name__=="__main__":
    try: main()
    except Exception as e: print(f"ERROR: {e}",file=sys.stderr); sys.exit(1)
