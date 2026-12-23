"""ytch.py <ep> <work> : put the chapter times printed by export.py into epN/output/YOUTUBE.md"""
import sys, re, subprocess, os
ep, w = sys.argv[1:3]; out = subprocess.run([sys.executable, "export.py", w], env={**os.environ, "EP": os.path.abspath(ep), "WORK": w}, capture_output=True, text=True).stdout
ch = "\n".join(l for l in out.splitlines() if re.match(r"\d+:\d\d ", l)); p = f"{ep}/output/YOUTUBE.md"; s = open(p).read()
s = s.replace("@@CH@@", ch) if "@@CH@@" in s else re.sub(r"(▼ チャプター\n)(?:\d+:\d\d .*\n)+", lambda m: m[1] + ch + "\n", s); open(p, "w").write(s); print(ch)
