<div align="center">

# pedro-plugins

### Claude Code that remembers, plans, and shows its work.

Sessions that survive `/clear`. Plans you approve before a line is written. Reviews that stop on severity, not on fatigue.<br>
And walls of terminal text turned into pages you can actually read.

**English** · [Português](README.pt-BR.md)

[![GitHub stars](https://img.shields.io/github/stars/pedroberaldo87/pedro-plugins?style=for-the-badge&logo=github)](https://github.com/pedroberaldo87/pedro-plugins/stargazers)
[![portability](https://img.shields.io/github/actions/workflow/status/pedroberaldo87/pedro-plugins/portability.yml?branch=main&style=for-the-badge&label=CI%20macOS%20%C2%B7%20Linux%20%C2%B7%20Windows)](https://github.com/pedroberaldo87/pedro-plugins/actions/workflows/portability.yml)
![Runs on Claude Code](https://img.shields.io/badge/runs%20on-Claude%20Code-blueviolet?style=for-the-badge)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow.svg?style=for-the-badge)](LICENSE)

[Start here](#start-here) · [Showcase](#showcase) · [Installation](#installation) · [All plugins](#usage-the-plugins) · [How it works](#how-it-works)

**If a plugin here saves you time, a star on this repository helps other people find it.**

</div>

![pedro-plugins cover: a walnut workbench seen from above with a paper card reading pedro-plugins, Plugins for Claude Code, and four brass tools tagged plan, review, ship and inspect, the stamp beside an APPROVED imprint](assets/cover.jpg)

**26 plugins · Markdown + Shell + Python · no build step, no package manager.**

The 26 plugins add up to **38 skills** — 20 ship exactly one, `visual`, `2op` and `project-skills` ship more than one, and `graphify-guard`, `vision` and `dual-git` ship none.

A monorepo: each subdirectory of `plugins/` is an independent plugin, distributed through the `.claude-plugin/marketplace.json` catalog.

## Start here

Add the marketplace once, then pick a starting point:

```console
$ claude plugin marketplace add pedroberaldo87/pedro-plugins
```

**Stop losing the thread when the context fills up or you `/clear`**

```console
$ claude plugin install handoff@pedro-plugins
$ claude plugin install context-guard@pedro-plugins
```

`/handoff` saves the session; in a fresh session, `/handoff` picks it back up. `context-guard` tells you when it is time.

**Read plans and diagnoses as a page instead of a wall of text**

```console
$ claude plugin install visual@pedro-plugins
```

`/visual` on anything long; plans open on their own when you leave plan mode.

**Take a project from idea to reviewed code, with written agreements**

```console
$ claude plugin install project-skills@pedro-plugins
```

`/start` to conceive, `/plan` to plan, `/sprint` to execute, `/qa-loop` to review.

Everything else is in [All plugins](#usage-the-plugins). Commands, trigger phrases and skill text are in Portuguese; this README is not.

## Showcase

<table>
<tr>
<td width="50%" valign="top">
<p align="center">
<img src="docs/screenshots/visual-plan.png" alt="A plan rendered by visual as a dark page: three phases of a sample recipe app, finished steps each showing the command and result that proved them, one step in progress and the rest open" width="100%">
</p>
<h3><code>visual</code> · plans as pages</h3>
<p>A plan becomes a page you can read, and a step only turns green with proof.</p>
<ul><li>Every tick carries the evidence that closed it</li><li>Opens on its own when you leave plan mode</li></ul>
<p><kbd>Visual</kbd> <kbd>Hook</kbd></p>
</td>
<td width="50%" valign="top">
<p align="center">
<img src="docs/screenshots/andamento.png" alt="The /andamento command printing the same plan as a tree in the terminal: phases with counts, steps marked done, in progress or open" width="100%">
</p>
<h3><code>/andamento</code> · where the plan stands</h3>
<p>The same plan, as a tree, right in the terminal.</p>
<ul><li>Survives <code>/clear</code> and the handoff</li><li>Reads from disk, asks nobody anything</li></ul>
<p><kbd>CLI</kbd></p>
</td>
</tr>
</table>

<table>
<tr>
<td width="50%" valign="top">
<p align="center">
<img src="docs/screenshots/archify.png" alt="An archify architecture diagram of a sample recipe app: browser, web app, API, auth, Postgres, search index, job queue, image worker and photo store, with labelled arrows inside a cloud region" width="100%">
</p>
<h3><code>archify</code> · diagrams you can explore</h3>
<p>Architecture, flow and sequence diagrams as one HTML file.</p>
<ul><li>Guided views, route preview, search and focus</li><li>Export to PNG, SVG or WebM</li></ul>
<p><kbd>Visual</kbd> <kbd>Third-party</kbd></p>
</td>
<td width="50%" valign="top">
<p align="center">
<img src="docs/screenshots/slides.png" alt="A slide from a deck made by slides: the title Search got fast and a large metric going from 820ms to 90ms" width="100%">
</p>
<h3><code>slides</code> · outline to deck</h3>
<p>A markdown outline becomes a single-file keynote-grade deck.</p>
<ul><li>Never invents a sentence that is not in your outline</li><li>Themes, large type, arrow-key navigation</li></ul>
<p><kbd>Visual</kbd></p>
</td>
</tr>
</table>

<table>
<tr>
<td width="50%" valign="top">
<p align="center">
<img src="docs/screenshots/sec.png" alt="The sec report on a sample project: one malicious GitHub Action to remove now, four packages with known flaws to update, each with the fix and the advisory ids, and a checkbox per item" width="100%">
</p>
<h3><code>sec</code> · supply-chain check</h3>
<p>Your lockfiles, actions and MCP servers against public vulnerability databases.</p>
<ul><li>Poisoned, known flaw, open door and outdated, kept apart</li><li>A source that did not answer says NOT VERIFIED, never green</li></ul>
<p><kbd>Visual</kbd> <kbd>Network</kbd></p>
</td>
<td width="50%" valign="top">
<p align="center">
<img src="docs/screenshots/branches.png" alt="The branches report on a sample repository: three branches safe to delete because their content is already in main, two of them invisible to git branch --merged, and three with commits that exist only there" width="100%">
</p>
<h3><code>branches</code> · what can go</h3>
<p>Which branches are safe to delete, judged by content, not by commit id.</p>
<ul><li>Catches squash and rebase merges that <code>git branch --merged</code> misses</li><li>Tags a rescue point before deleting anything</li></ul>
<p><kbd>Visual</kbd> <kbd>Hook</kbd></p>
</td>
</tr>
</table>

## About

| pedro-plugins does | pedro-plugins does not |
|:---|:---|
| Let you install one plugin at a time; each one stands on its own | Need a build step, a package manager or a server of its own |
| Enforce its rules with hooks and programs that refuse, not only with prose that asks | Translate the skills: commands, trigger phrases and skill text are in Portuguese |
| Run on macOS, Linux and Windows, with CI on all three | Send anything anywhere on its own: only `sec` (public vulnerability databases) and `vision` (the server you point it at) call out, plus the `git` and `gh` commands you ask for, `fallow` (downloads the `fallow` tool from the npm registry when you run it), `slides` (the deck loads its icons and fonts from a CDN when you open it), and `bootstrap`, which runs `git fetch` on the marketplace at every session start (and, if you keep a source clone of this repository, `git pull` and, when the plugin list changed, `git push` on it) |
| Keep its state outside the plugin folder (`~/.claude/`, or the temp folder, per session) | Touch your global `~/.claude/CLAUDE.md`, except through `/bootstrap:setup`, which keeps a dated backup |

---

## Contents

- [Features](#features)
- [Installation](#installation)
  - [Install only what you want](#install-only-what-you-want)
  - [Restore the whole setup (new machine)](#restore-the-whole-setup-new-machine)
  - [External dependencies](#external-dependencies)
  - [Check the state](#check-the-state)
- [Configuration](#configuration)
- [Usage: the plugins](#usage-the-plugins)
  - [project-skills — a project's whole lifecycle](#project-skills--a-projects-whole-lifecycle)
  - [Session and continuity](#session-and-continuity)
  - [Planning and review](#planning-and-review)
  - [Documentation and knowledge](#documentation-and-knowledge)
  - [Dev, deploy and cleanup](#dev-deploy-and-cleanup)
  - [Visual presentation](#visual-presentation)
  - [Machine setup](#machine-setup)
- [How it works](#how-it-works)
  - [Automatic hooks](#automatic-hooks)
  - [Anatomy of a plugin](#anatomy-of-a-plugin)
  - [Code shared between plugins](#code-shared-between-plugins)
- [Development](#development)
  - [Tests and checks](#tests-and-checks)
  - [Publishing a change](#publishing-a-change)
- [Project documentation](#project-documentation)
- [Security](#security)
- [Contributing](#contributing)
- [License](#license)

---

## Features

- **Pick and choose:** every plugin is independent; install only the ones you want.
- **Project lifecycle (`project-skills`):** concept, plan, autonomous execution, severity-based review and documentation.
- **Session continuity:** `handoff`, `context-guard` and `intent-guard` keep what matters across sessions.
- **Review and second opinions:** `grill-me`, `2op`, `gauntlet`, `improve-workflow`, `vistoria` (*inspection*).
- **Development hygiene:** `ship`, `pr-externo` (*external PR*), `branches`, `lixeiro` (*the garbage collector*), `fallow`, `guardrails`, `sec` (supply chain) and `dual-git` (private repository for internal docs).
- **Visual output:** `visual`, `archify` and `slides` produce interactive HTML, diagrams and slide decks.
- **New machine in one command:** `bootstrap` installs marketplaces and plugins and applies the versioned global configuration.
- **No build step:** Markdown, Bash and standard-library Python (the `visual` daemon uses Node).

---

## Installation

You need [Claude Code](https://code.claude.com/docs/en/overview) and Python 3 on your PATH. The commands below use the `claude` CLI; inside a session the equivalents are `/plugin marketplace add …` and `/plugin install …`.

### Install only what you want

```bash
# 1. Add the marketplace (once per machine)
claude plugin marketplace add pedroberaldo87/pedro-plugins

# 2. Install the plugins you want
claude plugin install visual@pedro-plugins
claude plugin install project-skills@pedro-plugins
claude plugin install handoff@pedro-plugins
# ...
```

> ⚠️ **`qa-loop`, `project-doc` and `sovai` are no longer plugins** — they became skills of
> `project-skills` in the 2026-08-09 merge. Installing them by those names fails; what you
> want is `project-skills@pedro-plugins`, and the commands (`/qa-loop`, `/doc`, `/sprint`)
> are unchanged once it is installed.

### Restore the whole setup (new machine)

```bash
# 1. Marketplace + bootstrap
claude plugin marketplace add pedroberaldo87/pedro-plugins
claude plugin install bootstrap@pedro-plugins
```

```text
# 2. Inside a Claude Code session: installs the marketplaces + plugins from the manifest
#    AND applies the global config (env vars, permissions, flags, global CLAUDE.md,
#    output style, statusLine)
/bootstrap:setup
```

Expected result on a blank machine: **every plugin in the manifest enabled, except the ones disabled by default**
(`graphify-guard`), plus the third-party marketplaces listed in the manifest. The enabled + disabled
pair comes from `python3 -c "import json;ps=[p for m in json.load(open('plugins/bootstrap/config/manifest.json'))['marketplaces'] if m['name']=='pedro-plugins' for p in m['plugins']];e=sum(bool(p.get('enabled')) for p in ps);print(e,'+',len(ps)-e)"`.

> ⚠️ **If you see `sync incompleto: N operações falharam` ("incomplete sync: N operations failed"), run `/bootstrap:setup` again.**
> Measured on a clean install: the first run left one third-party marketplace behind and the
> second one installed it. The script is convergent on purpose (re-running is safe and never
> touches a marketplace the manifest does not declare). The session-start sync no longer
> finishes the job: it only lists what is still missing, and `/bootstrap:setup` installs it
> after you confirm the list.
> (The script's messages are in Portuguese.)

> `bootstrap` replaces the old `bootstrap-third-party`.

**Know what it overwrites before you run it.** Step 2 copies the versioned global
`CLAUDE.md` over `~/.claude/CLAUDE.md` (with a dated backup next to it) and sets
`outputStyle` to `Clean Style`. If you already have global instructions of your own, run
the checker first — it shows what exists on only one side, without prescribing a direction:

```bash
python3 "$(ls -d ~/.claude/plugins/cache/pedro-plugins/bootstrap/*/ | tail -1)lib/conformance.py"
```

The copy goes **one way, repo → machine**: a rule you write directly in your
`~/.claude/CLAUDE.md` disappears on the next `/bootstrap:setup`. For it to survive, it has to
go into `plugins/bootstrap/config/CLAUDE-global.md`.

### External dependencies

One plugin depends on a binary that the marketplace does **not** install:

| Plugin | Needs | Install |
|---|---|---|
| `graphify-guard` | `graphify` | `uv tool install graphifyy` (or `pipx install graphifyy`) |
| 35 hooks — `grep -rl '\bjq\b' plugins/*/hooks/*.sh \| grep -v -e /test_ $(ls _shared/*.sh \| sed -E 's#.*/#-e /#') \| wc -l` | `jq` (**optional**) | Nothing to do: the 33 hooks that make a decision — `grep -rlE '(jq\|hj_campo\|hj_eh_falso)[^#]*(tool_input\.command\|session_id\|stop_hook_active)' plugins/*/hooks/*.sh \| grep -v -e /test_ $(ls _shared/*.sh \| sed -E 's#.*/#-e /#') \| wc -l` — read the payload with `python3` when `jq` is missing, and without both they warn instead of exiting silently. For formatted output: `brew install jq` (macOS) · `choco install jq` (Windows) |
| guards | Python 3 | Ships with macOS · Windows: install the real one (the Microsoft Store stub does not run) |

**Installing does not need `jq`.** `/bootstrap:setup` runs entirely on Python — the reads and
the config merge live in `plugins/bootstrap/lib/cfgjson.py`, and the test next to it compares
each output with the real `jq` so the two cannot drift apart. The only place that still uses
`jq` is `snapshot.sh`, and it only runs on a machine that **cloned** the repository (it writes
the machine's state back into the manifest); installing through the marketplace never touches it.

**Windows:** install Python from the official site, not from the Microsoft Store. The system
ships a fake `python3` that prints an ad instead of running, which is why the marketplace
tests whether Python **executes**, rather than only whether it exists on the path.

Without `graphify`, the guard looks for a `graphify-out/graph.json` that nothing creates — it
stays installed, silent and protecting nothing. The checker reports this in the `dependencia`
area, and only when the plugin that needs it is enabled. If you do not use a graph, the way out
is to disable `graphify-guard` in the manifest, not to install the binary.

### Check the state

```bash
claude plugin list                            # installed plugins
claude plugin marketplace list                # known marketplaces
claude plugin details <name>@pedro-plugins    # canonical diagnostic (shows Hooks (N))
```

---

## Configuration

Everything is optional; the defaults work. These are the variables and files the code actually reads:

| Variable / file | Used by | Default | What it does |
|---|---|---|---|
| `PEDRO_PLUGINS_REPO` | `bootstrap` | `$HOME/pedro-plugins` | Where the local clone of the repository lives. With a clone, `bootstrap` can also run `snapshot` (machine → manifest); without one, only `apply` (manifest → machine). |
| `CLAUDE_STATUSLINE_FORWARD` | `context-guard`, `bootstrap` | set by `bootstrap` | The statusLine command `context-guard` forwards the JSON it receives to. Works with any statusLine you already have. |
| `CLAUDE_CONTEXT_THRESHOLD` | `context-guard` | `85` (also written by `bootstrap`) | Percentage of the context window at which the guard interrupts and suggests `/handoff`. |
| `CLAUDE_CONTEXT_TOKENS` | `context-guard` | `850000` | The same cut-off, in tokens. Whichever is hit first triggers. |
| `QWEN_BASE`, `QWEN_MODEL` | `vision` | none | Address and model of the vision server (OpenAI-compatible API). |
| `QWEN_TIMEOUT` | `vision` | `180` | Maximum wait in seconds (a cold model is slow to answer). |
| `~/.claude/vision.json` | `vision` | absent | Alternative to the variables: `{"base": "...", "model": "..."}`. |

---

## Usage: the plugins

Plugins marked **⚙️** register hooks that run **on their own** (no slash command) — see [Automatic hooks](#automatic-hooks). The rest are invoked on demand through a slash command / skill.

What ships **disabled by default** in the `bootstrap` recipe, for you to enable if you want:
`graphify-guard` (it needs an external binary, see above).
Enable: `claude plugin enable <name>@pedro-plugins`.

In `lixeiro` the skill is called `/faxina` (*the cleanup*). The plugins with no skill:
`graphify-guard` only has hooks, `vision` only has the `see_image` tool and `dual-git` only has commands (`devgit`, `devgit-trava`, `devgit-iniciar`, `devgit-voltar`) and a session-start notice. `project-skills` ships the largest set, so it gets its own section right below.

Command names, trigger phrases and skill text are in Portuguese (the author's language); the descriptions here are translated.

### project-skills — a project's whole lifecycle

A single plugin with **a whole set of skills** (`ls -d plugins/project-skills/skills/*/SKILL.md | wc -l`), covering a project's life from the first agreement
to the review of what was written. They talk to each other by plugin name, never by a path to
the neighbour's folder, and they all judge against the project's law and agreements — read
from `.claude/docs/` on the spot, never copied into the skill.

It absorbed `project-doc`, `qa-loop` and `sovai` in the 2026-08-09 merge; the commands did
not change.

**Conceive**

| Command | What it does |
|---|---|
| `/start` | Runs the concept phase in six agreement stages — quality goals, architecture, interface, journeys, how the system works, and the feature list —, each in its own document, re-presented until you approve it, with the approval recorded. It is an **interview, not mining**: it asks and records your answer, never invents content. Also triggers on "vamos conceber" ("let's conceive"). |
| `/pesquisa-referencias` | Builds up reference material when a `/start` stage stalls for lack of it — many agents reading open projects and paid products in parallel. The **cost is declared before** any reading (how many agents, how long, how many sources) and nothing starts without your OK. It stops at a cap on agents, sources or time, or when new sources stop adding anything new. |
| `/design-md` | Authors `DESIGN.md` — Google's open format for describing a design system (values in YAML + sections in markdown). It validates for real with the official tool via `npx`, and falls back to a manual check against the specification when `npx` is not available. Exports the values to Tailwind/DTCG. |

**Plan and execute**

| Command | What it does |
|---|---|
| `/plan` | Turns the approved spec into a checkable plan. **Before creating any new plan, it prints the ones still open** in the project. The word "plano" ("plan") on its own, with no other context, already counts as the invocation — precisely so that list shows up before you start yet another one. |
| `/sprint` | Executes a plan from start to finish **with no pauses, checkpoints or questions**, deciding what it has to and noting each decision for the final report. The engine is deterministic (decompose → execute → review) and a hook enforces that: while the mission is armed, a loose sub-agent launch is denied and sent back. The gate **gives up after 3 denials** and records that it did, because a long mission with the owner away cannot die standing still. Also triggers on "sova", "não me consulte" ("don't ask me"). |
| `/reentrada` | For when `/sprint` died overnight and you are back in the morning: it reads the outcome of the last run from the ledger, classifies it (carry on in the engine, fix and relaunch, or wait for the owner) and **re-arms the loop from where it stopped**, instead of starting from zero. Also triggers on "retoma o sprint" ("resume the sprint"). |
| `/monitorar` | Prints the progress **right now** of every mission that is up — clock, what is running, how long it has been silent, scoreboard of the last round. It reads everything from disk and asks nobody anything. For when you come back to the terminal and the status bar is not telling the story. Also triggers on "tem coisa rodando aí?" ("is anything running?"). |
| `/qa-loop` | Reviews code in a loop that **closes on SEVERITY, not on spend**: it ends when a full round finds nothing above the severity floor, confirmed by an independent re-sweep — never by round count, tokens or time. It anchors on the plan: each finding is classified as an implementation error, a deviation from the plan, or a flaw in the plan itself — and only the first becomes a fix. Each fix goes through the whole test suite before the next one, and at the end an absolute gate requires lint, types, unit and integration all green across the repository. Also triggers on "revisa isso" ("review this"), "tá 100%?" ("is it 100%?"). |
| `/completude` | Measures whether the work **closes**, and returns what is missing **named item by item** — never a percentage. Two sides in the same measurement: the whole chain (feature → requirement → task → proof of the tick) and the articles of the project's law that no task represents. A program counts, not the eye, and a document the measurement did not find does not turn green. Also triggers on "o que falta pra fechar" ("what's left to close"). |

**Document**

| Command | What it does |
|---|---|
| `/doc` | The full round: mines **all** the project's evidence (files, handoffs, memory, knowledge graph, git history, transcripts) into a versioned journal that only grows, and projects it into a `CLAUDE.md` index + one `.claude/docs/*.md` per subject. A cleaner strips secrets from the text before git; where the value goes is your call (a secrets manager, discard, or a local file), never the cloud. Also triggers on "documenta o projeto" ("document the project"). |
| `/doc-touch` | The frequent companion of `/doc`: looks at what your diff touched, works out which documents that affects and **re-projects only those**, without mining everything again. Also triggers on "atualiza a doc do que eu mexi" ("update the docs for what I changed"). |
| `/doc-load` | Says what counts as the **ruler** today and why: the law (constitution, quality goals, constraints), what was agreed with you (blueprint, features, journeys, design) and the mined map — each with the text's stamp and the reason it counts or not. It runs at the start of every stage that specifies, plans, implements, tests or reviews. Also triggers on "qual é a régua deste projeto" ("what's this project's ruler"). |
| `/project-skills` | The index of the family itself: reads the skills from disk and points to the right one for what you want to do. Also triggers on "que skill de projeto eu uso aqui" ("which project skill do I use here"). |

### Session and continuity

| Plugin | Trigger | What it does |
|---|---|---|
| `handoff` ⚙️ | `/handoff` · override `/handoff salvar\|retomar` | Session continuity in one command: it detects the state and routes — full context → saves a transfer document; freshly cleared session → resumes where it left off. Workspace-aware: the handoff belongs to the project the session touched (it resolves the `.git` boundary) and works in a single project, a monorepo (`HANDOFF-<module>.md`) or an umbrella folder. |
| `context-guard` ⚙️ | automatic (PostToolUse) · setup `/context-guard:setup` | Automatically interrupts the workflow when the context window passes a configurable threshold (default 85%) and suggests `/handoff`. statusLine-agnostic — forwards to any existing command through `CLAUDE_STATUSLINE_FORWARD`. **Use together with `handoff`.** |
| `intent-guard` ⚙️ | automatic (UserPromptSubmit + Stop + PreToolUse) | An append-only notebook of the user's requests, **verbatim**. Classifies each message (request / correction / constraint / chat) and keeps the list of live requests. At the end of the turn it blocks declaring delivery without an independent audit: it dispatches an auditor that judges each request and records a verdict with proof. The gate stamps a `.escopo` sidecar with **which** requests it asked about — without that, a new message arriving mid-way made the verdict impossible to approve. |

### Planning and review

| Plugin | Trigger | What it does |
|---|---|---|
| `grill-me` | `/grill-me [com-docs]` | A relentless interview about a plan/design until the decision tree is exhausted. With no argument it grills the plan on its own; with `com-docs` it confronts it with the existing domain model (CONTEXT.md, ADRs) and updates the docs inline as decisions crystallize. *By [Matt Pocock](https://github.com/mattpocock/skills).* |
| `principles` | `/principles [review]` | Loads generic system principles (`PRINCIPIOS-SISTEMAS.md`), maps the categories relevant to the context and produces a guide with the why and the how. Two modes: before implementing, and auditing what is already written. It never decides what THIS system has to be — that belongs to the project's constitution. |
| `gauntlet` ⚙️ | `/gauntlet` | Agents compete against a real product you name, and **nothing that gets built judges itself**: each piece gets a builder and a separate blind judge. **The bar is to leave jaws on the floor** — the judge puts the whole work next to the whole target, decides which half is stronger before checking the labels, and its answer starts out as "no". A small gain closes nothing: it sends the next builder to propose a NEW path. A piece closes only when the judge is impressed, on your order, or when the budget runs out — and the director holds the whole to the same bar. It runs as a **visible team** in the conversation: you see each agent, steer mid-flight, veto and stop. Each verdict is a file on disk with the pair of observations that proves it; a PreToolUse lock prevents new dispatches while any delivery lacks a judge, and a program refuses the close when one is missing. It was born from a real failure — seven builders launched with a judge promised in every briefing, zero judges launched, nobody noticed. |
| `improve-workflow` | `/improve-workflow` | **Autopsy of a multi-agent run that has already finished.** Reads the whole transcript, measures what each ROLE cost (agents, turns, tokens, failure rate), raises defect signals by counting instead of judging, and delivers an opinion for you to approve item by item. It **investigates and proposes, and by design it is forbidden to fix what it found**. |
| `improve` | `/improve` | Iterative improvement rounds that read the app's `IMPROVEMENT_PROGRAM.md` + GitHub issues labelled `autoresearch`. Generic — works with any app that follows the methodology. |
| `2op` | `/2op` · `/2op-opus` · `/2op-sonnet` | A second opinion from **another model inside the same session** — no subagent, no re-briefing, no orchestration. The `model` field in the frontmatter switches the model for the whole turn, with the context already loaded; the session's model comes back on its own at the next prompt. The reviewer opens with CONCORDO / CONCORDO COM RESSALVA / DISCORDO (agree / agree with reservations / disagree), labels each claim CONFIRMADO or INFERIDO (confirmed / inferred), and is forbidden to edit files. One command per model because the frontmatter does not interpolate arguments (`model: $0` fails the invocation). |

### Documentation and knowledge

| Plugin | Trigger | What it does |
|---|---|---|
| `vistoria` | `/vistoria` | Reviews the **marketplace's own instruction files** — skills, hooks and checkers — and returns a page of findings with the proof pasted in, where you tick what becomes a checkable plan. It runs the checkers that already exist in one command and adds the measured lenses (a test assertion that froze a dead phrase, a hook script nobody registers). **A finding without proof is refused at the door.** |
| `check-skills` | `/check-skills` | Checks the health of what is installed on the machine through six lenses: a repeated skill name, hooks from different origins on the same event, descriptions competing for the same subject, versions stuck in the cache, a process a skill opens and does not close, and a mention of a sibling plugin that is not installed here. The sweep is done by a program; judging contradictions between instructions requires reading the descriptions side by side. |
| `graphify-guard` ⚙️ | automatic (SessionStart + PreToolUse) | Makes sure `graphify` knowledge graphs get consulted when relevant. A SessionStart heads-up when a graph exists; a PreToolUse net redirects blind search to `graphify query` once per session. Detects a stale graph and offers to update it. Defense in depth, fail-open, monorepo-aware. |
| `vision` | tool `see_image` | Gives Claude eyes by delegating to a vision server (OpenAI-compatible API). When it needs to understand an image it cannot read, it calls `see_image(path, question)` and the server returns a text description. The endpoint is set by `QWEN_BASE`/`QWEN_MODEL` or `~/.claude/vision.json` — whoever installs it points it at their own backend. |

### Dev, deploy and cleanup

| Plugin | Trigger | What it does |
|---|---|---|
| `sec` | `/sec` | Checks the supply chain of the open project and of the machine against public databases (OSV and the Aikido Intel malware list), **without reviewing your code**. Project: npm, pnpm, yarn, uv, poetry and pip lockfiles, GitHub Actions and `.mcp.json`. Machine: Claude Code, plugins, MCP, `npm -g`, pipx, Node and Homebrew. Separates poisoned package, known flaw, open door and outdated; delivers a report with checkboxes and fixes only what you tick. A source that did not answer comes out as NOT VERIFIED, never as green. |
| `ship` ⚙️ | `/ship` · PreToolUse | Production deploy flow: lint → type-check → commit → push → deploy in a disciplined sequence. |
| `guardrails` ⚙️ | automatic (PostToolUse + PreToolUse) · setup `/guardrails:setup` | Global editing guardrails as hooks: post-edit lint & type-check (JS/TS/Python), an LLM scope-cop that blocks UI edits outside the approved plan, and a guard against misuse of Agent Teams. Portable across machines — replaces hand-rolled hooks in `~/.claude/settings.json`. Run `/guardrails:setup` once per machine. |
| `fallow` | `/fallow` | Runs Fallow (a JS/TS static analyzer — dead code, duplication, complexity), classifies findings by type and confidence, audits the report to catch false positives (cron, HTTP routes, dynamic imports) and delivers an interactive report where you choose what to clean up. Cleanup with a safety net (preview + build/test). |
| `branches` ⚙️ | `/branches` · SessionStart | A report of stale branches with proof: how many, which are already contained in the base, and what can be deleted. Before deleting, it creates an `archive/<branch>-<date>` tag as a rescue net. A silent SessionStart notice when there is no stale branch. |
| `pr-externo` ⚙️ | `/pr-externo` · automatic (PreToolUse) | Prepares a pull request for someone else's repository. Builds a dossier with six proofs before opening: the change may go through a public PR at all (security flaws and unrequested features may not), nobody already solved it (issues and PRs, open and closed), the repository's rules were read, each of its CI checks ran on your branch and on the original code, the diff follows a precedent the project itself accepted, and the description links the issue without leaking your data. A gate blocks `gh pr create` until the dossier clears. |
| `lixeiro` ⚙️ | `/faxina` · automatic (SessionEnd + Stop) | Ends the processes the session opened and left running — dev server, test suite in watch mode, tunnel. The automatic part reaps **only what the session noted it had opened**; the `/faxina` command is the manual sibling, which shows **everything** that is up, with or without provenance, and ends only what you tick. |
| `dual-git` ⚙️ | commands `devgit` · `devgit-trava` · `devgit-iniciar` · `devgit-voltar` · automatic (SessionStart) | Two repositories in the same folder: code in the public one, the internal material in `.claude/` in a private one. `git` keeps meaning the public repository; `devgit` runs the private one from any folder of the project, with its control directory in `.git/dev.git` so no `.git` ever appears inside `.claude/`. `devgit-trava` installs `pre-commit` and `pre-push` in the public repository, refusing any file the `.gitignore` says to ignore and any text containing a term from `.claude/public-terms.txt`. `devgit inventario` lists what neither repository keeps — secret, data, regenerable, pointer, draft or unknown — and exits 0 only when the folder can leave the disk. `devgit estacionar --mover` checks that both repositories are fully pushed and the inventory is clean, writes a card with both addresses, and moves the folder to the Trash. `devgit-voltar <card>` brings it back: clones both, reinstalls the guard, restores secrets kept in Bitwarden and installs dependencies. A project that publishes no code declares `git config devgit.modo unico` and uses the same commands with a single repository. `devgit-iniciar aberto` or `fechado` puts a new project in the model (the project-conception skill runs it), `devgit fechar "<message>"` commits and pushes what changed in `.claude/` (documentation, session handoff and shipping run it at the end), and every session opens with one line saying how many private files are uncommitted and how many commits are unpushed. |

### Visual presentation

| Plugin | Trigger | What it does |
|---|---|---|
| `visual` ⚙️ | `/visual` · `/andamento` · automatic on plans/diagnoses (PreToolUse on ExitPlanMode) | Turns walls of CLI text into interactive dark-theme HTML views, opened in the browser with **live sync** back to Claude through a local daemon. Auto mode renders plans (3+ items), decisions (2+ options) and diagnoses (3+ problems) without being invoked. **Prose is refused by the program**: every text field goes through four checks (≤140 characters per bullet, one sentence per bullet, no continuation connective at the start, at most 6 bullets per block) and exceeding them aborts without writing the page. The body of each problem **starts folded** — the title stays visible, the consequence and the proposal open with a click whose label is derived from the content, never a fixed tag. The second skill, `/andamento`, shows in the CLI, as a tree, where the current plan's implementation stands. |
| `archify` | `/archify` | Architecture, flow, sequence and lifecycle diagrams as explorable HTML with SVG: progressive reading depth, semantic lens, route preview between two points, chapter navigation and export to PNG/SVG/WebM. Accepts a plain-language description or pasted Mermaid. |
| `slides` | `/slides <file.md> [theme]` | A markdown outline → a keynote-grade single-file HTML deck. Theme system (Slate default), a presentation language with large type, strict fidelity to the text (never invents a sentence) and output next to the source `.md`. |

### Machine setup

| Plugin | Trigger | What it does |
|---|---|---|
| `bootstrap` ⚙️ | `/bootstrap:setup` · automatic on SessionStart + PostToolUse | Prepares a new machine: keeps installed marketplaces and plugins in sync through hooks (it installs nothing new without your confirmation in `/bootstrap:setup`) **and** applies the versioned global config (env, permissions, flags, global `CLAUDE.md`, output style, a statusLine resolved per machine). It also ships **Clean Style** (result on the first line, a ceiling on prose, pasted evidence uncapped) and a **conformance checker** that compares the live machine against the versioned contract without writing anything. Run `/bootstrap:setup` once per machine. The permission defaults auto-approve a plugin script only when it is called by its literal cache path and the script runs no command it receives; calls built with `$VAR` or `$(…)` ask for approval (re-run `apply-config.sh` after a plugin update). |

---

## How it works

Each plugin is a self-contained folder: Claude Code reads the catalog, copies the plugin's folder into the machine's cache and loads the skills and hooks it declares. There is no server and no compile step; what runs is Bash and Python (standard library) scripts that the folder itself carries.

### Automatic hooks

14 plugins register hooks that fire without a slash command — 56 registrations in total
(derived in this run: `python3 scripts/hook_contract.py`; checked at commit time by
`python3 scripts/readme_counts_check.py`):

| Plugin | Events | Role |
|---|---|---|
| `bootstrap` | SessionStart×2 · PostToolUse | Sync of what is already installed, a notice about what the manifest adds, and the notice after a plugin command |
| `branches` | SessionStart×2 · PostToolUse | Stale-branch notice, silent when there is none |
| `pr-externo` | PreToolUse | Blocks `gh pr create` to a repository you cannot push to until the dossier clears it |
| `context-guard` | SessionStart×2 · PostToolUse | Watches how much of the conversation is used and suggests the handoff |
| `dual-git` | SessionStart | One line with how many private-repository files are uncommitted and how many commits are unpushed |
| `gauntlet` | SessionStart×2 · PreToolUse | Denies new dispatches while a delivery has no judge, and finds the contest again on startup |
| `graphify-guard` | SessionStart×2 · PreToolUse | Redirects blind search to the knowledge graph |
| `guardrails` | SessionStart · PreToolUse×4 · PostToolUse | Post-edit lint and type-check, UI scope-cop, and the unsupported-question gate |
| `handoff` | SessionStart×2 · PreToolUse · Stop | Detects a resume and saves the session's continuity |
| `intent-guard` | SessionStart · UserPromptSubmit · PostToolUse×2 · Stop | Verbatim request notebook and delivery gate |
| `lixeiro` | SessionStart×2 · PostToolUse · Stop · SessionEnd | Notes who opened a process and ends what the session left running |
| `project-skills` | SessionStart×4 · UserPromptSubmit · PreToolUse×6 · PostToolUse×2 · Stop×2 | Doc-first guard, stale-doc notice, plan gate, and the autonomous engine in the status bar |
| `ship` | SessionStart · PreToolUse | Guards the deploy flow |
| `visual` | SessionStart · Stop | Intercepts plan-mode output and revives the open plan |

> ⚠️ **A plugin's hook goes in `hooks/hooks.json` (a subfolder), never `hooks.json` at the root.** At the root Claude Code silently ignores it — `claude plugin details` shows `Hooks (0)` and nothing fires. `claude plugin validate` passes anyway. The canonical diagnostic is `claude plugin details <plugin>@pedro-plugins`.

### Anatomy of a plugin

```
plugins/<name>/
├── .claude-plugin/
│   └── plugin.json          # Identity: name, version, description, author
├── hooks/                   # (optional) automations
│   ├── hooks.json           #   ⚠️ HERE, not at the plugin root
│   └── *.sh / *.py          #   hook scripts
├── skills/<name>/
│   └── SKILL.md             # The skill's full instructions
└── lib/                     # (optional) the plugin's helper code (Python stdlib)
```

Some plugins have extra folders: `bootstrap` has `config/` and `output-styles/`, `visual` has `server/`, `dual-git` has `bin/` and `git-hooks/` (besides `hooks/`), and `vision` is an MCP server (`.mcp.json` + `vision_mcp.py`).

The catalog lives in `.claude-plugin/marketplace.json` at the root — each plugin has an entry with `name`, `source`, `description`, `category`, `version` and `tags`.

### Code shared between plugins

Code that is truly common lives in `_shared/` at the root and is **vendored** into each consumer by `scripts/sync-shared.sh`:
- copied, **not imported at runtime**, because Claude Code isolates each plugin in the cache;
- the source files in `_shared/` that get vendored (`sed -n '/^SPECS=(/,/^)/p' scripts/sync-shared.sh | grep -v '^ *#' | grep '::' | sed 's/.*:://; s/"//g' | sort -u | wc -l`) are spread over 118 copies in 47 destination folders;
- `resolve-plugin.sh` (finds a sibling plugin's folder) is the most widespread, followed by `hook-json.sh` (reads the hook payload without depending on `jq`) and `regua_texto.py` (the ruler that refuses prose);
- copies per file: `sed -n '/^SPECS=(/,/^)/p' scripts/sync-shared.sh | grep -v '^ *#' | grep '::' | sed 's/.*:://; s/"//g' | sort | uniq -c | sort -rn`;
- `collect_engine.py` (transcript reading, project-root resolution) lives in `handoff` and `project-skills`;
- `_shared/` is the source of truth: edit there and run `scripts/sync-shared.sh` (`--check` catches drift between the source and the copies).

---

## Development

You need `git`, `bash` and Python 3 (CI uses 3.12). `jq` and Node are only needed for specific parts (see [External dependencies](#external-dependencies)).

```bash
git clone https://github.com/pedroberaldo87/pedro-plugins.git ~/pedro-plugins
cd ~/pedro-plugins
```

`bootstrap` detects whether the repo is cloned locally and adapts:
- **With the repo:** it can run `snapshot` (machine state → manifest, commit, push).
- **Without the repo:** only `apply` (manifest → machine).

To use another path: `export PEDRO_PLUGINS_REPO="/alternative/path/pedro-plugins"`.

To try the local catalog in Claude Code: `claude plugin marketplace add ./`, from the root of the clone.

### Tests and checks

```bash
bash scripts/suite.sh                          # the whole pipeline, the same one CI runs
python3 scripts/readme_counts_check.py         # numbers and names in both READMEs against the repository
python3 scripts/public_repo_check.py           # no personal data in tracked files
bash scripts/sync-shared.sh --check            # drift between _shared/ and the vendored copies
claude plugin validate .                       # validates the catalog and the manifests
```

Individual suites sit next to the code: `python3 plugins/<name>/lib/test_*.py` and `bash plugins/<name>/hooks/test_*.sh`. Always run `scripts/suite.sh`, never `scripts/run_suites.py` with no arguments: without globs it runs zero suites and exits green.

CI (`.github/workflows/portability.yml`) runs the pipeline on Ubuntu, macOS and Windows on every push to `main` and on every pull request. The repository also has a commit gate for people working inside Claude Code (`.claude/hooks/release-gate.sh`, wired up by `.claude/settings.json`).

### Publishing a change

> ⚠️ **Editing a skill/hook without bumping `version` in `plugin.json` = clients never get the update.**

1. Edit the plugin in `plugins/<name>/`.
2. **Bump `version`** with `python3 scripts/bump.py <name>` (`--minor`, `--major` or `--para X.Y.Z`): it updates `plugin.json`, mirrors it in `marketplace.json` and updates the version table in `docs/architecture.md`.
3. `claude plugin validate .` — catches invalid frontmatter (`author` as a string, `: `/`<>` in values) that silently blocks the install.
4. Commit + push.
5. On the clients: `/plugin marketplace update` + `claude plugin install <name>@pedro-plugins` (installing ≠ refreshing the index).

---

## Project documentation

The [`docs/`](docs/) folder describes how the repository works inside. It is in **Portuguese** and has no English version. Where to start:

- [`architecture.md`](docs/architecture.md): the architecture, with the plugin and version table.
- [`constituicao.md`](docs/constituicao.md): the rules the repository's checkers enforce.
- [`blueprint.md`](docs/blueprint.md), [`solution-strategy.md`](docs/solution-strategy.md) and [`architecture-intent.md`](docs/architecture-intent.md): how the system works and the solution strategy.
- [`context.md`](docs/context.md), [`features.md`](docs/features.md), [`journeys.md`](docs/journeys.md), [`glossary.md`](docs/glossary.md) and [`constraints.md`](docs/constraints.md): context and scope, features, journeys, glossary and constraints.
- [`jq-pontos-de-decisao.md`](docs/jq-pontos-de-decisao.md): where a missing `jq` used to silence a gate.

The folder also has the end-to-end flows, the map of where each piece of data lives, durability, quality goals and known pitfalls. [`docs/fluxos/`](docs/fluxos/) has HTML diagrams. Each plugin documents its own behavior in the `SKILL.md` of its skills (in Portuguese); only `graphify-guard` has a `README.md` of its own.

---

## Security

To report a vulnerability, see [SECURITY.md](SECURITY.md). In short: do not open a public issue with the details.

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). In short: open an issue before a large change, and run the pipeline and `claude plugin validate .` before the pull request.

---

## License

[MIT](LICENSE) © 2026 Pedro Beraldo. <!-- public-ok: linha de copyright da licença, o nome do titular é público por definição -->

Third-party plugins keep their own licenses:
- `archify` — MIT, see [`plugins/archify/skills/archify/LICENSE`](plugins/archify/skills/archify/LICENSE).
- `grill-me` — MIT © Matt Pocock, from [mattpocock/skills](https://github.com/mattpocock/skills); see [`plugins/grill-me/LICENSE`](plugins/grill-me/LICENSE).
