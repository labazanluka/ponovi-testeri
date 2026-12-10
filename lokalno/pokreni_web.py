"""Local run of the web testers on this Windows laptop, with the Claude subscription it is signed in with.

    python lokalno/pokreni_web.py marta,dora,lana,toma [--model sonnet] [--url https://...]

Each persona gets its own clean clone of this repo (results never mix), its own browser port and
temp folder, and runs in parallel. Results stay on this laptop: D:/ponovi-testeri-rezultati/<time>/.
Chromium stands in for Safari (WEB_ENGINE=chromium): WebKit is not installed here.
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BIN = ROOT / "lokalno" / "bin"
BASH = shutil.which("bash") or r"C:\Program Files\Git\bin\bash.exe"

ap = argparse.ArgumentParser()
ap.add_argument("personas")
ap.add_argument("--model", default="sonnet")
ap.add_argument("--url", default="https://ponovi-px4s.onrender.com/")
ap.add_argument("--brief", default="briefs/ponovi.md")
ap.add_argument("--out", default="")
a = ap.parse_args()

rows = subprocess.run(
    [sys.executable, "scripts/matrix.py"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8",
    env=dict(os.environ, PLATFORM="web", PERSONAS=a.personas),
)
if rows.returncode:
    sys.exit(rows.stderr)
rows = json.loads(rows.stdout.strip().split("=", 1)[1])
out = Path(a.out or f"D:/ponovi-testeri-rezultati/{time.strftime('%Y-%m-%d_%H%M')}")
out.mkdir(parents=True, exist_ok=True)

procs = []
for i, r in enumerate(rows):
    work = out / r["persona"]
    if not work.exists():
        subprocess.run(["git", "clone", "-q", str(ROOT), str(work)], check=True)
    tmp = work / ".tmp"
    tmp.mkdir(exist_ok=True)
    env = dict(os.environ)
    for k in ("ANTHROPIC_API_KEY", "ANTHROPIC_BASE_URL", "ANTHROPIC_AUTH_TOKEN", "CLAUDE_CODE_OAUTH_TOKEN"):
        env.pop(k, None)
    env.update(
        PATH=f"{BIN}{os.pathsep}{env['PATH']}", PYTHONUTF8="1", WEB_ENGINE="chromium", MODEL=a.model,
        BRIEF=a.brief, WEB_URL=a.url, WEB_PORT=str(9400 + i), RUNNER_TEMP=str(tmp),
        PERSONA=r["persona"], DEVICE=r["device"].replace("Safari (WebKit)", "Chromium standing in for Safari"),
        WEB_DEVICE=r["emulate"], THEME=r["theme"], INCREASE_CONTRAST=r["increase_contrast"],
        REDUCE_MOTION=r["reduce_motion"], COLOR_FILTER=r["color_filter"], LOCALE=r["locale"], GEO=r["geo"],
    )
    log = open(work / "run.log", "w", encoding="utf-8")
    procs.append((r["persona"], subprocess.Popen([BASH, "scripts/web/run_agent.sh"], cwd=work, env=env,
                                                 stdout=log, stderr=subprocess.STDOUT), log))
    print(f"started {r['persona']} ({r['device']}) -> {work}", flush=True)
    time.sleep(5)

for name, p, log in procs:
    code = p.wait()
    log.close()
    print(f"finished {name}: exit {code}", flush=True)
print(f"results: {out}")
