"""python mix.py   voice + music + sound effects -> mix.wav (-15 LUFS). All effects are generated here, so there is nothing to license.
trailer.json "music": {"file": "music.mp3", "start": 12.0, "gain": 0, "hush": "last_bite"}   hush = music stops ~0.3 s before that bite and comes back after its first word"""
import json, os, subprocess, sys
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, sosfiltfilt
sys.path.insert(0, os.path.dirname(__file__)); from common import *
c = cfg(); T = json.load(open("tl.json")); I = json.load(open("info.json")); N = int(T["dur"] * SR); t = np.arange(N) / SR; db = lambda x: 10 ** (x / 20); nz = lambda x: x / (np.abs(x).max() + 1e-9)
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", "voice.wav", "-af", "highpass=f=75,acompressor=threshold=-24dB:ratio=2.5:attack=12:release=180:makeup=2", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-"], capture_output=True).stdout
v = np.frombuffer(raw, np.float32)[:N].copy(); v = np.r_[v, np.zeros(N - len(v))]
for p in T["pieces"]:
    for a, b, _ in p["subs"]:
        a, b = int(a * SR), int(b * SR); y = v[a:b]; y = y[np.abs(y) > .01]
        if len(y): v[a:b] *= db(float(np.clip(-18 - 20 * np.log10(np.sqrt((y ** 2).mean())), -7, 7)))
lo = lambda f, n=2: butter(n, f, "low", fs=SR, output="sos"); env = sosfiltfilt(lo(4), np.abs(v)); env = np.clip(env / (np.percentile(env, 80) + 1e-9), 0, 1)
M = c.get("music") or {}; bed = np.zeros((N, 2)); last = I["shots"][-1][0]
if M.get("file"):
    m = pcm(M["file"], M.get("start", 0), T["dur"], 2); m = np.r_[m, np.zeros((max(0, N - len(m)), 2))][:N]
    if len(np.trim_zeros(np.abs(m).sum(1), "b")) < N - SR: print("! the music ends before the trailer does: use an earlier start or a longer track")
    m *= db(-19) / (np.sqrt((m ** 2).mean()) + 1e-9); G = M.get("gain", 0); g = db(-11.5 + G) * (1 - env) + db(-14.5 + G) * env
    if M.get("hush"):
        h = next(p for p in T["pieces"] if p["id"] == M["hush"]); w0 = [w for w in T["words"] if h["t0"] - .06 <= w[1] < h["t1"]]; g = np.where((t > h["t0"] - .3) & (t < (w0[0][3] if w0 else h["t0"] + .4)), 0, g)
    g = np.where(t > last, db(-1 + G), g); g = sosfiltfilt(butter(1, 9, "low", fs=SR, output="sos"), g) * np.clip(t / .05, 0, 1) * np.clip((T["dur"] - t) / 1.6, 0, 1) ** 1.3; bed = m * g[:, None]
else: print("! no music set in trailer.json: voice and effects only")
fx = np.zeros((N, 2)); st = lambda x: np.stack([x, x], 1)
def put(x, at, gn, pk=0):
    i = int(at * SR) - pk; a = max(0, i); b = min(N, i + len(x))
    if b > a: fx[a:b] += x[a - i:b - i] * db(gn)
def noise(d, lo_, hi, a, seed=1):
    k = np.arange(int(d * SR)) / SR; x = sosfilt(butter(2, [lo_, hi], "band", fs=SR, output="sos"), np.random.default_rng(seed).normal(0, 1, (len(k), 2)), axis=0); return nz(x * (np.minimum(k / a, 1) * np.exp(-np.maximum(k - a, 0) * (4 / (d - a))))[:, None])
def ping(f, d, dc): k = np.arange(int(d * SR)) / SR; return st(np.sin(2 * np.pi * f * k) * np.exp(-k * dc) * np.minimum(k / .002, 1))
def thump(f0, f1, d, dc): k = np.arange(int(d * SR)) / SR; f = f1 + (f0 - f1) * np.exp(-k * 18); return st(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-k * dc) * np.minimum(k / .004, 1))
WS = nz(noise(.62, 250, 2600, .24, 3) + .5 * noise(.62, 1800, 6500, .28, 4)); wp = int(.24 * SR); HIT = nz(thump(120, 48, .6, 7) + .12 * noise(.6, 300, 1800, .003, 5)); BOOM = nz(thump(90, 34, 1.6, 2.6) + .1 * noise(1.6, 150, 900, .004, 6))
k = np.arange(int(.09 * SR)) / SR; POP = nz(st(np.sin(2 * np.pi * (260 * k + 25 * (1 - np.exp(-k * 45)))) * np.exp(-k * 48) * np.minimum(k / .0015, 1)))
SW, SC, LN, TP = noise(.28, 1800, 7000, .16, 7), noise(1.0, 500, 2600, .7, 8), noise(.8, 300, 1500, .55, 9), noise(.05, 900, 4200, .002, 10); LD = nz(ping(92, .22, 20) + .25 * noise(.22, 200, 900, .004, 12)); AL = nz(np.r_[ping(620, .11, 22), ping(465, .22, 16)])
LT = np.zeros((int(.7 * SR), 2))
for j in range(10): x = ping(1150 * 2 ** (j / 14), .12, 42); i = int(j * .045 * SR); LT[i:i + len(x)] += x * (.6 + .4 * j / 9)
LT = nz(LT); GL = nz(sum(ping(f, .7, 6) * a for f, a in ((3120, .5), (4170, .4), (5230, .3), (6310, .2))) * np.minimum(np.arange(int(.7 * SR)) / SR / .18, 1)[:, None]); RS = noise(1.15, 300, 5200, 1.1, 13); RS = RS * (np.linspace(0, 1, len(RS)) ** 2.2)[:, None]
K = dict(hit=lambda a, g: put(HIT, a, -13 + g), boom=lambda a, g: put(BOOM, a, -9 + g), whoosh=lambda a, g: put(WS, a + .06, -24 + g, wp), zoom=lambda a, g: put(WS, a + .34, -25 + g, wp), pop=lambda a, g: put(POP, a, -20 + g), pops=lambda a, g: [put(POP, a + j * .045, -27 + g) for j in range(9)],
         swipe=lambda a, g: put(SW, a, -30 + g), scan=lambda a, g: put(SC, a, -30 + g), line=lambda a, g: put(LN, a, -33 + g), tap=lambda a, g: put(TP, a, -18 + g), tick=lambda a, g: put(TP, a, -30 + g), count=lambda a, g: [put(TP, a + j * .055, -30 + g) for j in range(16)],
         lt=lambda a, g: put(LT, a, -29 + g), glint=lambda a, g: put(GL, a, -35 + g), land=lambda a, g: put(LD, a, -21 + g), alert=lambda a, g: put(AL, a, -28 + g), cut=lambda a, g: put(LD, a, -28 + g), key=lambda a, g: put(TP, a, -30 + g), tiles=lambda a, g: [put(TP, a + j * .03, -31 + g) for j in range(14)],
         flips=lambda a, g: [put(TP, a + j * .075, -29 + g) for j in range(13)], riser=lambda a, g: put(RS, a - 1.15, -23 + g))
for kind, at, gn in I["sfx"]:
    if kind not in K: sys.exit(f'unknown sound "{kind}". Use one of: {", ".join(sorted(K))}')
    K[kind](at, gn + c.get("sfx_gain", 0))
mix = st(v) + bed + fx
r = subprocess.run(["ffmpeg", "-hide_banner", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "ebur128", "-f", "null", "-"], input=mix.astype(np.float32).tobytes(), capture_output=True).stderr.decode(); L = float(r[r.rindex("I:") + 2:].split()[0])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "alimiter=limit=0.84:attack=3:release=60:level=false", "-c:a", "pcm_s24le", "mix.wav"], input=(mix * db(-15 - L)).astype(np.float32).tobytes(), check=True)
bp = lambda x: sosfilt(butter(4, [250, 4000], "band", fs=SR, output="sos"), x); rm = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9); A, B = bp(v), bp((bed + fx).mean(1)); print("mix.wav. Voice above music + effects, dB per line (aim for 10 or more):")
for p in T["pieces"]:
    q = [rm(A[int(w[1] * SR):int(w[3] * SR)]) - rm(B[int(w[1] * SR):int(w[3] * SR)]) for w in T["words"] if p["t0"] - .06 <= w[1] < p["t1"] and w[3] - w[1] > .05]
    if q: print(f'  {p["id"]}: {np.median(q):.0f}' + ("   ! too close, lower music gain or sfx_gain" if np.median(q) < 9 else ""))
