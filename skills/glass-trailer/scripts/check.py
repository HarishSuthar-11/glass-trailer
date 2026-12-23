"""python check.py   everything that can be measured, plus picture sheets in check/ that must be LOOKED at"""
import difflib, glob, json, os, re, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__)); from common import *
need("ffmpeg", "ffprobe"); F = "trailer.mp4"; I = json.load(open("info.json")); T = json.load(open("tl.json")); shutil.rmtree("check", ignore_errors=True); os.makedirs("check"); bad = 0
def say(ok, s):
    global bad; bad += not ok; print(("ok   " if ok else "FIX  ") + s)
r = lambda *a: subprocess.run(a, capture_output=True, text=True)
e = r("ffmpeg", "-v", "error", "-i", F, "-f", "null", "-").stderr; say(not e, "file plays without errors" + e[:200])
n = int(r("ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", F).stdout.strip().strip(",")); say(n == round(T["dur"] * 60), f"{n} frames, {n / 60:.1f} s at 60 fps")
x = r("ffmpeg", "-i", F, "-vf", "blackdetect=d=0.05:pix_th=0.05", "-af", "ebur128=peak=true", "-f", "null", "-").stderr; L = float(x[x.rindex("I:") + 2:].split()[0]); P = float(re.findall(r"Peak:\s+(-?[\d.]+)", x)[-1]); say(-16.5 < L < -13.5, f"loudness {L} LUFS"); say(P <= -.8, f"peak {P} dB"); say("black_start" not in x, "no black frames")
for a, b in I["shots"]:
    if b - a < .7: say(False, f"shot at {a:.2f} is only {b - a:.2f} s: too short to read")
for s, a, b, h in I["caps"]:
    if h < .2: say(False, f'caption "{s}" disappears {h:.2f} s after its last word: merge it with the next one or start the next shot later')
nz = lambda s: re.sub(r"[^\w' ]", "", s.lower()).split()
try:
    from faster_whisper import WhisperModel
    m = WhisperModel("small.en" if len(sys.argv) < 2 else sys.argv[1], compute_type="int8")
    for p in T["pieces"]:
        r("ffmpeg", "-v", "error", "-y", "-ss", str(max(0, p["t0"] - .25)), "-t", str(p["t1"] - p["t0"] + .5), "-i", F, "-vn", "-ac", "1", "-ar", "16000", "check/_l.wav")
        got = " ".join(g.text for g in m.transcribe("check/_l.wav", beam_size=3)[0]).strip(); want = " ".join(w[0] for w in T["words"] if w[2] == p["spk"] and p["t0"] - .06 <= w[1] < p["t1"]); q = difflib.SequenceMatcher(None, nz(want), nz(got)).ratio()
        say(q > .75, f'{p["id"]}: heard "{got}"' + ("" if q > .75 else f'   expected "{want}"'))
    os.remove("check/_l.wav")
except ImportError: print("skip speech check (pip install faster-whisper)")
from PIL import Image
S = sorted(glob.glob("seq/*.jpg")); k = [round(a * 60) for a, _ in I["shots"]][1:]
def sheet(idx, name, cols, w):
    h = w * 9 // 16; s = Image.new("RGB", (cols * w, h * -(-len(idx) // cols)))
    for i, f in enumerate(idx): s.paste(Image.open(S[min(f, len(S) - 1)]).resize((w, h)), ((i % cols) * w, i // cols * h))
    s.save("check/" + name, quality=86); print("LOOK check/" + name)
sheet([f for c in k for f in (c - 1, c)], "cuts.jpg", 8, 320); A = list(range(0, len(S), 12))
for i in range(0, len(A), 60): sheet(A[i:i + 60], f"every_0.2s_{i // 60}.jpg", 10, 256)
print("\n" + (f"{bad} thing(s) to fix." if bad else "Everything measured is fine.") + " Now look at every sheet, and have a person listen once with sound: these checks cannot hear.")
