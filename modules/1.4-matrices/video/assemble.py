"""Join the on-camera intro, the rendered scenes and the narration into one video.

Run from the folder that holds assets/ (intro.mp4, t02.wav..t22.wav, t25.wav, durations.json,
order.json) and out/ (scene .mp4 files, lower.png, boardpatch.png from render.py and boardpatch.py).
Writes final/module_1_4_matrices.mp4. Loudness is normalised afterwards (see README).
"""
import json, os, subprocess

A, O, F = "assets", "out", "final"
os.makedirs(F, exist_ok=True)
d = json.load(open(f"{A}/durations.json"))
order = json.load(open(f"{A}/order.json"))
V = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", "30"]
AU = ["-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2"]


def run(cmd):
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"] + cmd, check=True)


parts = []
for k in order:
    out = f"{F}/{k}.mp4"
    tmp = out + ".tmp.mp4"
    if k == "intro":
        # 720p talking-head clip, scaled up, with the board patch and the name caption on top
        run(["-i", f"{A}/intro.mp4", "-loop", "1", "-i", f"{O}/lower.png", "-i", f"{O}/boardpatch.png",
             "-filter_complex",
             "[0:v]scale=1920:1080:flags=lanczos,fps=30[s];[s][2:v]overlay=0:0,format=yuv420p[b];"
             "[1:v]format=rgba,fade=t=in:st=1.0:d=0.5:alpha=1,fade=t=out:st=6.5:d=0.5:alpha=1[l];"
             "[b][l]overlay=0:0:shortest=1[v];[0:a]aresample=48000[a]",
             "-map", "[v]", "-map", "[a]"] + V + AU + [tmp])
    else:
        dur, src = d[k], f"{O}/{k}.mp4"
        wav = {"outro": f"{A}/t25.wav"}.get(k, f"{A}/t{k}.wav" if k.isdigit() else None)
        delay = 300 if k == "outro" else 150
        if wav:
            run(["-i", src, "-i", wav, "-filter_complex", f"[1:a]adelay={delay}|{delay},apad,atrim=0:{dur}[a]",
                 "-map", "0:v", "-map", "[a]", "-c:v", "copy"] + AU + ["-t", str(dur), tmp])
        else:  # title and end cards: silent
            run(["-i", src, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-map", "0:v", "-map", "1:a",
                 "-c:v", "copy"] + AU + ["-t", str(dur), tmp])
    os.replace(tmp, out)
    parts.append(out)

open(f"{F}/list.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
run(["-f", "concat", "-safe", "0", "-i", f"{F}/list.txt", "-c", "copy", "-movflags", "+faststart",
     f"{F}/module_1_4_matrices.tmp.mp4"])
os.replace(f"{F}/module_1_4_matrices.tmp.mp4", f"{F}/module_1_4_matrices.mp4")
