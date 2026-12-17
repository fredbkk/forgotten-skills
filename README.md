<p align="center">
  <img src="assets/banner.svg" alt="forgotten-skills — You installed them. Then forgot them. Claude won't." width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Claude%20Code-plugin-f5a524?style=flat-square" alt="Claude Code plugin">
  <img src="https://img.shields.io/badge/runs-100%25%20locally-2ea44f?style=flat-square" alt="Runs 100% locally">
  <img src="https://img.shields.io/badge/setup-2%20commands-8957e5?style=flat-square" alt="Setup in 2 commands">
  <img src="https://img.shields.io/badge/license-MIT-blue?style=flat-square" alt="MIT license">
</p>

<p align="center">
  <a href="#-quick-start-3-minutes">Quick start</a> ·
  <a href="#-when-does-it-kick-in">When it runs</a> ·
  <a href="#-something-not-working">Troubleshooting</a> ·
  <a href="#-en-français">🇫🇷 En français</a>
</p>

---

## 😩 The problem

You clone a repo for a cool skill. You install a plugin someone posted on X. You add a marketplace "for later".
Three weeks later, deep in a project, **you've forgotten all of it.** The tools are there, on your disk — unused.

## ✨ What forgotten-skills does

At the right moment, **without you having to think about it**, Claude tells you which of *your own* skills and plugins would help the project in front of you:

<p align="center">
  <img src="assets/example-report.svg" alt="Example: Claude recommends frontend-design, stripe, seo-audit and security-review for a bakery website pitch" width="100%">
</p>

<p align="center">
  <img src="assets/how-it-works.svg" alt="How it works: 1. Inventory  2. Understand  3. Recommend" width="100%">
</p>

- 🔎 **Finds everything you own** — personal skills, plugins (even disabled ones), plugins sitting in your marketplaces, and **repos you cloned but never installed**.
- 🎯 **Max 5 recommendations**, each with a concrete reason taken from *your* project. No reason, no recommendation.
- 🛑 **Never installs or runs anything** without your OK.
- 🔒 **100% local.** Nothing leaves your computer.

---

## 🚀 Quick start (3 minutes)

> **You need:** [Claude Code](https://docs.claude.com/en/docs/claude-code) installed, and `python3` (already there on macOS and most Linux).
> Not sure? Open a terminal and type `python3 --version` — if you see a version number, you're good.

### Step 1 — Open Claude Code

In your terminal, type:

```
claude
```

### Step 2 — Add the plugin (copy-paste these two lines, one at a time)

```
/plugin marketplace add fredbkk/forgotten-skills
```
✅ You should see: **Successfully added marketplace: forgotten-skills**

```
/plugin install forgotten-skills@forgotten-skills
```
✅ You should see: **Successfully installed plugin: forgotten-skills**

> 💡 Prefer a normal terminal? The same two commands work there with `claude` in front:
> `claude plugin marketplace add fredbkk/forgotten-skills` then `claude plugin install forgotten-skills@forgotten-skills`

### Step 3 — Restart Claude Code

Type `/exit`, then `claude` again. **That's it — you're done.** 🎉

### Step 4 — Try it right now

Pick one:

| Try this | What happens |
|---|---|
| `cd` into one of your projects, then run `claude` | Claude reads the project and shows you which of your resources fit it |
| In Claude Code, type **`/forgotten-skills`** | Same analysis, on demand |
| Describe a new idea: *"New project: a website for a bakery with online orders"* | Claude analyses your pitch **before** proposing a plan |

The first report starts with a headline like:
**"You own 412 resources — 87 are sitting unused."** Most people are surprised. 😅

---

## ⏰ When does it kick in?

You don't have to remember anything. It runs by itself:

| Situation | What Claude does |
|---|---|
| 💡 You **pitch a new project** | Analyses the pitch **before** proposing a plan |
| 📂 You open an **empty folder** | Waits for your pitch, then analyses it |
| 🆕 You open a project **never analysed** | Full analysis at startup |
| 🔁 You **come back to an old project** (14+ days) | Fresh analysis, focused on what changed |
| 📦 You **installed or cloned something new** since | A one- or two-line heads-up if it fits this project |
| 😴 Anything else | Stays quiet — no nagging |

---

## ⚙️ Settings (optional)

**My cloned repos aren't found.** By default it looks in `~/Claude`, `~/GitHub`, `~/Developer`, `~/Projects`, `~/Code`, `~/code`, `~/src`, `~/repos`, `~/Documents`, `~/Downloads` and `~/Desktop`.
To add other folders, create the file `~/.claude/forgotten-skills/config.json`:

```json
{ "clone_roots": ["~/MyRepos", "/Volumes/Work/git"] }
```

**Where is my data?** Everything stays in `~/.claude/forgotten-skills/` on your computer:

| File | What it is |
|---|---|
| `catalogue.md` | Your full inventory, readable — rebuilt automatically every 24 h |
| `projets.json` | When each project was last analysed |
| History (end of `catalogue.md`) | What actually helped you, so recommendations get better over time |

---

## 🆘 Something not working?

<details>
<summary><b>Nothing happens when I start Claude Code</b></summary>

1. Did you restart Claude Code after installing? (`/exit` then `claude`)
2. Check the plugin is enabled: in Claude Code type `/plugin` and look for **forgotten-skills**.
3. It only reacts inside a folder that looks like a project (a `README.md`, a `.git` folder, a `package.json`…) or an empty folder. In your home folder it just waits for a pitch.
4. You can always run it by hand: **`/forgotten-skills`**.
</details>

<details>
<summary><b>"python3: command not found"</b></summary>

- **macOS:** run `xcode-select --install` in a terminal, accept, then restart Claude Code.
- **Linux (Debian/Ubuntu):** `sudo apt install python3`
- **Windows:** not tested yet — feedback welcome in the [issues](https://github.com/fredbkk/forgotten-skills/issues).
</details>

<details>
<summary><b>It recommends something I don't want</b></summary>

Just say no — nothing is ever installed or run without your OK. Tell Claude it wasn't useful: it's noted in the history, and that resource is ranked lower next time.
</details>

<details>
<summary><b>How do I update it?</b></summary>

```
claude plugin marketplace update forgotten-skills
claude plugin update forgotten-skills@forgotten-skills
```
Then restart Claude Code.
</details>

<details>
<summary><b>How do I pause or remove it?</b></summary>

- Pause: `claude plugin disable forgotten-skills@forgotten-skills` (re-enable with `enable`)
- Remove: `claude plugin uninstall forgotten-skills@forgotten-skills`
- Delete your local data too (optional): remove the folder `~/.claude/forgotten-skills/`
</details>

Still stuck? [Open an issue](https://github.com/fredbkk/forgotten-skills/issues) — describe what you typed and what you saw.

---

## 🇫🇷 En français

**Tu installes des skills et des plugins Claude Code… puis tu oublies de t'en servir ? forgotten-skills s'en souvient pour toi.**

Au bon moment, sans que tu aies à y penser, Claude te dit lesquels de **tes propres** skills, plugins et repos clonés serviraient au projet en cours. Il en propose 5 au maximum, chacun avec une raison concrète. Il n'installe et ne lance jamais rien sans ton accord, et tout reste sur ton ordinateur.

### Installation en 3 minutes

> **Il te faut :** Claude Code, et `python3`, déjà présent sur macOS et la plupart des Linux. Pour vérifier, tape `python3 --version` dans un terminal : si un numéro de version s'affiche, c'est bon.

1. **Ouvre Claude Code** : tape `claude` dans ton terminal.
2. **Ajoute le plugin.** Copie-colle ces deux lignes, l'une après l'autre :
   ```
   /plugin marketplace add fredbkk/forgotten-skills
   ```
   ✅ Tu dois voir : *Successfully added marketplace: forgotten-skills*
   ```
   /plugin install forgotten-skills@forgotten-skills
   ```
   ✅ Tu dois voir : *Successfully installed plugin: forgotten-skills*
3. **Redémarre Claude Code** : tape `/exit`, puis `claude`. **C'est fini.** 🎉
4. **Essaie tout de suite**, au choix :
   - va dans un de tes projets (`cd mon-projet`) et lance `claude` : Claude analyse le projet ;
   - tape **`/forgotten-skills`** ;
   - décris une nouvelle idée (*« Nouveau projet : un site pour une boulangerie avec commandes en ligne »*) : Claude analyse ton pitch **avant** de proposer un plan.

### Quand est-ce que ça se déclenche ?

| Situation | Ce que fait Claude |
|---|---|
| 💡 Tu **donnes le pitch d'un nouveau projet** | Il analyse le pitch avant de proposer un plan |
| 📂 Tu ouvres un **dossier vide** | Il attend ton pitch, puis l'analyse |
| 🆕 Tu ouvres un **projet jamais analysé** | Analyse complète au démarrage |
| 🔁 Tu **reviens sur un vieux projet** (plus de 14 jours) | Nouvelle analyse, centrée sur ce qui a changé |
| 📦 Tu as **installé ou cloné quelque chose de nouveau** | Il te le signale en une ou deux lignes si c'est utile ici |
| 😴 Sinon | Il ne dit rien |

### Ça ne marche pas ?

- **Rien ne se passe** : as-tu bien redémarré Claude Code ? Tape `/plugin` pour vérifier que *forgotten-skills* est activé. Tu peux toujours le lancer à la main avec `/forgotten-skills`.
- **« python3: command not found »** (Mac) : tape `xcode-select --install`, accepte, puis redémarre Claude Code.
- **Tes repos clonés ne sont pas trouvés** : ajoute leurs dossiers dans `~/.claude/forgotten-skills/config.json`, par exemple `{ "clone_roots": ["~/MesRepos"] }`.
- **Mettre à jour** : `claude plugin marketplace update forgotten-skills`, puis `claude plugin update forgotten-skills@forgotten-skills`.
- **Désinstaller** : `claude plugin uninstall forgotten-skills@forgotten-skills`.

Une question, un bug ? [Ouvre une issue](https://github.com/fredbkk/forgotten-skills/issues), en français ou en anglais.

---

<p align="center">
  Made in Lausanne 🇨🇭 by <a href="https://github.com/fredbkk">Fred Tenger</a> · MIT License<br>
  <sub>If it helped you rediscover a forgotten gem, a ⭐ helps others find it too.</sub>
</p>
