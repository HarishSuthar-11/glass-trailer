"""python new_project.py <folder>  -> makes a project folder with a starter trailer.json and scenes.js"""
import json, os, shutil, sys
if len(sys.argv) < 2: sys.exit(__doc__)
d = sys.argv[1]; here = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.makedirs(d, exist_ok=True)
for f in ("raw", "img"): os.makedirs(os.path.join(d, f), exist_ok=True)
for f in ("trailer.json", "scenes.js"):
    t = os.path.join(d, f)
    if os.path.exists(t): print("kept", t)
    else: shutil.copy(os.path.join(here, "examples", f), t); print("made", t)
