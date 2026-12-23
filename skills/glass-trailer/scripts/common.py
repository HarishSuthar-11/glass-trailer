"""Shared helpers. Run every script from inside the project folder (the one with trailer.json)."""
import json, os, shutil, subprocess, sys
SR = 48000
def cfg():
    if not os.path.exists("trailer.json"): sys.exit("No trailer.json here. cd into the project folder first (python <skill>/scripts/new_project.py <folder> makes one).")
    return json.load(open("trailer.json", encoding="utf8"))
def need(*tools):
    miss = [t for t in tools if not shutil.which(t)]
    if miss: sys.exit("Missing: " + ", ".join(miss) + ". Run scripts/setup_check.py for how to install.")
def pcm(path, ss=0, dur=None, ch=1):
    import numpy as np
    c = ["ffmpeg", "-v", "error", "-ss", f"{ss:.6f}"] + (["-t", f"{dur:.6f}"] if dur else []) + ["-i", path, "-vn", "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"]
    r = subprocess.run(c, capture_output=True)
    if r.returncode: sys.exit(r.stderr.decode()[-600:])
    x = np.frombuffer(r.stdout, np.float32).copy()
    return x.reshape(-1, ch) if ch > 1 else x
def chrome():
    if os.environ.get("CHROME"): return os.environ["CHROME"]
    for p in ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", os.path.expandvars(r"%ProgramFiles%\Google\Chrome\Application\chrome.exe"),
              os.path.expandvars(r"%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe"), "/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser"]:
        if os.path.exists(p): return p
