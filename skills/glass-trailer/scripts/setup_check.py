"""Checks that this computer has what the trailer tools need, and says how to install what is missing."""
import importlib, os, platform, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__)); from common import chrome
mac = platform.system() == "Darwin"; bad = 0
def row(ok, name, fix):
    global bad; bad += not ok; print(("OK      " if ok else "MISSING ") + name + ("" if ok else "\n        -> " + fix))
row(sys.version_info >= (3, 9), "Python 3.9+", "install from python.org")
for t, f in (("ffmpeg", "brew install ffmpeg" if mac else "winget install Gyan.FFmpeg   (Linux: sudo apt install ffmpeg)"), ("ffprobe", "comes with ffmpeg"), ("node", "brew install node" if mac else "winget install OpenJS.NodeJS   (Linux: sudo apt install nodejs npm)")): row(bool(shutil.which(t)), t, f)
for m, p in (("numpy", "numpy"), ("scipy", "scipy"), ("soundfile", "soundfile"), ("PIL", "pillow"), ("faster_whisper", "faster-whisper")):
    try: importlib.import_module(m); row(True, "python: " + p, "")
    except Exception: row(False, "python: " + p, f"{sys.executable} -m pip install {p}")
row(bool(chrome()), "Google Chrome", "install from google.com/chrome, or set the CHROME variable to its path")
here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
row(os.path.isdir(os.path.join(here, "node_modules", "puppeteer-core")), "node: puppeteer-core", f'npm install --prefix "{here}" puppeteer-core')
print("\nReady." if not bad else f"\n{bad} thing(s) to install, then run this again."); sys.exit(bool(bad))
