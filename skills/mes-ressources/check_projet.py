#!/usr/bin/env python3
"""SessionStart hook: tells Claude when to run the mes-ressources skill.

- new / empty folder                    -> wait for the pitch, then PITCH mode
- project never analysed                -> full ANALYSIS
- last analysis older than 14 days      -> RETURN mode
- new resources since the last analysis -> mention them briefly
- otherwise                             -> stay silent
"""
import json, os, subprocess, sys, datetime
from pathlib import Path

H = Path.home().resolve()
D = H / ".claude" / "mes-ressources"
HERE = Path(__file__).resolve().parent
RETOUR_JOURS = 14

try:
    data = json.load(sys.stdin)
except Exception:
    data = {}
cwd = Path(data.get("cwd") or os.getcwd()).resolve()

# Standing rule, every session: a pitch can come at any time, from any folder.
REGLE = ("[mes-ressources] Whenever the user pitches or describes a NEW project in this session, "
         "run the mes-ressources skill in PITCH mode before proposing any plan.")

# project-specific checks only inside the home folder, never at its root
if cwd == H or cwd == H / ".claude" or H not in cwd.parents:
    print(REGLE)
    sys.exit(0)

try:
    subprocess.run([sys.executable, str(HERE / "inventaire.py"), "--si-vieux"],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=50)
except Exception:
    pass

marqueurs = ["README.md", ".git", "PLAN.md", "CLAUDE.md", "package.json", "requirements.txt",
             "pyproject.toml", "Cargo.toml", "go.mod"]
est_projet = any((cwd / m).exists() for m in marqueurs)
try:
    vide = not any(p for p in cwd.iterdir() if not p.name.startswith("."))
except Exception:
    vide = False


def lire(p, d):
    try:
        return json.loads(p.read_text())
    except Exception:
        return d


projets = lire(D / "projets.json", {})
ids = set(lire(D / "index.json", {}).get("ids", []))
info = projets.get(str(cwd))
msg = None

if vide:
    msg = ("[mes-ressources] New, empty project folder. As soon as the user describes (pitches) the project, "
           "run the mes-ressources skill in PITCH mode before proposing a plan.")
elif est_projet and not info:
    msg = ("[mes-ressources] This project has never been analysed. After reading the README, run the "
           "mes-ressources skill (ANALYSIS mode) and show the report to the user before starting work.")
elif est_projet and info:
    age = (datetime.date.today() - datetime.date.fromisoformat(info["date"])).days
    nouveaux = sorted(ids - set(info.get("ids", [])))
    if age > RETOUR_JOURS:
        msg = (f"[mes-ressources] Returning to this project (last analysis {age} days ago). "
               "Run the mes-ressources skill in RETURN mode and show the report to the user.")
    elif nouveaux:
        noms = ", ".join(i.split(":")[-1] for i in nouveaux[:8])
        msg = (f"[mes-ressources] {len(nouveaux)} new resource(s) since this project was last analysed "
               f"({noms}{'…' if len(nouveaux) > 8 else ''}). Use the mes-ressources skill to check whether "
               "any of them helps here, and mention it in one or two lines.")

print(REGLE)
if msg and not vide:
    print(msg)
