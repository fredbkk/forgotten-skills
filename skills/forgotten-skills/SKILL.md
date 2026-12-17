---
name: forgotten-skills
description: Recommends the skills, plugins and cloned repos the user already owns that would help the current project. Run it automatically when the user pitches a new project, opens a project never analysed, comes back to an old one, when a [forgotten-skills] message appears at session start, or when they ask "what tools do I have for this?".
---

# forgotten-skills — the skills & plugins you already own, at the right moment

People install GitHub repos to get skills and plugins, then forget what they have. This skill reminds them, project by project, without them having to remember.

**Always answer in the user's language.**

## The 3 modes

| Mode | When | What is analysed |
|---|---|---|
| **PITCH** | the user describes a new project (no code yet) | the pitch text |
| **ANALYSIS** | existing project never analysed | the project files |
| **RETURN** | last analysis older than 14 days, or new resources since | files + git history since the last analysis + what is new |

## Step 1 — Load the catalogue

```bash
python3 "<base directory of this skill>/inventory.py" --if-stale
```
(`inventory.py` sits next to this SKILL.md.) It rebuilds `~/.claude/forgotten-skills/catalogue.md` when it is older than 24 h. Sections, by status:
- **Active** — usable now.
- **Installed, disabled** — `/plugin enable …`.
- **Project-local** — a skill inside another project's `.claude/`; can be copied.
- **Cloned, not installed** — in a local repo; the "Enable" column gives the command.
- **Available, not installed** — in a known marketplace; `/plugin install …`.

Read the Active, Installed disabled, Project-local and Cloned sections in full. The **Available** section can be long: `grep -i` it with the project's keywords (stack, domain, task) instead of reading it all. Also count the skills already loaded in the current session.

## Step 2 — Project profile

- **PITCH**: extract product type, key features, likely stack, target users, hosting, monetisation.
- **ANALYSIS / RETURN**: read `README.md`, `PLAN.md`, `CLAUDE.md`, stack files (`package.json`, `requirements.txt`, `pyproject.toml`, `Dockerfile`, `.github/workflows/`), `git log --oneline -20`, `git status`. In RETURN mode focus on what changed since the date stored in `~/.claude/forgotten-skills/projects.json`.

Summarise in ≤ 5 lines: type, stack, phase, current task, visible gaps (no tests, no docs, secrets in clear, no CI, manual deploys…).

## Step 3 — Matching

- **At most 5 recommendations**, ranked by impact.
- Each one cites **concrete evidence** (a file, a commit, a gap, a sentence of the pitch). No evidence → no recommendation.
- Prefer Active > Installed disabled > Project-local / Cloned > Available.
- In PITCH mode cover the whole cycle: validating the idea → building → testing & security → shipping & marketing.
- Never list an unrelated resource just to show it exists.

Typical matches (only if present in the catalogue or session):
- validate a business idea → founder / brainstorming skills
- bug → debugging skills; new feature → planning, TDD skills
- before commit / merge → code review, verification skills
- code exposed to the web, API keys, scraping → security scan skills
- UI, landing page → frontend design / theme skills; video, animation → video / motion skills
- lead generation, SEO → lead-finder, outreach, SEO skills
- docs → documentation / co-authoring skills
- a task repeated by hand → skill-creator

## Step 4 — Report

Start with the inventory headline (counts by status from the catalogue header and sections): it is often a surprise to the user and the reason the tool exists.

```
🧰 You own <N> resources — <X> are sitting unused (<C> cloned but never installed, <D> installed but disabled).

📦 Useful resources for <project> (<PITCH|ANALYSIS|RETURN> mode)
1. <name> [Active|Disabled|Cloned|Available]
   why: <concrete evidence>
   → I suggest: <precise action>   (enable: `<command>` if needed)
…
🆕 New since last analysis: <list or "nothing">
```
Then ask which ones to use. Each question must stand on its own (what it is, your recommendation, what yes/no changes).

Rules:
- Never install, enable or run anything without the user's explicit OK.
- Try on one item before any batch.
- An accepted resource is used through the Skill tool or by following its SKILL.md.

## Step 5 — Keep track

1. Record the analysis (otherwise the hook will ask again):
   ```bash
   python3 "<folder of this skill>/inventory.py" --mark "$(pwd)"
   ```
   In PITCH mode, do it as soon as the project folder exists.
2. Add a `## Recommended resources` section to `PLAN.md` (or the README if there is no PLAN.md) with the resources kept.
3. After use, append a line to the History section of `~/.claude/forgotten-skills/catalogue.md`:
   `YYYY-MM-DD | project | resource | useful? (yes/no/meh) | note`
   Next time, rank resources marked "yes" higher and "no" lower.
