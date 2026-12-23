"""python frames.py   saves the camera frames each bite needs -> frames/<speaker>/000123.jpg (number = source second x frame_fps)"""
import glob, os, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__)); from common import *
c = cfg(); need("ffmpeg"); F = c.get("frame_fps", 24); R = {k: [] for k in c["speakers"]}; both = {b["id"] for b in c["bites"] if b.get("both")}
for b in c["bites"]:
    for a, e in b["ranges"]:
        for k in (R if b["id"] in both else [b["spk"]]): R[k].append((max(0, a - 1.0), e + 2.5))
for k, L in R.items():
    d = f"frames/{k}"; os.makedirs(d, exist_ok=True)
    for a, e in L:
        i = int(a * F); n = int(e * F) - i
        if all(os.path.exists(f"{d}/{x:06d}.jpg") for x in range(i, i + n)): continue
        tmp = f"{d}/tmp"; shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{(i + .25) / F:.6f}", "-i", c["speakers"][k]["video"], "-vf", f"fps={F}:start_time=0,scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080", "-frames:v", str(n), "-q:v", "2", f"{tmp}/%06d.jpg"], capture_output=True, text=True)
        if r.returncode: sys.exit(r.stderr[-600:])
        for g in sorted(glob.glob(f"{tmp}/*.jpg")): os.replace(g, f"{d}/{i + int(os.path.basename(g)[:6]) - 1:06d}.jpg")
        shutil.rmtree(tmp)
    print(k, len(glob.glob(d + "/*.jpg")), "frames")
