#!/usr/bin/env python3
"""Inventory of your Claude Code skills / plugins / cloned repos -> ~/.claude/forgotten-skills/catalogue.md

Usage:
  python3 inventory.py                 # rebuild the catalogue
  python3 inventory.py --if-stale      # rebuild only if older than 24 h
  python3 inventory.py --mark DIR   # record that DIR has been analysed

Extra folders to scan for cloned repos: ~/.claude/forgotten-skills/config.json
  {"clone_roots": ["~/Code", "/Volumes/Work/repos"]}
"""
import json, os, re, sys, datetime
from pathlib import Path

H = Path.home().resolve()
CL = H / ".claude"
OUT_DIR = CL / "forgotten-skills"
OLD_DIR = CL / "mes-ressources"  # name of the first version
if OLD_DIR.is_dir() and not OUT_DIR.exists():
    OLD_DIR.rename(OUT_DIR)
CATALOGUE = OUT_DIR / "catalogue.md"
INDEX = OUT_DIR / "index.json"
PROJECTS = OUT_DIR / "projects.json"
LEGACY_PROJECTS = OUT_DIR / "projets.json"  # file name of the first version
if LEGACY_PROJECTS.exists() and not PROJECTS.exists():
    LEGACY_PROJECTS.rename(PROJECTS)
CONFIG = OUT_DIR / "config.json"
DEFAULT_ROOTS = ["Claude", "GitHub", "Developer", "Projects", "Code", "code", "src", "repos",
                 "Documents", "Downloads", "Desktop"]
SKIP = {"node_modules", ".git", "venv", ".venv", "__pycache__", "Library", "dist", "build"}
HIDDEN_OK = {".claude", ".claude-plugin", ".agents", ".codex"}


def frontmatter(path):
    try:
        txt = path.read_text(errors="ignore")[:4000]
    except Exception:
        return {}
    m = re.match(r"^---\s*\n(.*?)\n---", txt, re.S)
    d = {}
    if not m:
        return d
    lines = m.group(1).splitlines()
    i = 0
    while i < len(lines):
        mm = re.match(r"^(name|description):\s*(.*)$", lines[i])
        if mm:
            key, val = mm.group(1), mm.group(2).strip()
            if val in (">", "|", ">-", "|-", ""):
                parts = []
                i += 1
                while i < len(lines) and (lines[i].startswith(" ") or not lines[i].strip()):
                    parts.append(lines[i].strip())
                    i += 1
                d[key] = " ".join(parts).strip().strip("\"'")
                continue
            d[key] = val.strip("\"'")
        i += 1
    return d


def short(s, n=150):
    s = " ".join((s or "").split()).replace("|", "/")
    return s if len(s) <= n else s[: n - 1] + "…"


def walk(root, maxdepth):
    root = Path(root)
    if not root.exists():
        return
    base = len(root.parts)
    for dp, dns, fns in os.walk(root):
        p = Path(dp)
        dns[:] = [d for d in dns if d not in SKIP and (not d.startswith(".") or d in HIDDEN_OK)]
        if len(p.parts) - base >= maxdepth:
            dns[:] = []
        yield p, fns


def load_json(p, default):
    try:
        return json.loads(Path(p).read_text())
    except Exception:
        return default


def git_root(p):
    for q in [p, *p.parents]:
        if (q / ".git").exists():
            return q
        if q == H:
            break
    return None


def plugin_skills(pdir):
    names = set()
    for p, fns in walk(pdir, 6):
        if "SKILL.md" in fns:
            names.add(frontmatter(p / "SKILL.md").get("name") or p.name)
    cmds = sorted(c.stem for c in (pdir / "commands").glob("*.md")) if (pdir / "commands").exists() else []
    return sorted(names), cmds


def build():
    settings = load_json(CL / "settings.json", {})
    enabled = {k for k, v in settings.get("enabledPlugins", {}).items() if v}
    installed = load_json(CL / "plugins" / "installed_plugins.json", {}).get("plugins", {})
    rows = []

    # 1. Installed plugins
    for key, entries in installed.items():
        if not entries:
            continue
        pdir = Path(entries[0].get("installPath", ""))
        pj = load_json(pdir / ".claude-plugin" / "plugin.json", {})
        skills, cmds = plugin_skills(pdir) if pdir.exists() else ([], [])
        rows.append(dict(id=f"plugin:{key}", name=key, type="plugin",
                         status="Active" if key in enabled else "Installed, disabled",
                         source=key.split("@")[-1], desc=pj.get("description", ""),
                         contents=", ".join(skills + [f"/{c}" for c in cmds]),
                         install="" if key in enabled else f"/plugin enable {key}"))

    # 2. Personal skills + skills synced from claude.ai
    for p, fns in walk(CL / "skills", 5):
        if "SKILL.md" in fns:
            f = frontmatter(p / "SKILL.md")
            name = f.get("name") or p.name
            src = "claude.ai (synced)" if "synced" in p.parts else "~/.claude/skills"
            rows.append(dict(id=f"skill:{name}", name=name, type="skill", status="Active",
                             source=src, desc=f.get("description", ""), contents="", install=""))
    for c in (CL / "commands").glob("*.md"):
        rows.append(dict(id=f"cmd:{c.stem}", name=f"/{c.stem}", type="commande", status="Active",
                         source="~/.claude/commands", desc=frontmatter(c).get("description", ""),
                         contents="", install=""))

    # 3. Known marketplaces: plugins available but not installed
    for mkt in sorted((CL / "plugins" / "marketplaces").glob("*")):
        seen = set()
        for p, fns in walk(mkt, 5):
            if p.name == ".claude-plugin" and "plugin.json" in fns:
                pdir = p.parent
                pj = load_json(p / "plugin.json", {})
                name = pj.get("name", pdir.name)
                key = f"{name}@{mkt.name}"
                seen.add(name)
                if key in installed:
                    continue
                skills, cmds = plugin_skills(pdir)
                rows.append(dict(id=f"plugin:{key}", name=key, type="plugin",
                                 status="Available, not installed", source=f"marketplace {mkt.name}",
                                 desc=pj.get("description", ""),
                                 contents=", ".join(skills + [f"/{c}" for c in cmds]),
                                 install=f"/plugin install {key}"))
        mj = load_json(mkt / ".claude-plugin" / "marketplace.json", {})
        for e in mj.get("plugins", []):
            name = e.get("name")
            key = f"{name}@{mkt.name}"
            if not name or name in seen or key in installed:
                continue
            rows.append(dict(id=f"plugin:{key}", name=key, type="plugin",
                             status="Available, not installed", source=f"marketplace {mkt.name}",
                             desc=e.get("description", ""), contents="",
                             install=f"/plugin install {key}"))

    # 4. Cloned repos that contain skills / plugins
    roots = [H / r for r in DEFAULT_ROOTS]
    roots += [Path(os.path.expanduser(r)) for r in load_json(CONFIG, {}).get("clone_roots", [])]
    for root in dict.fromkeys(roots):
        for p, fns in walk(root, 7):
            repo = git_root(p) or p
            if "SKILL.md" in fns:
                f = frontmatter(p / "SKILL.md")
                name = f.get("name") or p.name
                project_local = ".claude" in p.parts
                rows.append(dict(id=f"clone:{repo}:{name}", name=name, type="skill",
                                 status="Project-local" if project_local else "Cloned, not installed", source=str(repo).replace(str(H), "~"),
                                 desc=f.get("description", ""), contents="",
                                 install="" if project_local else f"ln -s '{p}' ~/.claude/skills/{name}"))
            if p.name == ".claude-plugin" and "plugin.json" in fns:
                pj = load_json(p / "plugin.json", {})
                rows.append(dict(id=f"clone-plugin:{p.parent}", name=pj.get("name", p.parent.name),
                                 type="plugin", status="Cloned, not installed",
                                 source=str(p.parent).replace(str(H), "~"),
                                 desc=pj.get("description", ""), contents="",
                                 install=f"/plugin marketplace add {p.parent}"))

    uniq = {}
    for r in rows:
        uniq.setdefault(r["id"], r)
    rows = list(uniq.values())
    write(rows)
    return rows


def write(rows):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    order = ["Active", "Installed, disabled", "Project-local", "Cloned, not installed", "Available, not installed"]
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    hist = ""
    if CATALOGUE.exists():
        old = CATALOGUE.read_text()
        if "## History" in old:
            hist = old[old.index("## History"):]
    out = [f"# My Claude resources\n\nGenerated {now} by inventory.py — {len(rows)} resources.\n"]
    for st in order:
        sel = sorted([r for r in rows if r["status"] == st], key=lambda r: (r["source"], r["name"].lower()))
        if not sel:
            continue
        out.append(f"\n## {st} ({len(sel)})\n\n| Name | Type | Source | What it does | Contents | Enable |\n|---|---|---|---|---|---|")
        for r in sel:
            out.append(f"| {r['name']} | {r['type']} | {short(r['source'], 60)} | {short(r['desc'])} | "
                       f"{short(r['contents'], 120)} | {('`' + r['install'] + '`') if r['install'] else ''} |")
    out.append("\n" + (hist or "## History\n\n<!-- YYYY-MM-DD | project | resource | useful? (yes/no/meh) | note -->\n"))
    CATALOGUE.write_text("\n".join(out))
    INDEX.write_text(json.dumps({"date": now, "ids": sorted(r["id"] for r in rows)}, indent=1))


def mark(folder):
    projects = load_json(PROJECTS, {})
    ids = load_json(INDEX, {}).get("ids", [])
    projects[str(Path(folder).resolve())] = {"date": datetime.date.today().isoformat(), "ids": ids}
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    PROJECTS.write_text(json.dumps(projects, indent=1))
    print(f"Analysis recorded for {folder}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--mark"]:
        mark(a[1] if len(a) > 1 else os.getcwd())
    elif a[:1] == ["--if-stale"] and CATALOGUE.exists() and \
            (datetime.datetime.now().timestamp() - CATALOGUE.stat().st_mtime) < 86400:
        pass
    else:
        rows = build()
        from collections import Counter
        c = Counter(r["status"] for r in rows)
        print(f"Catalogue: {CATALOGUE}  ({len(rows)} resources: " +
              ", ".join(f"{k} {v}" for k, v in c.items()) + ")")
