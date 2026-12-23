"""python logos.py openai claude googlegemini github ...   fetches real one-colour logos (simpleicons.org names) -> logos.js"""
import json, os, re, sys, urllib.request
L = json.loads(open("logos.js", encoding="utf8").read()[10:-1]) if os.path.exists("logos.js") else {}
for n in sys.argv[1:]:
    try:
        get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=20).read().decode()
        s = get(f"https://cdn.jsdelivr.net/npm/simple-icons@13/icons/{n}.svg"); L[n] = dict(d=re.search(r' d="([^"]+)"', s).group(1), c="#161616")
        try: L[n]["c"] = "#" + re.search(r'fill="#([0-9A-Fa-f]{6})"', get(f"https://cdn.simpleicons.org/{n}")).group(1)
        except Exception: pass
        print("ok", n, L[n]["c"])
    except Exception as e: print("NOT FOUND", n, "- check the name on simpleicons.org")
open("logos.js", "w", encoding="utf8").write("window.LG=" + json.dumps(L) + ";")
