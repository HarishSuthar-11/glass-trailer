"""python words.py            word-by-word transcript of every speaker -> words_<speaker>.json and transcript.txt
Uses faster-whisper on this computer. --model small.en | medium.en | large-v3 (any language: drop the .en)"""
import argparse, json, os, sys
sys.path.insert(0, os.path.dirname(__file__)); from common import *
a = argparse.ArgumentParser(); a.add_argument("--model", default="small.en"); a = a.parse_args(); c = cfg(); need("ffmpeg")
from faster_whisper import WhisperModel
m = WhisperModel(a.model, compute_type="int8"); rows = []
for k, s in c["speakers"].items():
    if os.path.exists(f"words_{k}.json"): W = json.load(open(f"words_{k}.json", encoding="utf8")); print("kept", f"words_{k}.json")
    else:
        W = [[w.word.strip(), round(w.start, 3), round(w.end, 3)] for g in m.transcribe(s.get("audio") or s["video"], word_timestamps=True, vad_filter=True)[0] for w in g.words]
        json.dump(W, open(f"words_{k}.json", "w", encoding="utf8"), ensure_ascii=False); print("wrote", f"words_{k}.json", len(W), "words")
    line = []
    for i, w in enumerate(W):
        line.append(w)
        if w[0][-1:] in ".?!" or i == len(W) - 1 or W[i + 1][1] - w[2] > .8: rows.append((line[0][1], line[-1][2], s["name"], " ".join(x[0] for x in line))); line = []
rows.sort(); open("transcript.txt", "w", encoding="utf8").write("\n".join(f"[{r[0]:8.2f} - {r[1]:8.2f}] {r[2]}: {r[3]}" for r in rows)); print("wrote transcript.txt - read ALL of it before choosing lines")
