#!/usr/bin/env python3
"""SessionStart hook: tells Claude when to run the forgotten-skills skill.

- new / empty folder                    -> wait for the pitch, then PITCH mode
- project never analysed                -> full ANALYSIS
- last analysis older than 14 days      -> RETURN mode
- new resources since the last analysis -> mention them briefly
- otherwise                             -> stay silent
"""
import json, os, subprocess, sys, datetime
from pathlib import Path

H = Path.home().resolve()
D = H / ".claude" / "forgotten-skills"
HERE = Path(__file__).resolve().parent
RETURN_AFTER_DAYS = 14

try:
    data = json.load(sys.stdin)
except Exception:
    data = {}
cwd = Path(data.get("cwd") or os.getcwd()).resolve()

# Standing rule, every session: a pitch can come at any time, from any folder.
STANDING_RULE = ("[forgotten-skills] Whenever the user pitches or describes a NEW project in this session, "
         "run the forgotten-skills skill in PITCH mode before proposing any plan.")

# project-specific checks only inside the home folder, never at its root
if cwd == H or cwd == H / ".claude" or H not in cwd.parents:
    print(STANDING_RULE)
    sys.exit(0)

try:
    subprocess.run([sys.executable, str(HERE / "inventory.py"), "--if-stale"],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=50)
except Exception:
    pass

markers = ["README.md", ".git", "PLAN.md", "CLAUDE.md", "package.json", "requirements.txt",
             "pyproject.toml", "Cargo.toml", "go.mod"]
is_project = any((cwd / m).exists() for m in markers)
try:
    is_empty = not any(p for p in cwd.iterdir() if not p.name.startswith("."))
except Exception:
    is_empty = False


def read_json(p, d):
    try:
        return json.loads(p.read_text())
    except Exception:
        return d


projects = read_json(D / "projects.json", {})
ids = set(read_json(D / "index.json", {}).get("ids", []))
info = projects.get(str(cwd))
msg = None

if is_empty:
    msg = ("[forgotten-skills] New, empty project folder. As soon as the user describes (pitches) the project, "
           "run the forgotten-skills skill in PITCH mode before proposing a plan.")
elif is_project and not info:
    msg = ("[forgotten-skills] This project has never been analysed. After reading the README, run the "
           "forgotten-skills skill (ANALYSIS mode) and show the report to the user before starting work.")
elif is_project and info:
    age = (datetime.date.today() - datetime.date.fromisoformat(info["date"])).days
    new_ids = sorted(ids - set(info.get("ids", [])))
    if age > RETURN_AFTER_DAYS:
        msg = (f"[forgotten-skills] Returning to this project (last analysis {age} days ago). "
               "Run the forgotten-skills skill in RETURN mode and show the report to the user.")
    elif new_ids:
        names = ", ".join(i.split(":")[-1] for i in new_ids[:8])
        msg = (f"[forgotten-skills] {len(new_ids)} new resource(s) since this project was last analysed "
               f"({names}{'…' if len(new_ids) > 8 else ''}). Use the forgotten-skills skill to check whether "
               "any of them helps here, and mention it in one or two lines.")

print(STANDING_RULE)
if msg and not is_empty:
    print(msg)
