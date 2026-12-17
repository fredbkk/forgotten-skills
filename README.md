# mes-ressources

**Tu installes des skills et des plugins Claude Code… puis tu oublies de t'en servir ? Ce plugin s'en souvient pour toi.**
*You install Claude Code skills and plugins… then forget to use them? This plugin remembers for you.* → [English below](#english)

---

## Le problème

On clone un repo GitHub pour un skill, on installe un plugin vu sur X, on ajoute une marketplace… Trois semaines plus tard, en plein projet, on a oublié que tout ça existe. Les outils dorment sur le disque.

## Ce que fait mes-ressources

Au bon moment, **sans que tu aies à y penser**, Claude :

1. **fait l'inventaire** de tout ce que tu possèdes : skills perso, plugins (actifs ou désactivés), plugins disponibles dans tes marketplaces, et **repos clonés qui contiennent des skills jamais installés** ;
2. **analyse ton projet** : le pitch, ou bien le README, la stack et l'historique git ;
3. **te recommande au maximum 5 ressources**, chacune justifiée par un indice concret du projet, avec la commande pour l'activer si besoin ;
4. **ne lance rien sans ton accord**.

### Quand ça se déclenche

| Situation | Ce qui se passe |
|---|---|
| Tu donnes le **pitch d'un nouveau projet** | analyse du pitch **avant** que Claude propose un plan |
| Tu ouvres un **dossier vide** | Claude attend ton pitch, puis lance l'analyse |
| Tu ouvres un **projet jamais analysé** | analyse complète au démarrage |
| Tu **reviens sur un vieux projet** (plus de 14 jours) | analyse centrée sur ce qui a changé |
| Tu as **installé ou cloné quelque chose de nouveau** depuis | Claude te signale si ça sert ici |
| Sinon | silence, pas de rappels inutiles |

Tu peux aussi le lancer à la main : `/mes-ressources` ou `/mes-ressources pitch : une app qui…`

## Installation

Dans Claude Code :

```
/plugin marketplace add fredbkk/mes-ressources
/plugin install mes-ressources@mes-ressources
```

Puis redémarre Claude Code. Il faut `python3` (déjà présent sur macOS et la plupart des Linux).

### Dossiers analysés

Par défaut, les repos clonés sont cherchés dans `~/Claude`, `~/GitHub`, `~/Developer`, `~/Projects`, `~/Code`, `~/src`, `~/repos`, `~/Documents`, `~/Downloads` et `~/Desktop`.
Pour en ajouter, crée `~/.claude/mes-ressources/config.json` :

```json
{ "clone_roots": ["~/MesRepos", "/Volumes/Travail/git"] }
```

### Fichiers créés

Tout reste en local, dans `~/.claude/mes-ressources/` :
- `catalogue.md` : ton inventaire lisible, refait automatiquement toutes les 24 h ;
- `projets.json` : la date de la dernière analyse de chaque projet ;
- une section *History* dans le catalogue : ce qui t'a vraiment servi, pour mieux recommander la fois suivante.

Rien n'est envoyé ailleurs.

---

## English

### The problem
You clone a repo for a skill, install a plugin you saw on X, add a marketplace… three weeks later, mid-project, you've forgotten they exist.

### What it does
At the right moment, automatically, Claude:
1. **inventories** everything you own: personal skills, plugins (active or disabled), plugins available in your marketplaces, and **cloned repos containing skills you never installed**;
2. **analyses your project**: the pitch, or the README, stack and git history;
3. **recommends at most 5 resources**, each backed by concrete evidence from the project, with the command to enable it;
4. **never runs anything without your OK**.

It triggers when you **pitch a new project**, open an **empty folder**, open a **project never analysed**, **come back to an old project** (more than 14 days), or when **new resources** appeared since the last analysis. Otherwise it stays quiet. Manual run: `/mes-ressources`.

### Install
```
/plugin marketplace add fredbkk/mes-ressources
/plugin install mes-ressources@mes-ressources
```
Restart Claude Code. Requires `python3`. Extra folders to scan: `~/.claude/mes-ressources/config.json` → `{"clone_roots": ["~/MyRepos"]}`.

Everything stays local in `~/.claude/mes-ressources/`.

---

Licence MIT — Fred Tenger · [github.com/fredbkk](https://github.com/fredbkk)
