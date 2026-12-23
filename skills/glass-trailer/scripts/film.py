"""python film.py stills [t1 t2 ...]   pictures of the trailer -> stills/sheet_N.jpg (no times = start, middle and end of every shot)
python film.py render              every frame, music and sound -> trailer.mp4
python film.py render 12.5 16      only re-draws that part (seconds), then exports again"""
import glob, json, os, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(__file__)); from common import *
here = os.path.dirname(os.path.abspath(__file__)); eng = os.path.join(os.path.dirname(here), "engine"); c = cfg(); need("ffmpeg", "node"); ch = chrome()
if not ch: sys.exit("Google Chrome not found. Run setup_check.py")
env = dict(os.environ, CHROME=ch)
def stage():
    """_film/ = the page that is photographed: engine files + this project's files"""
    os.makedirs("_film", exist_ok=True); shutil.copytree(eng, "_film", dirs_exist_ok=True)
    if not os.path.exists("logos.js"): open("logos.js", "w").write("window.LG={};")
    for f in ("tl.js", "logos.js", "scenes.js"): shutil.copy(f, "_film/" + f)
    for d in ("frames", "cut", "img"):
        l = "_film/" + d
        if os.path.isdir(d) and not os.path.exists(l):
            try: os.symlink(os.path.abspath(d), l, target_is_directory=True)
            except OSError: subprocess.run(["cmd", "/c", "mklink", "/J", os.path.abspath(l), os.path.abspath(d)], check=True)
def node(*a):
    r = subprocess.run(["node", os.path.join(here, "render.js"), ".", *map(str, a)], env=env, capture_output=True, text=True)
    if r.stdout.strip(): print(r.stdout.strip())
    if r.returncode: sys.exit(r.stderr[-800:] or "render stopped, see ERROR above")
def sheet(files, out, cols, w):
    from PIL import Image
    h = w * 9 // 16; s = Image.new("RGB", (cols * w, h * -(-len(files) // cols)))
    for i, f in enumerate(files): s.paste(Image.open(f).resize((w, h)), ((i % cols) * w, i // cols * h))
    s.save(out, quality=88); print("look at", out)
mode = sys.argv[1] if len(sys.argv) > 1 else ""
if mode == "stills":
    stage(); shutil.rmtree("stills", ignore_errors=True); T = [float(x) for x in sys.argv[2:]]; node("stills", "stills", 0)
    I = json.load(open("info.json")); T = T or sorted({round(a + (b - a) * k, 3) for a, b in I["shots"] for k in (.04, .3, .6, .97)}); os.remove("stills/s_000.00.jpg")
    with ThreadPoolExecutor(4) as e: list(e.map(lambda p: node("stills", "stills", *p) if p else None, [T[i::4] for i in range(4)]))
    F = sorted(glob.glob("stills/s_*.jpg")); [sheet(F[i:i + 24], f"stills/sheet_{i // 24}.jpg", 4, 640) for i in range(0, len(F), 24)]
    print("shots (start, length):", "  ".join(f"{a:.2f}/{b - a:.2f}" for a, b in I["shots"]))
elif mode == "render":
    stage(); node("stills", "stills", 0); D = json.load(open("info.json"))["dur"]; N = round(D * 60); os.makedirs("seq", exist_ok=True)
    a, b = (int(float(sys.argv[2]) * 60), min(N, int(float(sys.argv[3]) * 60) + 1)) if len(sys.argv) > 3 else (0, N)
    if a == 0 and b == N: shutil.rmtree("seq"); os.makedirs("seq")
    P = [(x, min(b, x + 90)) for x in range(a, b, 90)]; W = max(2, min(6, (os.cpu_count() or 4) // 2)); print(f"drawing {b - a} frames with {W} browsers")
    with ThreadPoolExecutor(W) as e: list(e.map(lambda p: node("frames", "seq", *p), P))
    n = len(glob.glob("seq/*.jpg"))
    if n != N: sys.exit(f"{n} frames on disk, expected {N}. Run a full render.")
    if subprocess.run([sys.executable, os.path.join(here, "mix.py")]).returncode: sys.exit(1)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "60", "-i", "seq/%05d.jpg", "-i", "mix.wav", "-vf", "scale=in_color_matrix=bt601:in_range=pc:out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-maxrate", "16M", "-bufsize", "24M", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-c:a", "aac", "-b:a", "320k", "-shortest", "-movflags", "+faststart", "trailer.mp4"], check=True)
    print("trailer.mp4", f"{os.path.getsize('trailer.mp4') / 1e6:.0f} MB. Now run check.py")
else: sys.exit(__doc__)
