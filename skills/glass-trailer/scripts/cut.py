"""python cut.py   cuts the voice from trailer.json -> voice.wav, tl.json, tl.js, and prints every word with its index and time.
Says where a cut edge is NOT in a quiet spot and suggests a better one."""
import json, os, sys
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(__file__)); from common import *
c = cfg(); need("ffmpeg"); G = 30; t = .10; tl = []; aud = []; ws = []; bad = 0
W = {k: json.load(open(f"words_{k}.json", encoding="utf8")) for k in c["speakers"]}; src = {k: s.get("audio") or s["video"] for k, s in c["speakers"].items()}
lv = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-7)
ids = [b["id"] for b in c["bites"]]; assert len(ids) == len(set(ids)), "every bite needs its own id"
for b in c["bites"]:
    s = b["spk"]; t = round(t * G) / G; t0 = t; subs = []; R = b["ranges"]
    for k, (a, e) in enumerate(R):
        pad = .35; y = pcm(src[s], max(0, a - pad), e - a + 2 * pad); o = int((a - max(0, a - pad)) * SR); n = int((e - a) * SR); x = y[o:o + n].copy(); peak = np.percentile(np.abs(x), 95); ref = 20 * np.log10(peak + 1e-7)
        for lab, p in (("start", o), ("end", o + n)):
            q = lv(y[max(0, p - 480):p + 480])
            if q > ref - 18:
                w0 = np.arange(max(480, p - int(.25 * SR)), min(len(y) - 480, p + int(.25 * SR)), 240); z = min(w0, key=lambda i: lv(y[i - 480:i + 480]) + abs(i - p) / SR * 12); bad += 1
                print(f'  ! bite "{b["id"]}" part {k + 1}: the {lab} at {(p - o) / SR + a:.3f} is inside sound. Quieter: {(z - o) / SR + a:.3f}  (listen: do not lose part of a word)')
        x *= 10 ** ((-20 - lv(x[np.abs(x) > peak * .1])) / 20); f = int(.012 * SR); x[:f] *= np.linspace(0, 1, f); f = int(.04 * SR); x[-f:] *= np.linspace(1, 0, f) ** 1.5
        aud.append((int(t * SR), x)); subs.append([t, t + len(x) / SR, a]); ws += [[w[0], round(t + w[1] - a, 3), s, round(t + w[2] - a, 3)] for w in W[s] if a - .05 <= w[1] < e - .05]
        t += len(x) / SR + ((b.get("join") or [])[k] if k < len(b.get("join") or []) else .10 if k < len(R) - 1 else 0)
    tl.append(dict(id=b["id"], spk=s, t0=t0, t1=t, subs=subs)); t += b.get("gap", .3)
D = round((t + c.get("tail", 4.0)) * G) / G; y = np.zeros(int(D * SR) + 10)
for i, x in aud: y[i:i + len(x)] += x[:len(y) - i]
sf.write("voice.wav", y, SR, subtype="FLOAT"); T = dict(dur=D, pieces=tl, words=ws); json.dump(T, open("tl.json", "w"), indent=1)
open("tl.js", "w", encoding="utf8").write("window.TL=" + json.dumps(T) + ";window.CFG=" + json.dumps(dict(palette=c["palette"], frame_fps=c.get("frame_fps", 24))) + ";")
for p in tl: print(f'\n{p["id"]} ({c["speakers"][p["spk"]]["name"]})  {p["t0"]:.2f} - {p["t1"]:.2f}\n  ' + "  ".join(f"{i}:{w[0]}@{w[1]:.2f}" for i, w in enumerate([w for w in ws if w[2] == p["spk"] and p["t0"] - .06 <= w[1] < p["t1"]])))
print(f"\nTrailer length {D:.1f} s. " + ("Fix the ! edges above, then run again." if bad else "All cut edges are in quiet spots."))
