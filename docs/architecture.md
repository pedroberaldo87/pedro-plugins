---
doc-sig: pedro-plugins/marketplace.json@gen=3.8#dff4c062
generated: 2026-12-03
generated-commit: 32bcbfd1
project: pedro-plugins
scope:
  - .claude-plugin/marketplace.json
  - scripts/sync-shared.sh
  - _shared/collect_engine.py
  - _shared/green-cache.sh
  - _shared/r8-tiers.md
  - plugins/project-skills/lib/journal.py
  - plugins/project-skills/lib/pattern_check.py
  - plugins/project-skills/lib/organism.py
  - plugins/project-skills/lib/graph_map.py
  - plugins/project-skills/lib/doc_lint.py
  - plugins/project-skills/hooks/hooks.json
  - plugins/project-skills/hooks/pretooluse-plan-gate.sh
  - plugins/project-skills/hooks/userpromptsubmit-plan-escape.sh
  - plugins/project-skills/hooks/lib-project-root.sh
  - plugins/intent-guard/lib/ledger.py
  - plugins/visual/server/visual_server.mjs
  - plugins/project-skills/lib/plan_state.py
  - plugins/project-skills/lib/cobertura.py
  - plugins/visual/lib/visual_page.py
  - plugins/branches/lib/branch_state.py
  - plugins/slides/lib/md2deck.py
  - plugins/fallow/lib/audit.py
  - plugins/fallow/lib/report.py
  - scripts/hook_contract.py
  - .claude/hook-contract.baseline.json
  - .claude/hooks/release-gate.sh
  - .claude/settings.json
  - plugins/guardrails/hooks/hooks.json
  - plugins/guardrails/hooks/askq-humanize.sh
  - plugins/bootstrap/config/manifest.json
  - plugins/bootstrap/hooks/hooks.json
  - plugins/bootstrap/lib/conformance.py
  - plugins/bootstrap/output-styles/clean-style.md
  - _shared/sessionstart-deps.sh
  - _shared/resolve-plugin.sh
  - _shared/hook-json.sh
  - _shared/regua-de-pergunta.md
  - _shared/contrato-familia.md
  - plugins/gauntlet/hooks/hooks.json
  - plugins/lixeiro/hooks/hooks.json
  - plugins/project-skills/lib/regua_pronto.py
  - plugins/project-skills/lib/plan_entrada.py
  - plugins/project-skills/lib/auditoria_plano.py
  - plugins/vistoria/lib/medidor.py
  - scripts/desacoplamento_check.py
  - scripts/fiscal_de_bancada.py
  - scripts/vazamento_check.py
  - scripts/plano_vs_codigo.py
  - scripts/custo_gatilho.py
  - scripts/suites_orfas.py
  - scripts/readme_counts_check.py
  - scripts/cadeia_check.py
  - _shared/casa_da_doc.py
  - _shared/casa-da-doc.md
  - .github/dependabot.yml
  - plugins/pr-externo/hooks/hooks.json
  - plugins/pr-externo/hooks/pretooluse-barra-pr-externo.sh
  - plugins/pr-externo/lib/pr_externo.py
  - plugins/dual-git/hooks/hooks.json
  - plugins/dual-git/hooks/sessionstart-avisa-privado.sh
  - plugins/dual-git/bin/devgit-trava
  - plugins/project-skills/lib/escrita_segura.py
  - plugins/bootstrap/lib/script_audit.py
  - plugins/bootstrap/lib/cfgjson.py
  - plugins/fallow/lib/fallow_cmd.py
verified-by:
  - plugins/bootstrap/lib/test_conformance.py
  - plugins/bootstrap/hooks/test_bootstrap_hooks.sh
  - plugins/project-skills/lib/test_pattern_check.py
  - plugins/project-skills/lib/test_journal.py
  - plugins/project-skills/lib/test_organism.py
  - plugins/project-skills/lib/test_graph_map.py
  - plugins/project-skills/lib/test_doc_lint.py
  - plugins/intent-guard/lib/test_ledger.py
  - plugins/project-skills/lib/test_plan_state.py
  - plugins/project-skills/lib/test_cobertura.py
  - plugins/project-skills/lib/test_regua_pronto.py
  - plugins/project-skills/skills/sprint/references/motor.js
  - plugins/visual/lib/test_visual_page.py
  - scripts/test_cadeia_check.py
  - scripts/test_desacoplamento_check.py
  - scripts/test_fiscal_de_bancada.py
  - scripts/test_vazamento_check.py
  - scripts/test_plano_vs_codigo.py
  - scripts/test_suites_orfas.py
  - scripts/test_contrato_familia.py
  - scripts/test_regua_de_pergunta.py
  - plugins/visual/hooks/test_exitplan_gate.sh
  - plugins/handoff/lib/test_handoff_skill.py
  - .claude/hooks/test_release_gate.sh
  - plugins/branches/lib/test_branch_state.py
  - plugins/guardrails/lib/test_askq_lint.py
  - plugins/slides/lib/test_md2deck.py
---

# Arquitetura — pedro-plugins

## 1. Visão geral

Marketplace **público** de plugins do Claude Code, distribuído por git e catalogado num
único manifesto (`.claude-plugin/marketplace.json`). Não é uma aplicação: é uma
**biblioteca de comportamento** — skills (instruções em Markdown), hooks (shell + Python
stdlib) e alguns motores auxiliares (um daemon Node, um extrator de transcript).

⚠️ **A história do git foi recriada em 2026-07-31 e reescrita DE NOVO depois da geração
deste doc.** A raiz continua sendo um commit órfão único, mas com outro hash — o
`2587006` que esta doc citava não resolve mais (`git rev-parse --verify -q '2587006^{commit}'`
volta vazio neste run). A raiz de hoje, saída de `git log --max-parents=0 --format='%h %ad %s'
--date=short` [confirmado — saída do run]:

```
2dd4123e 2026-07-31 pedro-plugins: marketplace de plugins para Claude Code
```

A reescrita preservou assunto e data de cada commit, então o caminho para achar o hash novo
de um commit citado é procurar pelo assunto ou pelo arquivo (`git log -S…`/`--diff-filter=A`),
nunca pelo hash velho. Os hashes desta doc que `doc_lint.py` acusava como não resolvidos
foram trocados pelos de hoje nesta passada. Sobrou um de propósito: o `2587006` da §9 (não resolve mais),
que é o `built_at_commit` gravado na medição do grafo de 2026-08-08 — registro histórico daquela
medição, que o lint não acusa.

Consequência que muda decisão: **todo hash citado em doc antiga deixou de resolver**, e
todo mecanismo que usa `git log`/`git diff` contra um SHA gravado (o `last_commit` do
ledger do journal, o `generated-commit:` do frontmatter, o `green_tree_hash`) cai no
caminho de cold-start em vez de no caminho de delta. Os módulos tratam isso — `journal.py:_commit_reachable`
e `pattern_check.py:_git_commit_resolves` existem exatamente para o SHA órfão — mas o efeito
prático é que a primeira rodada depois do reset re-minera tudo. [confirmado — leitura dos dois
símbolos + `git log` do run]

Ciclo de vida:

```
edita plugins/<nome>/            (skill, hook, lib)
  → bump plugins/<nome>/.claude-plugin/plugin.json .version
  → espelha a mesma version em .claude-plugin/marketplace.json
  → bash scripts/sync-shared.sh   (se tocou _shared/)
  → git commit                    (interceptado por .claude/hooks/release-gate.sh)
  → git push
  → cliente: claude plugin install <nome>@pedro-plugins  /  update
```

Não há build, bundler nem lockfile. **CI há uma, e é de portabilidade**:

- **O quê:** `.github/workflows/portability.yml` roda o mesmo bloco do gate de commit em
  Linux, macOS e Windows. Não compila nada — mede se o repositório roda onde o dono não
  desenvolve.
- **Desde quando:** 2026-08-06 (`git log --diff-filter=A
  --format=%h -- .github/workflows/portability.yml` → `14a08549`).
- **Quando dispara:** push para `main`, todo pull request e disparo manual.
- ⚠️ **O push de branch que não é `main` NÃO dispara nada** (`branches: [main]`, posto em
  2026-08-19 depois de cinco rodadas completas queimadas por pushes de sonda). Quem está
  consertando uma classe mede pelo `workflow_dispatch` filtrado, que continua inteiro.
- **O resto de `.github/`** (`find .github -type f`), além do workflow:
  - `copilot-instructions.md` — ponteiro de doc, não workflow.
  - `dependabot.yml` (2026-11-11) — PR mensal de versão só para as actions do workflow
    (presas por SHA) e para o único `package.json` de código distribuído
    (`plugins/archify/skills/archify`).
  - As fixtures propositalmente vulneráveis de `plugins/sec/lib/fixtures/` (dado de teste
    do `/sec`) ficam fora: nenhuma entrada aponta `directory` para a pasta delas, e
    `exclude-paths` só existe na entrada das actions (`directory: /`), a única cuja pasta
    contém as fixtures.
  - [confirmado — `find .github -type f` e leitura do `dependabot.yml` neste run]
- O **único passo de "compilação"** é o vendoring de `_shared/` (§7): copiar arquivos-fonte
  compartilhados para dentro de cada plugin consumidor, porque o Claude Code isola plugins
  na instalação. [confirmado — cabeçalho de `scripts/sync-shared.sh`]

## 2. Números derivados mecanicamente neste run

Comandos re-executados agora, na árvore de trabalho sobre `cc9aefe7`:

```bash
ls -1d plugins/*/ | wc -l                            # 26
ls -1 plugins/*/.claude-plugin/plugin.json | wc -l   # 26
ls -1 plugins/*/skills/*/SKILL.md | wc -l            # 38
ls -1 plugins/*/hooks/hooks.json | wc -l             # 14
find plugins -path '*/lib/*.py' | wc -l              # 178
python3 -c "import json;print(len(json.load(open('.claude-plugin/marketplace.json'))['plugins']))"   # 26
```

- **Dois plugins entraram depois da geração deste doc** — os dois com hook, e nenhum deles
  registra o `sessionstart-deps.sh` compartilhado (§6). Quem são e quando, sem cravar lista
  à mão: `git log --diff-filter=A --format='%h %ad' --date=short --name-only --
  'plugins/*/.claude-plugin/plugin.json'` devolve no topo `dea129f8 2026-11-19` (`pr-externo`)
  e `cc494272 2026-11-13` (`dual-git`) neste run. <!-- acopla-ok: saída literal do comando na mesma linha -->
  O `pr-externo` monta um dossiê de provas antes de um PR para repositório de terceiro e
  tem uma trava de `PreToolUse[Bash]`; o `dual-git` guarda o `.claude/` de um projeto num
  repositório privado ao lado do público e entrega CLI (`bin/`) e hooks de git (`git-hooks/`),
  não skill (§4, §6).

- ✅ **A divergência dirs × catálogo fechou.** `plugins/improve-workflow/` nascera com código
  (`lib/sobras.py` + suíte) e **sem manifesto**; nesta rodada ganhou `plugin.json` (0.1.0),
  entrada no catálogo e linha em `plugins/bootstrap/config/manifest.json` **com
  `enabled: false`** — entra distribuído mas desligado de fábrica, que já não é caso único; a
  lista de quem está nessa condição se lê sem cravar nome nenhum aqui:

  ```bash
  python3 -c "import json;d=json.load(open('plugins/bootstrap/config/manifest.json'));import re;print([m.group(1) for m in re.finditer(r'\"name\": \"([^\"]+)\",\s*\"enabled\": false', json.dumps(d))])"
  ```
- **Três plugins deixaram de existir nesta rodada** — `sovai`, `qa-loop` e `project-doc`
  foram FUNDIDOS no `project-skills` (hooks, `lib/` e skills; §5). Não é depreciação: os
  diretórios sumiram do disco e as entradas do catálogo, na mesma passada em que
  `improve-workflow` entrou. Saldo: 25 → 22 diretórios, 24 → 22 entradas de catálogo.
- **Os seis números acima são a saída literal do bloco, medida neste run** <!-- acopla-ok: é a saída dos comandos logo acima; o comando é quem manda -->
  [confirmado — os seis comandos re-rodados nesta passada de `/doc-touch`.]
  ⚠️ **Os arquivos `.py` em `lib/` quase não se moveram (100 → 99) apesar de três plugins
  terem sumido** — porque nada foi apagado, só mudou de casa: `plugins/project-skills/lib/`
  concentra hoje 79 dos 178 (`find plugins/project-skills -path '*/lib/*.py' | wc -l`
  neste run). Os mais novos são o motor do `pr-externo` (`pr_externo.py` + suíte, 2026-11-19)
  e, na rodada de segurança de 2026-11-11 a 2026-11-14, `escrita_segura.py` (§8) e uma leva
  de suítes de regressão espalhada por vários plugins (`git log --diff-filter=A
  --name-only -- 'plugins/*/lib/*.py'` neste run).
  ⚠️ **Boa parte desse total é CÓPIA, não código novo**:
  `regua_texto.py` sozinha responde por 11 deles (`find plugins -path '*/lib/*.py' -name
  regua_texto.py | wc -l` neste run), e `padroes_vazamento.py`,
  `collect_engine.py`, `plan_state.py` e `resolve-*.sh` repetem o padrão (§7). Contar
  `lib/*.py` mede o vendoring junto com o código — a medida de código próprio é
  `find plugins -path '*/lib/*.py' ! -name regua_texto.py ! -name collect_engine.py ! -name padroes_vazamento.py`
  (**163** neste run).
- **Registros de hook e scripts distintos: quem mede é a ferramenta, não esta linha** —
  `python3 scripts/hook_contract.py | head -1` imprime *"Contrato dos hooks — 56 registros,
  43 scripts distintos"* neste run, e `python3 scripts/hook_contract.py --scripts | grep -c .`
  devolve o mesmo 43. Um único registro é do tipo `prompt` (o classificador do `guardrails`);
  o resto é `command`.
  ⚠️ **Registro não é comportamento.** Doze desses registros são o MESMO script vendorado —
  `sessionstart-deps.sh`, nascido em `_shared/`, registrado em `SessionStart` por cada plugin
  que precisa avisar dependência externa faltando (`grep -l 'sessionstart-deps'
  plugins/*/hooks/hooks.json | wc -l` devolve **12** neste run, e `--scripts` conta o script
  **uma vez só**). E o total já caiu sem nada ser removido — os três registros de
  `ExitPlanMode` viraram um só (§6). Por isso a linha que vale é a saída do comando, nunca o
  número copiado dela.
- 38 skills em 26 diretórios porque **três não têm `skills/` nenhum** — <!-- acopla-ok: leitura do bloco de comandos de §2, não afirmação independente -->
  `graphify-guard` (100% hook), `vision` (100% MCP) e `dual-git` (CLI em `bin/` + hook)
  (`for p in plugins/*/; do [ -d "$p/skills" ] || echo $p; done` neste run); o
  **`improve-workflow`**, que um dia foi o terceiro, ganhou a skill `improve-workflow/` —, e porque a família concentra a maioria delas, que se listam sem escrever nome
  nenhum aqui:

  ```bash
  ls -1 plugins/project-skills/skills/   # acopla-ok: é o COMANDO que descobre a lista, que é justamente o que o Artigo 9 manda escrever no lugar dela
  ```

  A skill mais nova é `reentrada` — o portão de volta do `/sprint`: o motor morreu no meio
  da corrida (madrugada, limite de sessão, processo derrubado), e ela lê o desfecho do último
  run no ledger e classifica pela `lib/retomada.py` — segue-no-motor, conserta-e-relança ou
  espera-dono — em vez de largar do zero; não relança nada sozinha nem decide de memória
  [confirmado — frontmatter e abertura de `plugins/project-skills/skills/reentrada/SKILL.md`].
  Antes dela entrou `doc-load` (§8.10), que não é mais uma etapa: é o
  **preâmbulo** que as outras rodam antes de julgar qualquer coisa. Quem já a invoca se lê
  sem cravar lista aqui —
  `grep -rl 'doc-load' plugins/*/skills/*/SKILL.md | grep -v 'skills/doc-load/'` (devolve
  **11** arquivos neste run, em **quatro** plugins — o `gauntlet` entrou na v0.3.1, e é o
  primeiro consumidor de fora do trio que já a usava: a abertura dele resolve a lei do
  modo com-lei pelo `doc_load.py`. **Na v0.4.0 o congelamento dessa lei saiu da prosa e
  virou programa:** o `rito` verde grava `lei-aprovada.marca` (o conteúdo de cada documento
  de lei, por `fecho_check.py:ancora_leis`) e o fecho acusa sozinho a lei que mudou, entrou
  ou sumiu no meio da missão — a âncora do rito só cobre o que está dentro do `rito.json`, e
  a lei mora fora dele. [confirmado — `python3 plugins/gauntlet/lib/test_fecho_check.py` →
  *"fecho_check: tudo verde"*, com os cinco casos de "A LEI EM DOCUMENTO"]).

  ⚠️ **Consequência de instalação da fusão:** `sovai`, `qa-loop` e `project-doc` não existem
  mais como plugin. Quem os tinha instalados **não** perde a skill por `update` — o cliente
  não desinstala sozinho um plugin que saiu do catálogo; ele fica com a cópia velha em cache
  até um `claude plugin uninstall` explícito, e aí duas skills com o mesmo nome coexistem.
  É exatamente o conflito que o `check-skills` acusa.
- Régua de fronteira: **quem manda é `marketplace.json`, não `ls plugins/`**. Diretório fora
  do catálogo não é plugin distribuído. Hoje os dois lados batem (26 × 26, o bloco acima), e o
  `conformance.py:check_catalogo` existe justamente pra acusar quando divergirem (§10.2).
- Linguagens: Markdown (as skills), Bash (hooks), Python 3 **stdlib-only**, Node stdlib
  (um daemon, `plugins/visual/server/visual_server.mjs`), JS vendorado de terceiro
  (`plugins/archify/skills/archify/renderers/**`).
- Sem package manager: não há `package.json` nem `requirements.txt` na raiz.

## 3. Estrutura de diretórios

```
.claude-plugin/marketplace.json   catálogo único — nome, source, version, tags, category
plugins/<nome>/                   um dir por entrada do catálogo, sem sobra (§2)
_shared/                          fonte-da-verdade do compartilhado (32 arquivos-fonte)
scripts/sync-shared.sh            o "build": vendora _shared/ → 118 cópias em 47 pastas  <!-- acopla-ok: §7 traz o comando que produz os dois números -->
scripts/hook_contract.py          mede o contrato dos registros de hook (§11)
scripts/public_repo_check.py      cobra a regra de repo público (checagem H do gate; o gate
                                  rotula cada código de saída — 1 dado pessoal · 2 NÃO MEDIDO ·
                                  3 termos ausentes sob CI — em vez de ler todo não-zero como 1)
scripts/regua_call_check.py       cobra que gerador de página chame a régua (checagem I)
scripts/*.py                      os outros cobradores do gate — a lista está em
                                  `git ls-files scripts/` e o mapeamento letra→script
                                  em `patterns.md` §5.2
.claude/                          documentação + estado + gate LOCAL deste repo
  ├── CLAUDE.md                   índice de roteamento (marker project-doc:v2)
  ├── hooks/release-gate.sh       gate mecânico de commit deste monorepo
  │                               (uma letra por checagem, e as letras NÃO são contíguas nem
  │                               estão em ordem no arquivo — a lista é
  │                               `grep -oE '^# [A-Z0-9-]+ · ' .claude/hooks/release-gate.sh`,
  │                               que neste run devolve 28 (o V, do Artigo 8, entrou em 2026-08-21); a classe `[A-Z] ·` de antes não
  │                               casava `R-19`/`R-25`/`P2` e subcontava)
  ├── hook-contract.baseline.json o retrato do contrato dos hooks  ← VERSIONADO
  ├── *.baseline.json             os outros retratos congelados — `git ls-files '.claude/*.baseline.json'`
  ├── settings.json               registra o release-gate como PreToolUse(Bash)
  └── .project-doc/  plans/  ata/  intent/  visual/  qa-loop/  HANDOFF*.md
                                  (`.project-doc/` e `qa-loop/` guardam o nome dos plugins
                                  extintos — é caminho de dado gravado, não plugin vivo)
                                  estado local da máquina — TODOS gitignorados (§3.1)
docs/                             a casa da doc (desceu de `.claude/docs/` em `73546779`):
                                  architecture · patterns · data-stores · durability · runtime
                                  + constituicao · quality-goals · os aprovados do ex-post
                                  + fluxos/ (diagramas) + prototipo/ — tudo VERSIONADO
graphify-out/                     knowledge graph — gitignorado inteiro, regenerável
AGENTS.md · GEMINI.md · .cursorrules · .windsurfrules · .github/copilot-instructions.md
                                  ponteiros finos p/ outras IAs
docs/superpowers/                 material de terceiro (gitignorado)
pi-plugins/                       ⚠️ CÓPIA UNTRACKED e gitignorada — não é fonte
```

### 3.1 O que fica fora do controle de versão

O `.gitignore` é organizado **por critério, não por ferramenta**, e o critério está escrito
no topo do próprio arquivo [copiado literal]:

> *"Este repositório é PÚBLICO e é instalado por terceiros. A pergunta que decide se um
> arquivo entra não é 'isso é útil?' — é 'isso pertence a QUEM INSTALA, ou pertence a QUEM
> ESCREVEU?'. Só o primeiro sobe."*

A seção 1 do arquivo (`REGISTRO DE TRABALHO`) enumera o que sai por esse critério. As
entradas verificadas nesta rodada com `git check-ignore -v`, com a linha exata de cada uma
[confirmado — saída do run; `git ls-files` sobre esses caminhos volta **0**]:

```
.gitignore:17  .claude/ata/
.gitignore:18  .claude/plans/
.gitignore:21  .claude/.project-doc/
.gitignore:44  graphify-out/
.gitignore:71  pi-plugins/
```

A mesma seção 1 também lista `.claude/HANDOFF*.md`, `.claude/BRIEFING-*.md`,
`.claude/intent/` e `docs/superpowers/`.

⚠️ **Duas consequências mecânicas:**

- **Estado que era garantido pelo `git` depende só do disco.** O `journal.py` segue
  append-only, mas o que o protegia de sumir era o commit. Quem for medir cobertura de
  backup destes caminhos: eles não têm mais a rede do `origin` (ver `durability.md`).
- **O `scope:` dos docs aponta só pra arquivo versionado**, então nada disso entra na conta
  de staleness — o que sumiu foi a fonte, não a régua.

## 4. Anatomia de um plugin

```
plugins/<nome>/
├── .claude-plugin/plugin.json    OBRIGATÓRIO — name, version, description, author{}, homepage
├── skills/<skill>/SKILL.md       frontmatter YAML: name + description (o gatilho)
│   └── references/*.md           material carregado sob demanda pela skill
├── hooks/hooks.json              OBRIGATÓRIO estar em hooks/ — na raiz é ignorado em silêncio
│   └── *.sh | *.py               os scripts, referenciados por ${CLAUDE_PLUGIN_ROOT}/hooks/…
├── lib/*.py                      motor Python stdlib
├── .mcp.json                     MCP server stdio (só vision: vision_mcp.py na raiz, sem skills)
├── config/                       dados versionados (só bootstrap: manifest.json,
│                                 settings-defaults.json, CLAUDE-global.md)
├── output-styles/*.md            output style distribuído pelo plugin (só bootstrap)
├── bin/  git-hooks/              CLI e hooks de GIT (não do harness) — só dual-git: devgit*,
│                                 e o pre-commit/pre-push que `devgit-trava` COPIA para o repo
└── server/                       daemon (só visual: visual_server.mjs)
```

[confirmado — `ls -d plugins/*/bin plugins/*/git-hooks plugins/*/server plugins/*/config
plugins/*/output-styles plugins/*/.mcp.json` neste run]

`plugin.json` real, copiado de `plugins/bootstrap/.claude-plugin/plugin.json`:

```json
{
  "name": "bootstrap",
  "version": "1.17.32",
  "description": "…",
  "author": { "name": "pedroberaldo87", "email": "134068505+pedroberaldo87@users.noreply.github.com" },
  "homepage": "https://github.com/pedroberaldo87/pedro-plugins",
  "license": "MIT"
}
```

A licença trocou de `GPL-3.0` para `MIT` em 2026-11-10 (`git log -S'GPL-3.0' --format='%h %ad'
--date=short -- plugins/bootstrap/.claude-plugin/plugin.json` → `d32a855d 2026-11-10`), no
mesmo commit que criou o `LICENSE` da raiz; hoje só alguns manifestos carregam o campo `license` (`grep -l '"license"' plugins/*/.claude-plugin/plugin.json | wc -l` → 6 neste run,
todos `MIT`).

`author` **tem que ser objeto** — string é rejeitada pelo schema e bloqueia o install em
silêncio. [inferido — os `plugin.json` lidos usam objeto; a rejeição do schema não foi
exercitada nesta sessão]

Todo caminho dentro de `hooks.json` usa `${CLAUDE_PLUGIN_ROOT}` (literal, copiado dos
`hooks.json` lidos). O gate LOCAL deste repo, em `.claude/settings.json`, usa a outra
variável — `$CLAUDE_PROJECT_DIR` — porque não é um plugin [copiado literal do arquivo]:

```json
{ "hooks": { "PreToolUse": [ { "matcher": "Bash", "hooks": [
  { "type": "command", "command": "$CLAUDE_PROJECT_DIR/.claude/hooks/release-gate.sh", "timeout": 60 } ] } ] } }
```

## 5. Catálogo dos plugins distribuídos

Gerado neste run com:

```bash
for p in plugins/*/; do n=$(basename $p);
  v=$(python3 -c "import json;print(json.load(open('$p.claude-plugin/plugin.json'))['version'])");
  sk=$(ls -1d $p/skills/*/ 2>/dev/null | xargs -n1 basename | tr '\n' ',');
  hk=$([ -f "$p/hooks/hooks.json" ] && echo HOOKS || echo -);
  echo "$n v$v [$sk] $hk"; done
```

Saída desta rodada (nome · versão · skills · tem hook):

```
2op                 1.3.0  [2op,2op-opus,2op-sonnet]    -
archify            2.14.9  [archify]                    -
bootstrap         1.17.33  [bootstrap]                  HOOKS
branches           1.3.19  [branches]                   HOOKS
check-skills        0.7.5  [check-skills]               -
context-guard      1.3.21  [context-guard]              HOOKS
dual-git            0.7.2  []                           HOOKS
fallow             1.2.14  [fallow]                     -
gauntlet          0.13.11  [gauntlet]                   HOOKS
graphify-guard     1.2.21  []                           HOOKS
grill-me            1.5.5  [grill-me]                   -
guardrails         1.8.24  [guardrails]                 HOOKS
handoff           1.11.28  [handoff]                    HOOKS
improve             1.1.7  [improve]                    -
improve-workflow  0.16.33  [improve-workflow]           -
intent-guard       0.8.23  [intent-guard]               HOOKS
lixeiro             1.6.6  [faxina]                     HOOKS
pr-externo          0.1.1  [pr-externo]                 HOOKS
principles          1.0.5  [principles]                 -
project-skills     0.23.7  [completude,design-md,doc,doc-load,doc-touch,monitorar,pesquisa-referencias,plan,project-skills,qa-loop,reentrada,sprint,start] HOOKS
sec                 0.1.4  [sec]                        -
ship               1.5.12  [ship]                       HOOKS
slides              1.6.9  [slides]                     -
vision              0.1.3  []                           -
vistoria          0.11.13  [vistoria]                   -
visual             1.44.8  [andamento,visual]           HOOKS
```

**A rodada anterior moveu onde as skills MORAM; esta apagou as CASAS que tinham ficado
vazias.** `sovai`, `qa-loop` e `project-doc` já haviam cedido as skills e viraram "só motor";
agora o motor também mudou de endereço e os três diretórios deixaram de existir:

- `sovai` levou os hooks do motor de execução contínua e as suítes deles para
  `plugins/project-skills/{hooks,lib}/`.
- `qa-loop` levou `green-cache.sh` (a cópia vendorada) e a suíte para
  `plugins/project-skills/lib/`.
- `project-doc` levou os hooks de doc, o motor inteiro de `lib/` (`pattern_check`, `journal`,
  `organism`, `graph_map`, `doc_lint`, `historico`, `rastreio_etapas`, `collect_engine`,
  `curadoria_features`, `decisoes_estruturais`) e as duas skills que ainda tinha
  (`design-md`, `pesquisa-referencias`).
- `improve-workflow` entrou no lugar deles no catálogo — nasceu com `lib/sobras.py` só e
  **desligado de fábrica** no manifest do bootstrap (§2); na rodada seguinte (0.8.0) ganhou
  o medidor por papel (`lib/medidor.py`), o registro entre rodadas (`lib/registro.py`) e a
  skill `improve-workflow`, e deixou de ser plugin sem `skills/`. Na 0.16.x fechou a
  ponta de SAÍDA da rodada: `lib/proposta.py` monta o **spec do `/visual`** com um item
  por proposta (nunca a lista toda num item só — a superfície de aprovação dá veredito
  por item), e `lib/plano_saida.py` lê o veredito de volta do disco
  (`~/.claude/visual-state/latest.json` → `state.feedback`) e converte só o aprovado em
  passo de plano ticável (`keep` vira passo, `change` vira passo com o texto do dono,
  `remove` não vira nada; item **sem veredito recusa a gravação inteira**, porque rádio
  intocado chega como `keep` e gravar isso transformaria silêncio em aprovação).
  ⚠️ **Nenhum dos dois escreve HTML nem confere schema de plano**: o primeiro sai por
  cano para `plugins/visual/lib/visual_page.py build --spec -`, o segundo declara a
  degradação quando `plan_state.py` (no `project-skills`) não está na máquina.
  ⚠️ **Costura nova entre os dois plugins, e ela é de TEXTO:** o medidor só sabe quem foi
  cada agente porque todo prompt do motor de `/sprint` abre com a linha `PAPEL: <NOME>`
  (a tabela de nomes está em `plugins/project-skills/skills/sprint/SKILL.md`, os prompts
  que a cumprem estão em `skills/sprint/references/motor.js`, e
  `medidor.py:papel_do_prompt` é quem a lê). Reescrever a prosa de um prompt sem manter a
  linha não quebra nada visivelmente — só faz aquele papel virar `DESCONHECIDO` na tabela.
  Desde 2026-08-09 quem cobra os dois lados é `plugins/project-skills/lib/test_motor_js.py`,
  que casa cada `<nome>Prompt` do `motor.js` com o papel que a tabela do `SKILL.md` declara.
  Os marcadores por frase ("Você é o X") continuam no código apenas como resgate de run
  antigo, gravado antes da declaração existir.
  ⚠️ **A skill nasceu com comandos que só rodavam DENTRO deste repositório.** Todos eles
  escreviam `python3 plugins/improve-workflow/lib/…` — caminho relativo à raiz do monorepo,
  que na máquina de quem instala não existe (o cache do harness guarda
  `<cache>/<marketplace>/<plugin>/<versão>/`). Passaram a `"${CLAUDE_PLUGIN_ROOT}/lib/…"`
  (Artigo 8 — executabilidade por um agente). O passo que precisa do **irmão** `visual` não
  pode nem isso: `${CLAUDE_PLUGIN_ROOT}/../visual/…` amarraria a POSIÇÃO do vizinho no disco <!-- acopla-ok: a forma proibida citada como exemplo do defeito, não como instrução -->
  (Artigo 9), então o `improve-workflow` entrou no `SPECS` do `sync-shared.sh` como mais um
  destino de `resolve-plugin.sh` — o arquivo mais vendorado do repo (§7) — e a cópia mora em
  `plugins/improve-workflow/skills/improve-workflow/resolve-plugin.sh` e é exatamente o
  caminho que a SKILL invoca [confirmado — os dois lados existem, e
  `bash scripts/sync-shared.sh --check` nesta passada devolve
  `OK: cópias vendored idênticas a _shared/`].
  ⚠️ **A página de parecer sai com `--out` OBRIGATÓRIO**, para
  `~/.claude/improve-workflow/parecer-<timestamp>.html`. Sem ele, o `visual_page.py` cai na
  cascata de destino do `/visual` e a página nasceria em `.claude/visual/` do projeto
  auditado — escrita na árvore que a própria lei da autópsia proíbe. Sem o `visual` na
  máquina, o resolvedor sai calado e a rodada termina dizendo que não há superfície de
  aprovação ali; as propostas ficam no `propostas.json`.

Consequência mecânica: `project-skills` passou de plugin sem hooks para **o maior do repo**
— 15 registros de hook no `hooks.json` dele, e 13 scripts distintos contra 4 do segundo
colocado (`python3 scripts/hook_contract.py --scripts | awk -F/ '{print $2}' | sort | uniq -c | sort -rn`).

⚠️ **O que isso quebra no cliente:** os três plugins extintos **não somem sozinhos**. O
`claude plugin update` não desinstala o que saiu do catálogo, então quem os tinha continua
com a skill velha em cache até rodar `claude plugin uninstall` — e enquanto isso duas skills
disputam o mesmo nome. O `check-skills` é justamente o que acusa o nome disputado.

Renomeações de arquivo desta rodada, todas dentro do `project-skills`:
`pretooluse-sovai-motor.sh` → `pretooluse-motor-arma.sh`, `test_sovai_gate.sh` →
`test_motor_gate.sh`, `test_sovai_skill.{sh,py}` → `test_sprint_skill.{sh,py}`.

```bash
# quantos plugins o catálogo distribui hoje
python3 -c "import json;print(len(json.load(open('.claude-plugin/marketplace.json'))['plugins']))"
```

⚠️ **Vendorar código compartilhado tem um custo de release que não é óbvio**: a cópia mora
DENTRO do plugin, então mexer em `_shared/` não é uma publicação — são N. Cada consumidor
precisa de bump próprio, senão o cliente segue com a régua velha.

Todas as versões acima batem com o campo `version` da entrada correspondente em
`.claude-plugin/marketplace.json` [confirmado — comparação mecânica das duas fontes rodada
nesta sessão, nenhum `MISMATCH`. É o mesmo par que o bloco de bump/espelho do
`release-gate.sh` checa].

Terceiros vendorados como plugin próprio: hoje **só `grill-me`** declara
`author: {name: "Matt Pocock", homepage: "https://github.com/mattpocock/skills"}` no
`marketplace.json` — `grill-with-docs`, que dividia essa atribuição, saiu do catálogo
[confirmado — `author` não-vazio no catálogo devolve `grill-me` e `gauntlet`, e o segundo é
autoria própria]. `archify` é vendorado de terceiro
[relatado — a atribuição vivia em mensagem de commit da história antiga, que não existe mais
neste repo; o `marketplace.json` de hoje não carrega campo `author` nessa entrada].

## 6. Os 14 plugins com hooks — evento por evento <!-- acopla-ok: título espelha `ls -1 plugins/*/hooks/hooks.json | wc -l`, citado em §2 -->

Inventário gerado neste run lendo os 14 `plugins/*/hooks/hooks.json` <!-- acopla-ok: mesma saída do comando citado no título -->
(`evento[matcher] → script (timeout)`). **Doze deles registram o mesmo
`sessionstart-deps.sh` em `SessionStart[*]` (5s)** (`grep -l 'sessionstart-deps'
plugins/*/hooks/hooks.json | wc -l` → 12 neste run; os dois que não registram são os
que entraram depois da geração deste doc, `dual-git` e `pr-externo`) — é código vendorado de `_shared/`, e
está omitido do listado abaixo pra não repetir doze vezes a mesma linha; o parágrafo logo
depois explica o que ele faz:

```
bootstrap
  SessionStart[*]                    → session-sync.sh              (sem timeout)
  PostToolUse[Bash]                  → post-plugin-command.sh       (sem timeout)

branches
  SessionStart[*]                    → sessionstart-branches.sh     (15s)
  PostToolUse[Bash]                  → posttooluse-push-branch.sh   (15s)

context-guard
  SessionStart[*]                    → context-guard-reset.sh       (5s)
  PostToolUse[*]                     → context-guard.sh             (5s)

dual-git                                       ← novo (2026-11-14)
  SessionStart[*]                    → sessionstart-avisa-privado.sh (10s)

gauntlet
  SessionStart[*]                    → sessionstart-deps.sh (bootstrap, 5s)
                                     → sessionstart-lembra-missao.sh (10s)
  PreToolUse[Agent]                  → pretooluse-gauntlet.sh       (10s)

graphify-guard
  SessionStart[*]                    → sessionstart-graphify.sh     (10s)
  PreToolUse[Grep|Glob|Bash]         → pretooluse-graphify-guard.sh (10s)

guardrails
  PostToolUse[Edit|Write]            → lint-and-typecheck.sh        (30s)
  PreToolUse[Agent]                  → hook type "prompt" (classificador LLM inline) (15s)
  PreToolUse[Edit|Write]             → scope-cop.sh                 (25s)
  PreToolUse[AskUserQuestion]        → askq-humanize.sh             (10s)
  PreToolUse[Edit|Write]             → pretooluse-artefato-regua.py (10s)

handoff
  SessionStart[*]                    → sessionstart-ata.sh          (10s)
  PreToolUse[TeamCreate]             → teamcreate-nudge.sh          (10s)
  Stop[*]                            → handoff-completeness-gate.sh (30s)

intent-guard
  UserPromptSubmit[*]                → capture-prompt.sh            (10s)
  PostToolUse[TaskUpdate]            → task-checkpoint.sh           (60s)
  PostToolUse[Edit|Write|MultiEdit|NotebookEdit] → mark-work.sh     (5s)
  Stop[*]                            → delivery-audit.sh            (60s)

lixeiro
  SessionStart[*]                    → sessionstart-orfaos.sh       (20s)
  PostToolUse[Bash]                  → posttooluse-anota.sh         (10s)
  Stop[*]                            → stop-colhe-turno.sh          (20s)
  SessionEnd[*]                      → sessionend-colhe.sh          (30s)

pr-externo                                     ← novo (2026-11-19)
  PreToolUse[Bash]                   → pretooluse-barra-pr-externo.sh (30s)

project-skills   ← o maior do repo; ver §6.1
  SessionStart[*]                    → sessionstart-organism.sh     (10s)
  SessionStart[*]                    → sessionstart-doc.sh          (10s)
  SessionStart[*]                    → sessionstart-plan.sh         (10s)  ← veio do visual
  PreToolUse[Agent]                  → pretooluse-motor-arma.sh     (10s)  ← veio do sovai
  PreToolUse[Bash]                   → pretooluse-espera-com-guarda.sh (5s)   ← veio do sovai
  PreToolUse[Bash]                   → posttooluse-andamento.sh marca  (5s)   ← veio do sovai
  PreToolUse[Grep|Glob|Bash|Agent]   → pretooluse-doc-guard.sh      (10s)
  PreToolUse[Edit|Write|MultiEdit]   → pretooluse-organism-gate.sh  (10s)
  PreToolUse[EnterPlanMode|ExitPlanMode] → pretooluse-plan-gate.sh  (10s)  ← portão único
  PostToolUse[Bash]                  → posttooluse-andamento.sh     (10s)  ← veio do sovai
  PostToolUse[Read]                  → posttooluse-doc-read.sh      (10s)
  UserPromptSubmit[*]                → userpromptsubmit-plan-escape.sh (10s)
  Stop[*]                            → stop-doc-touch.sh            (15s)
  Stop[*]                            → stop-plan-status.sh          (15s)  ← veio do visual

ship
  PreToolUse[Bash]                   → pre-deploy-test-check.sh     (120s)

visual
  Stop[*]                            → stop-anuncio-sem-acao.py     (20s)
```

Observações de arquitetura:

- **`sessionstart-deps.sh` é o primeiro hook COMPARTILHADO — e ele não mora no plugin que o
  executa.** A fonte é `_shared/sessionstart-deps.sh`; a única cópia vendorada vive em
  `plugins/bootstrap/hooks/`, e os outros plugins que registram o hook a alcançam por
  `resolve-plugin.sh bootstrap hooks/sessionstart-deps.sh` — o comando registrado no
  `hooks.json` resolve o caminho e faz `exec bash`, ou sai 0 calado se o `bootstrap` não
  estiver instalado. ⚠️ **Isso torna o `bootstrap` uma dependência SILENCIOSA de todo
  plugin que registra o hook** (quantos: `grep -l sessionstart-deps plugins/*/hooks/hooks.json | wc -l`):
  sem ele, o aviso de dependência externa faltando simplesmente não sai, e nada
  reclama. É fail-open por desenho, e é o preço de não vendorar uma cópia por plugin de um
  script que muda junto.
- **`project-skills` registra o MESMO script em dois eventos opostos.** `posttooluse-andamento.sh`
  roda em `PreToolUse[Bash]` com o argumento `marca` (anota que um comando vai começar) e em
  `PostToolUse[Bash]` sem argumento (fecha a anotação). O nome do arquivo só conta metade da
  história — e o `hook_contract.py` acusa isso como `R6-nome-fora-do-molde` (§11).
- **Mais de um plugin disputa `PreToolUse[Agent]`** (lista: `grep -l '"Agent' plugins/*/hooks/hooks.json`) — `guardrails`, `project-skills`
  (`pretooluse-motor-arma.sh`, herdado do extinto `sovai`) e `gauntlet`. Ver a observação
  sobre `Agent` mais abaixo.
- **A trava do `pr-externo` não sai calada nem quando quebra.** `pretooluse-barra-pr-externo.sh`
  só olha comando que pode abrir PR (o `case` sobre `*pr*create*|*pr*new*|*pulls*|*pull-request*`)
  e entrega o julgamento a `lib/pr_externo.py hook`, que reavalia o dossiê guardado em
  `~/.claude/pr-externo/` e sai `0` segue · `2` barra · `3` pede confirmação. Qualquer outro
  código vira `permissionDecision: "ask"` ao usuário — o motor quebrado nunca libera o PR.
  Teto `MAX_BLOQUEIOS=2` por sessão **e por motivo**; passado ele, a decisão vai ao usuário
  com o motivo. Sem `python3` avisa no stderr e sai 0. Kill-switch `PR_EXTERNO_GATE=0`.
  [confirmado — leitura do script; `bash plugins/pr-externo/hooks/test_pr_externo_hook.sh` →
  *"tudo ok"* neste run]
- **O `dual-git` só INFORMA no harness; a trava dele é hook de GIT.** O
  `sessionstart-avisa-privado.sh` conta, pelo `bin/devgit` do próprio plugin, os arquivos de
  `.claude/` sem commit e os commits sem push do repositório privado (sem buscar o remoto) e
  devolve uma linha em `systemMessage` + `additionalContext`; nunca bloqueia, sai 0 calado fora
  de repositório ou sem privado, e desliga com `DEVGIT_AVISO=0`. A barreira contra vazamento
  no repositório público é o par `git-hooks/pre-commit` + `pre-push`, que `bin/devgit-trava`
  COPIA para a pasta de hooks do git — roda no terminal de qualquer pessoa, fora do Claude
  Code, e por isso não aparece em `hooks.json` nem no `hook_contract.py`. [confirmado —
  cabeçalhos de `sessionstart-avisa-privado.sh` e `bin/devgit-trava`]

- 🔴 **O `bootstrap` NÃO mede mais a forma do relato — os três hooks de `Stop` saíram em
  2026-08-09, a pedido do dono** (`b964df50`, que apaga `stop-prose-ceiling.py`,
  `stop-regua-relato.py` e `stop-forma-relato.py` junto com o
  `.claude/stop-budget.baseline.json`). A divisão que existia era por eixo — volume de prosa,
  bullets, e um juiz que chamava modelo quando a resposta era um relato. **Quem quiser
  entender por que ela foi assim é no histórico que olha, não aqui.** Hoje o plugin registra
  `SessionStart×2` e `PostToolUse×1`, e nada mais [confirmado nesta rodada — o `hooks.json`
  devolve `{'SessionStart': 2, 'PostToolUse': 1}` e `plugins/bootstrap/hooks/` não tem
  nenhum `.py`]. A régua de forma sobrevive **só** como a PORTA descrita no item abaixo; a
  REDE do terminal deixou de existir, e é escolha declarada, não esquecimento.
- `guardrails` é o único que usa `"type": "prompt"` (classificador LLM inline no `hooks.json`,
  sem script) — todo o resto é `"type": "command"`; o total de registros e de scripts é o que
  `python3 scripts/hook_contract.py | head -1` imprime (§2).
- **A régua de forma era cobrada por uma PORTA e uma REDE; hoje só a PORTA existe.** A porta
  (`guardrails/hooks/pretooluse-artefato-regua.py`, PreToolUse `Edit|Write`) nega **escrever**
  `.md`/`.html` com prosa corrida dentro de `.claude/visual/` ou `.claude/reports/` — vê
  arquivo, nunca vê o terminal. O cabeçalho dela registra por que eram duas: *"os dois
  alcançam coisas diferentes e nenhum alcança as duas… ficar com um só deixaria metade do
  requisito sem lastro"* — e essa metade é exatamente a que ficou sem lastro quando a rede
  (`stop-regua-relato.py`) saiu no `b964df50`. **O relato digitado no terminal não é medido
  por mecanismo nenhum hoje**; a régua dele vive no output style, cobrada por leitura. Alcance
  da porta é estreito de propósito: doc, código e config ficam fora, *"a régua governa
  artefato de LEITURA, não todo texto do repositório"*. Kill-switch: `ARTEFATO_REGUA=0`
  (o `REGUA_RELATO=0` virou variável órfã — desliga um hook que não existe).
  **Desde 2026-12-05 a porta tem teto**: depois de `TETO_DEVOLUCOES` recusas na mesma sessão
  a escrita passa, com aviso no stderr — o cabeçalho diz por quê: *"Trava sem teto prende o
  agente num laço de reescrita"*. O contador é um arquivo por sessão em
  `tempfile.gettempdir()/claude-artefato-regua/<session_id>.devolucoes`, e `session_id` fora
  do molde `SESSAO_OK` não conta (a recusa segue sem teto, em vez de cair num arquivo
  compartilhado). [confirmado — `pretooluse-artefato-regua.py:main`, `_contador`;
  `python3 plugins/guardrails/hooks/test_artefato_regua.py` → *"27 checks ok, 0 falhas"*
  neste run]
- **Os plugins que gateiam o `Agent` não concorrem — respondem a perguntas diferentes.**
  Os dois primeiros estão descritos logo abaixo; o terceiro é o `gauntlet`
  (`pretooluse-gauntlet.sh`), que na v0.3.0 deixou de negar sub-agente em bloco e passou a
  negar **só enquanto houver entrega sem veredito** — e, mesmo então, só quem NÃO é o juiz
  da peça pendente. A pergunta é do disco (`fecho_check.py pendentes`), nunca da memória de
  quem despacha, e o crachá que abre a passagem é o marcador `[gauntlet:juiz:<peça>]` no
  prompt do agente. O desenho de infra continua o mesmo do motor de execução contínua: sinal
  por sessão (`ativo-<session_id>`), cap de negações, expiração por idade e fail-open em toda
  borda. O cabeçalho do arquivo registra o motivo, literal: *"a falha que motivou a skill
  inteira foi um orquestrador que leu relatórios de sete construtores e aceitou todos, sem
  lançar juiz nenhum"* — e registra também a mudança de 2026-08-09: *"o dono derrubou a caixa
  fechada… o esquecimento do juiz continua IMPOSSÍVEL, não só proibido"*. **O limite dele
  está declarado desde a v0.4.0** (`references/porque.md` → "Os limites declarados da
  trava"): o crachá é auto-declarado, então ele barra esquecimento e não disfarce — e o
  desarme por excesso de negações, que antes falava só com um log, hoje **avisa na conversa**
  nomeando as entregas ainda sem veredito. **Na v0.5.0 ele ganhou uma segunda pergunta, e
  ela não depende de pendência nenhuma:** despacho de construtor ou de juiz cujo prompt não
  carregue a linha `RÉGUA, NUNCA RECEITA` é negado, porque a regra anti-cópia existia só em
  prosa e não segurou — numa missão real o número medido no alvo virou meta e a obra saiu
  parecida com ele. ⚠️ **CORRIGIDO EM 2026-08-09 — esta doc afirmava que "os três leem sinais
  independentes", e era falso: o motor e o `gauntlet` leem o MESMO arquivo.** Os dois montam
  o caminho igual, `${CLAUDE_CONFIG_DIR:-$HOME/.claude}/andamento/ativo-<session_id>`
  (as atribuições `ESTADO=`/`SINAL=` em `pretooluse-motor-arma.sh` e `RAIZ=`/`SINAL=` em
  `pretooluse-gauntlet.sh`), e o que distingue um do
  outro é a **primeira linha do conteúdo** — `sprint`, `qa-loop` ou `gauntlet`. O gate do
  motor não a lia, então acender a missão do `gauntlet` o armava e proibia o `gauntlet` de
  despachar os próprios juízes. Hoje ele confere o dono antes de negar (`DONO=$(head -n 1
  "$SINAL")`), e a suíte cobre o caso com um check por skill vizinha. A frase antiga
  descrevia isolamento que o código não tinha — **nome de arquivo por sessão isola sessão de
  sessão, nunca skill de skill.** [confirmado —
  `bash plugins/gauntlet/hooks/test_gauntlet_hooks.sh` → *"trava dupla do gauntlet: tudo
  verde"*, com o caso "o juiz da peça pendente passa" ao lado de "construtor novo é negado"]
  ⚠️ **Na v0.8.x a equipe ganhou um sexto papel — o diretor `criativo`, opcional — e ele
  mora fora do alcance da régua anti-cópia.** A tabela de crachás do
  `plugins/gauntlet/skills/gauntlet/SKILL.md` (a tabela papel · nome · marcador) lista seis
  marcadores (`recon`, `decompositor`, `construtor:X`, `juiz:X`, `diretor`, `criativo`); o
  `case` do bloco `RÉGUA, NUNCA RECEITA` em `plugins/gauntlet/hooks/pretooluse-gauntlet.sh`
  casa **dois** deles, `construtor:` e `juiz:`. O despacho do diretor criativo parte sem essa
  conferência,
  e a proibição de ditar medida, cor ou componente existe só na prosa do briefing dele
  (`references/briefings.md`, seção "O diretor criativo") — que é exatamente a forma de
  defeito que fez a trava nascer. A trava de pendência, essa, o alcança: enquanto houver
  entrega sem veredito, só o crachá do juiz da peça pendente abre a passagem, e o `criativo`
  é negado como qualquer outro agente. [confirmado — leitura do `case` no script e da tabela
  na skill]
  ⚠️ **Quem decide se ele nasce é campo no disco, e nenhum programa o lê.** A abertura grava
  `criativo: true/false` no `rito.json` da missão — é o que sobrevive ao `/clear` e ressuscita
  com ela —, mas `fecho_check.py:erros_do_rito` só cobra os cinco campos obrigatórios do rito;
  `criativo` não aparece em nenhum `.py` do plugin (`grep -n 'criativo' plugins/gauntlet/lib/*.py`
  devolve vazio neste run). É contrato de skill, não de motor: rito sem o campo entra verde.
  O que o SKILL.md fixa é *quando* o campo nasce — a oferta **para o turno** por
  `AskUserQuestion`, antes de qualquer despacho, e `false` vale para a missão inteira: o papel
  é de nascença, porque quem chega depois do primeiro veredito não dirige gosto, só assiste.
  ⚠️ **Na v0.9.x a parada trocou de sinal, e agora é o MOTOR que a cobra.** O veredito passou
  a exigir `impressionado` (true/false) e a `frase` de gente; aprovar sem `impressionado: true`
  é recusado, `marginal` deixou de fechar peça com rodada sobrando no `orcamento`
  (`fecho_check.py:erros_do_fecho` nomeia a peça e manda propor caminho novo), e campo
  malformado (lista/objeto onde se espera texto) recusa com mensagem em vez de estourar
  [confirmado — `python3 plugins/gauntlet/lib/test_fecho_check.py` → *"tudo verde"*, com os
  casos "marginal com rodada sobrando é recusado" e "aprovou sem estar boquiaberto"]. **A
  mesma barra vale no CONJUNTO**: o `diretor.json` também exige `impressionado: true` e a
  frase, senão a missão não fecha — sem isso a barra fatiada voltava pela última porta, com
  cada peça boquiaberta e o conjunto passando "no nível do alvo" [confirmado —
  `grep -c 'diretor aprovou o conjunto sem declarar' plugins/gauntlet/lib/fecho_check.py`
  → 1]. A SKILL.md encolheu junto (`wc -l` → 116, contra 349 na v0.8.x): a ambição abriu o
  arquivo, a história migrou para `references/porque.md`, e a lista das seis armadilhas virou
  uma linha dura cada.
  ⚠️ **O que a v0.9.1 tentou e a v0.9.2 desfez: exigir `orgulho` do construtor na entrega.**
  Fazer o autor declarar o que o orgulha e recusar a entrega sem isso contraria a linha que a
  própria skill cita como fonte — *"never let the builder grade itself"* —, e o campo não tinha
  leitor: o juiz é proibido de receber alegação de construtor e o diretor não o lê. Hoje ele é
  aspiração escrita no briefing, nunca contrato [confirmado —
  `grep -c 'não declara .orgulho' plugins/gauntlet/lib/fecho_check.py` → 0, e o caso da suíte
  virou *"entrega sem `orgulho` fecha normalmente"*]. **Régua durável: campo obrigatório sem
  leitor é papelada, e autoavaliação do autor não substitui crítico.**
  ⚠️ **Na v0.10.0 o número deixou de ser cidadão do rito e virou opt-in do dono.** A skill
  nasceu para uma disputa subjetiva (*"mais foda que o alvo"*) e vinha convertendo isso em
  régua medida — o contrato do reconhecimento em `references/briefings.md` **pedia** um campo
  `numero` por eixo, e a receita de sonda mandava colher quadros, bytes e tempo em toda
  rodada. O campo saiu do contrato (o eixo é `nome + gesto + registro`, e a prova é o print),
  e entrou no rito o campo opcional `metricas` — a única porta por onde medida entra em
  julgamento. **A trava deixou de morar só no juiz, que era o último elo**: sem `metricas` no
  rito, `fecho_check.py:_erros_do_veredito` recusa veredito cujo `gap` ou `frase` traga medida,
  e a mesma conta roda no `diretor.json` [confirmado —
  `grep -c 'julga por MEDIDA' plugins/gauntlet/lib/fecho_check.py` → 2, e a suíte tem o
  contraditório *"o MESMO gap passa quando o dono forneceu `metricas`"*]. A expressão que
  cobra é a mesma que já recusava medida em nome de eixo (`MEDIDA_NO_NOME`), agora usada nos
  dois pontos. **Régua durável: trava no último elo chega tarde — quando a contaminação
  alcança quem julga, ela já passou pelo rito, pelos briefings e pelas pranchas do dono.**
  ⚠️ **Reusar a expressão nos dois pontos custou uma correção na 0.10.1, e o motivo é de
  natureza, não de descuido: ela foi escrita para NOME DE EIXO — texto curto e nomeado — e
  passou a rodar sobre PROSA de veredito.** Em prosa, `em` e `s` soltos são português, não
  unidade: *"1 em cada 3 cartões repete o mesmo gesto"* é juízo de olho legítimo e era
  recusado como julgamento por medida, travando o fecho até alguém reescrever a frase do
  juiz. E a lista de unidades, herdada do domínio CSS, parava em `kB` — *"a nossa pesa 4 MB"*
  e *"carrega em 2 min"* passavam batidos, que é exatamente o material de que a régua de 18
  medidas era feita. Hoje letra ambígua só vale colada no dígito (`32em`, `3s`) e a lista
  alcança `MB`, `GB` e `min` [confirmado — `python3 plugins/gauntlet/lib/test_fecho_check.py`
  → *"tudo verde"*, com os casos *"gap de olho com 'N em ...' NÃO é confundido com medida"*,
  *"julgamento por peso em MB é pego"* e *"julgamento por tempo em minutos é pego igual"*].
  **Régua durável: expressão calibrada para identificador reusada em texto livre erra dos
  dois lados — reprova o legítimo e deixa passar o que devia pegar. Reuso de padrão exige
  reconferir o VOCABULÁRIO do novo campo, não só o intuito.**
  ⚠️ **Na v0.13.x o plugin ganhou o cobrador que faltava: o teto de crédito de IA
  generativa, por TIPO.** A origem é uma perda medida na conta do dono (2026-08-11): uma
  disputa com gerador no arsenal consumiu 1.183 créditos em dois dias, e a autópsia da
  conta mostrou que 23 vídeos custaram 1.018 deles (86%) contra 165 de 30 imagens — um
  vídeo custa o que quinze imagens, então teto único morre em três vídeos sem gerar
  imagem nenhuma. Até ali a única proteção era uma frase no briefing pedindo economia, e
  `fecho_check.py` não conhecia a palavra crédito: a mesma classe de furo que criou a
  skill, com a lei da casa já escrita ao lado (**recurso novo entra com o programa que o
  cobra**). O campo `gasto` do rito é exigido sempre que houver `arsenal`, e é essa recusa
  que faz a pergunta ao dono acontecer em toda abertura em vez de depender da memória de
  quem orquestra [confirmado — `python3 plugins/gauntlet/lib/test_fecho_check.py` →
  *"tudo verde"*, com *"missão com arsenal e SEM teto de gasto não abre"*]. O consumido
  sai da DIFERENÇA DE SALDO lida do provedor, nunca da soma das estimativas — a conta tem
  estorno —, e a separação vídeo/imagem vem do catálogo da conta, que declara o tipo de
  cada modelo com o mesmo nome que aparece nas transações. **Quem fala com a rede é só a
  aferição**: o fecho e o mapa leem a última leitura gravada, porque conferidor que
  depende de rede não é determinístico e esta suíte roda em três sistemas sem conta
  autenticada em nenhum.
  ⚠️ **Cinco rodadas de revisão sobre esse cobrador não convergiram, e o motivo é a régua
  que fica.** As rodadas renderam 3 · 8 · 4 · 3 · 4 achados, sempre com pelo menos um
  alto, e a maioria dos altos das três últimas foi **criada pelo conserto da rodada
  anterior** — o gate de regressão não pegava nenhum, porque gate só cobre o que a suíte
  já conhece e conserto novo nasce fora dela. O mesmo defeito de tipo foi consertado
  quatro vezes (na validação, na impressão, na leitura do disco) antes de ser consertado
  onde sempre esteve: **na entrada**. A suíte foi de 116 para 163 casos no processo
  [confirmado — `grep -c '^  ok'` na saída da suíte].
  O do `guardrails` é o classificador LLM e existe pra **proteger** Agent Teams: ele nega
  sub-agente avulso **quando o prompt pede Agent Teams**, e libera explicitamente *"tarefa
  one-off sem team_name"*. O terceiro é o do `project-skills`
  (`hooks/pretooluse-motor-arma.sh` — o antigo `pretooluse-sovai-motor.sh`, que veio junto na
  fusão), e nega **todo** disparo de sub-agente enquanto a missão de execução contínua estiver
  armada, porque ali o motor é a tool `Workflow`. A distinção importa: a SKILL afirmava que o
  guard do `guardrails` a protegia, e a regra 3 dele fazia o oposto — prosa descrevendo
  mecanismo ausente não dá erro. ⚠️ **O nome do arquivo mudou, o do ESTADO não**: o sinal
  segue em `~/.claude/andamento/ativo-<session_id>` (a atribuição `ESTADO=` no script), com cap de
  3 negações e kill-switch `SPRINT_GATE=0` — renomear o caminho de estado invalidaria os sinais
  de sessões vivas. [confirmado — `bash plugins/project-skills/hooks/test_motor_gate.sh`
  → `OK (26 checks)` neste run — acopla-ok: é a saída literal do comando na mesma linha]
- **O `AskUserQuestion` é gateável** (`guardrails/hooks/askq-humanize.sh`). O contrato de gate
  está escrito no cabeçalho do próprio arquivo, copiado literal: *canal* `permissionDecision:"deny"`
  em JSON no stdout com exit 0; *cap* 3 devoluções por sessão; *desligar* `ASKQ_GATE=0`;
  *fail-open* sem `jq`, sem `python3`, sem `session_id` ou sem o lint → exit 0 calado. O hook
  **não reescreve** a pergunta — devolve a lista do que faltou e o modelo reescreve. [confirmado
  — leitura do cabeçalho]
- **O `ExitPlanMode` tem UM respondente só, e os outros dois viraram peças chamadas por ele.**
  Eram três registros independentes (`visual`, `intent-guard`, `project-doc`), cada um
  devolvendo o próprio bloqueio — três recusas encadeadas pro mesmo plano, cada uma paga em
  turno. Hoje quem se registra no evento é `project-skills/hooks/pretooluse-plan-gate.sh`, e
  ele **chama** os outros dois **por nome de plugin** via `resolve-plugin.sh`, na ordem
  pedido → doc → página, repassando o mesmo payload no stdin. Quem responder `deny` primeiro
  fecha o portão. [confirmado — `python3 scripts/hook_contract.py --responde ExitPlanMode`
  devolve `TOTAL: 1`, e o laço `for PECA in "intent-guard hooks/plan-gate.sh" "visual
  hooks/pre-exitplan-visualize.sh"` está no corpo do gate]
  ⚠️ **Fail-open é POR PEÇA, não pelo portão**: plugin ausente na máquina (ou script
  ilegível) é `continue`, então cada guarda que existir roda e quem não existir simplesmente
  não cobra — o portão nunca cai inteiro por causa de uma peça. Kill-switch da orquestração:
  `PLAN_PORTAO_UNICO=0` (desliga só a chamada às peças; o gate de doc continua).
  [confirmado — `bash plugins/project-skills/hooks/test_portao_unico.sh` → *"6 passou · 0
  falhou"* neste run]
- **Marcar-se como "só aviso" é declaração, não inferência.** O `conformance.py:check_hooks_duplicados`
  reconhece o comentário literal `# conformance: default-warn` no script, e hoje há **exatamente
  um** no repo: `plugins/graphify-guard/hooks/pretooluse-graphify-guard.sh`, com a justificativa
  colada na mesma linha — *"o caminho de deny existe, mas só com `GRAPHIFY_DENY=1`"*. A suíte
  `test_graphify_guard.sh` trava a marca com `grep -c`, pra ela não sumir num refactor.
  [confirmado — `grep -rn "conformance: default-warn"` neste run devolve o script + a linha do teste]
- Kill-switches por env var, todos copiados literal dos arquivos: `PLAN_PORTAO_UNICO`, `PLAN_DOC_GATE`,
  `DOC_GUARD_GATE`, `ORGANISM_GATE`, `DOC_TOUCH_SUGGEST`, `VISUAL_GATE`, `PLAN_STATUS`,
  `PLAN_NUDGE`, `SHIP_GATE`, `LINT_GATE`, `ASKQ_GATE`, `SCOPE_COP_GATE`, `BRANCHES_GATE`,
  `GRAPHIFY_GATE`, `GRAPHIFY_DENY`, `HANDOFF_GATE`, `PROSE_CEILING`, `FORMA_RELATO`,
  `ARTEFATO_REGUA`, `REGUA_RELATO`, e dos dois plugins novos `PR_EXTERNO_GATE` e
  `DEVGIT_AVISO`.
  [confirmado — `grep -rhoE` sobre `plugins/`, `scripts/` e `_shared/` neste run, mais leitura
  direta dos dois `.py` do bootstrap, cujos nomes não aparecem em forma `${…}`; os dois novos
  lidos nos cabeçalhos dos hooks nesta passada]
- Diagnóstico de hook: `claude plugin details <nome>@pedro-plugins` mostra `Hooks (N)`. É o
  único jeito de saber se o `hooks.json` foi carregado — `claude plugin validate` passa mesmo
  com o arquivo no lugar errado. [relatado — regra registrada no `CLAUDE.md` do repo; não
  reexecutada nesta sessão]
  ⚠️ **`N` conta EVENTOS, não scripts, e a linha os nomeia.** O `visual` mostra
  `Hooks (3)  SessionStart, Stop, PreToolUse` tanto com um hook de `Stop` quanto com dois —
  o número não distingue. Para provar que um hook NOVO subiu, compare o `hooks.json` dentro
  de `~/.claude/plugins/cache/<marketplace>/<plugin>/<versão>/` com o do repositório.
  [confirmado — 2026-08-02, ao publicar o segundo hook de `Stop` do `visual`]
- ⚠️ **O que roda é uma CÓPIA em cache, chaveada por número de versão**, em
  `~/.claude/plugins/cache/…/<versão>/` — nunca o diretório de trabalho, mesmo com o
  marketplace apontando para um diretório local. Corrigir um arquivo **depois** do bump
  deixa o cache congelado no estado intermediário, e `plugin update` não tem número novo
  para buscar: o conserto exige outro bump. [confirmado — 2026-08-02, o `hooks.json` de
  `visual 1.14.0` ficou com o registro anterior ao ajuste; resolvido em 1.14.1]

### 6.1 O gate de plano (project-skills) — decisão de arquitetura

**Plano não nasce sem documentação.** Dois hooks e um helper compartilhado implementam isso —
todos em `plugins/project-skills/hooks/`, desde a fusão que extinguiu o `project-doc`.

**`pretooluse-plan-gate.sh`** (matcher `EnterPlanMode|ExitPlanMode`) acumula DOIS papéis, e
é importante não confundi-los: em `ExitPlanMode` ele é primeiro o **portão único** que chama
as peças do `intent-guard` e do `visual` (bloco `PORTÃO ÚNICO DE ExitPlanMode`, antes de
qualquer coisa própria); depois disso, e em `EnterPlanMode` desde a primeira linha, ele é o
gate de doc descrito abaixo. Saídas do gate de doc, copiadas do cabeçalho e do corpo:

- **A — projeto sem documentação nenhuma** (nem `CLAUDE.md`, nem a casa da doc — o gate pergunta ao resolvedor `casa_da_doc`, cascata `docs/` → `.claude/docs/`, desde `05ed2a38`):
  `permissionDecision: "deny"` **sempre**, sem cap, mandando rodar `/start` (o nome curto que a
  skill ganhou ao mudar para o `project-skills` — `grep -n '/start' …plan-gate.sh`). Comentário
  literal: *"Decisão de projeto (2026-07-26): nega sempre, a não ser que o usuário verbalize
  que é para ignorar. Por isso NÃO há cap de nudges aqui."*
- **B — tem doc, mas não foi lida nesta sessão**: `deny` com cap (`MAX_NUDGES=3`), reusando o
  sentinel `/tmp/claude-doc-guard-${SESSION}-${PHASH}` que o `posttooluse-doc-read.sh` escreve.
  Um `Read` em `.claude/docs/*.md`, no índice `.claude/CLAUDE.md`, num `CLAUDE.md` de raiz ou em qualquer arquivo da casa `docs/` libera — são os padrões que `posttooluse-doc-read.sh` casa; `docs/` só vale quando `casa_da_doc` a aponta como a casa daquele projeto (`src/docs/` não libera).
- **C — tem doc e já foi lida**: `exit 0`, silêncio.
- **Quarto caminho: `CLAUDE.md` escrito à mão sem a casa da doc** não cai no caso A (que
  negaria pra sempre com uma mensagem falsa) — vira caso B com cap próprio (`[ "$C" -ge 3 ]`)
  e oferece `/start` + `/doc` depois do plano.

**`userpromptsubmit-plan-escape.sh`** (UserPromptSubmit) é o **escape verbal**. Hook não lê a
conversa, então quem ouve a frase é este, e ele grava o sentinel
`/tmp/claude-plan-gate-escape-${SESSION}-${PHASH}` que o gate honra. Tokens copiados do arquivo:

- Libera: `--sem-doc` · `#sem-doc` (garantidos, inequívocos), ou imperativo + doc
  (`ignora/pula/dispensa/desconsidera/esquece a doc`, `segue sem doc`, …).
- Revoga: `--com-doc` · `exige a doc`.
- Três armadilhas travadas por regex, comentadas no arquivo: fronteira de palavra obrigatória
  (`B='(^|[^[:alnum:]])'`, senão *"estava sem documentação"* liberava), `EXTERNAL_RE` (doc **de
  terceiro** — "ignora a doc DO React" — não libera o gate do projeto), e **ambiguidade resolve
  pro lado seguro** (casou os dois ⇒ não libera; quem quer liberar usa `--sem-doc`).
- Quarta armadilha, de 2026-11-11: o acento da palavra *documentação* vai por **alternância**
  `(ç|c)(ã|a)`, nunca por colchete `[çc][ãa]` — no Git Bash do Windows o `grep` roda em locale
  C, onde `ç` e `ã` são dois bytes e o colchete vira conjunto de bytes soltos, então *"pula a
  documentação"* não casava e o escape nunca liberava (comentário literal sobre `DOC=` no
  arquivo).

**`lib-project-root.sh`** existe por um motivo cirúrgico, copiado do arquivo:

- O `PHASH` (`cksum` da raiz) é a chave dos sentinels em `/tmp`. Se dois hooks derivarem a
  raiz de formas diferentes, geram chaves diferentes e o sentinel de um nunca é visto pelo
  outro — falha silenciosa.
- `git rev-parse --show-toplevel` devolve o caminho **físico** (`/private/var/…`), enquanto
  `posttooluse-doc-read.sh` recorta a **string** do `file_path` (`/var/…`); no macOS isso são
  hashes diferentes.
- **Regra dura do arquivo, literal: "NUNCA canonicalize (nada de `git rev-parse`, `realpath`,
  `pwd -P`)"** — a única normalização permitida é tirar a barra final, porque `/a/b` e `/a/b/`
  também dão `cksum` diferente.

A ordem de `project_root()` é deliberada:

1. Ancestral com `CLAUDE.md`/`.claude/CLAUDE.md` — casa o PHASH de quem escreve o sentinel de
   leitura.
2. Só depois, marcador de projeto (`.git`, `package.json`, `pyproject.toml`, `Cargo.toml`,
   `go.mod`, `.claude`) — cobre o caso "projeto sem documentação nenhuma", onde só importa
   gate e escape concordarem entre si.

As duas subidas de diretório param no **ponto fixo** (`up=$(dirname "$walk"); [ "$up" =
"$walk" ] && break`):

- No Windows, `dirname` de `C:/` devolve `C:/`; o caminho nunca vira `/`.
- Sem o ponto fixo, o laço girava para sempre num projeto sem marcador — travava a sessão no
  hook real e pendurava a suíte no CI.
- [confirmado — diff de 2026-11-11 em `lib-project-root.sh`; a classe é cobrada por
  `scripts/test_hooks_subida_termina.py`]

**Fail-open só na borda de infra**: sem `jq`, sem raiz resolvível, ou com `doc-detect.sh`
ilegível → `exit 0`. Essa última guarda está comentada no arquivo como achado de revisão: sem
ela, um `chmod 000 doc-detect.sh` fazia um projeto **totalmente documentado** cair no caso A e
ser negado sem cap.

Suítes dedicadas: `plugins/project-skills/hooks/test_plan_gate.sh` (o gate de doc) e
`plugins/project-skills/hooks/test_portao_unico.sh` (a orquestração das peças) — a contagem
de checks de cada uma é a última linha que ela imprime (§13).

## 7. A engine compartilhada vendorada (`_shared/`)

`_shared/` cresceu de seis para **trinta e dois** arquivos-fonte [confirmado — `ls -1 _shared/`
neste run, fora o `__pycache__`], e a natureza do que mora ali mudou: não é só código Python,
é **shell de hook e texto de skill**.

```bash
ls -1 _shared/ | grep -v __pycache__      # a lista de hoje, sem cravar nome nenhum aqui
```

Quatro famílias, pelo que cada uma resolve:

- **Motores Python** — `collect_engine.py`, `regua_texto.py`, `padroes_vazamento.py`,
  `r8_tiers.py` (+ os dados `r8-tiers.json` e a vista `r8-tiers.md`).
- **Shell de hook** — `hook-json.sh` (o protocolo de saída), `lib-tmpdir.sh` (temporário por
  sessão), `resolve-plugin.sh` e `resolve-dir.sh` (achar um plugin irmão / o diretório de
  saída), `green-cache.sh`, e `sessionstart-deps.sh` (o hook compartilhado de §6).
- **Texto de skill** — `regua-de-pergunta.md`, `contrato-familia.md`,
  `antipadroes-de-teste.md`, `dimensoes-de-revisao.md` (o tripé da revisão, hoje com três
  consumidores: `qa-loop`, `sprint` e — desde 2026-08-13 — `plan`, que julga o PLANO pelos
  mesmos três pés antes de existir código). ⚠️ **Isto é novo e é o que mais muda o custo de release**: antes
  o vendoring espalhava só programa; agora espalha **instrução lida pelo modelo**. Corrigir
  uma frase da régua de pergunta hoje exige bump em cada plugin que a vendora (quantos:
  `sed -n '/^SPECS=(/,/^)/p' scripts/sync-shared.sh | grep -v '^ *#' | grep '::regua-de-pergunta.md' | cut -d/ -f2 | sort -u | wc -l`).
- **Suítes da própria fonte** — a lista de hoje é `ls -1 _shared/test_*.py`, que neste run
  devolve seis; a mais nova é `test_bash_posix.py` (2026-11-11, junto com o conserto em que o
  `bash_posix` deixou de escolher o diretório corrente).

⚠️ **O conjunto mais novo atravessa três dessas famílias de uma vez: a CASA DA DOC**
(commitada em `b67cf1c5`, 2026-08-20):

- **O que é:** o contrato em `casa-da-doc.md`, o resolvedor nas duas linguagens
  (`casa_da_doc.py`, `lib-casa-da-doc.sh`) e a suíte da fonte.
- **A regra:** quem precisa do caminho da documentação **pergunta ao resolvedor** em vez de
  cravar a pasta — `docs/` na raiz primeiro, `.claude/docs/` só como retrocompatibilidade. A
  doc deste repositório já desceu para `docs/` na raiz (commit `73546779`, 2026-08-20).
- **Duas cópias em `project-skills`** porque hook não enxerga o `lib/` do plugin no cache do
  harness.
- ⚠️ **A suíte da fonte também cobra PRESENÇA da premissa nas skills que decidem onde a doc
  nasce** (2026-08-20):
  - o cardápio da família e a pauta de concepção precisam dizer que a doc visível nasce em
    `docs/` na raiz e que o segredo mora em `.claude/secrets/`, fora do git;
  - e precisam **apontar** para `_shared/casa-da-doc.md` em vez de recopiar a prosa, que é o
    drift que a própria premissa proíbe.
  - [confirmado neste run — `python3 _shared/test_casa_da_doc.py` → `38 passou · 0 falhou`]
- ⚠️ **Desde 2026-11-11 `casa_da_doc.py:casa` recusa as `partes` que sairiam da casa**:
  - parte absoluta, com letra de unidade ou com um segmento `..` levanta `ValueError`;
  - o motivo: as partes às vezes vêm de um campo de documento do repositório (o `anexo-de`
    de um sidecar);
  - barra interna (`sub/arq.md`) continua valendo.
- ⚠️ **O resolvedor deixou de ser promessa: hook e motor já o consomem.**
  - O gate de plano faz source de `lib-casa-da-doc.sh` e pergunta `casa_da_doc` antes de
    decidir (o `. "$SCRIPT_DIR/lib-casa-da-doc.sh"` no topo de `pretooluse-plan-gate.sh`).
  - `doc_load.py` e `pattern_check.py` importam `casa_da_doc.py` no topo em vez de cravar
    `docs/` (`from casa_da_doc import casa` nos dois).
  - Quem menciona `casa_da_doc` deixou de ser só o `project-skills`: o pente fino de
    2026-08-21 vendorou uma cópia em `plugins/handoff/lib/`. O extrator de
    ata cravava `.claude/docs/` e, em projeto com a doc já em `docs/` na raiz, listava toda
    etapa de concepção como ausente (`extract_ata.py:estado_etapas` hoje importa
    `casa_da_doc.py` e pergunta à cascata).
  - A lista de quem menciona sai de `grep -rl casa_da_doc plugins` (**24** arquivos neste run):
    os de `project-skills` e `handoff`, mais o retrato
    `plugins/bootstrap/config/plugin-scripts.baseline.json`, que só LISTA o script para o
    allow por script do §10, não o importa.

O porquê do vendoring, copiado do cabeçalho de
`scripts/sync-shared.sh`: *"o Claude Code isola plugins na instalação — só `plugins/<nome>/`
vai pro cache, sem variável cross-plugin. O código compartilhado é COPIADO antes do commit
(o 'build' deste monorepo). Fonte-da-verdade = `_shared/`; as cópias nos plugins são
derivadas."*

O mapa `SPECS` (linhas `"destino::arquivo"`) ficou grande demais pra caber colado aqui sem
virar cópia que defasa. Leia-o na fonte, e meça-o assim:

```bash
sed -n '/^SPECS=(/,/^)/p' scripts/sync-shared.sh                       # o mapa inteiro
sed -n '/^SPECS=(/,/^)/p' scripts/sync-shared.sh | grep -c '::'        # nº de cópias
sed -n '/^SPECS=(/,/^)/p' scripts/sync-shared.sh | grep '::' \
  | sed 's/.*"\(.*\)::.*/\1/' | sort -u | wc -l                        # nº de pastas
```

O mapa de hoje, medido pelos comandos acima:
- **118 cópias, em 47 pastas de destino, de 32 arquivos-fonte** — contra 19 cópias em 14 pastas na passada anterior; os dois comandos acima devolvem `118` e `47`. <!-- acopla-ok: os dois comandos que produzem os números estão no bloco imediatamente acima; "19" é narrativa histórica -->
- A cópia mais nova é `lib-casa-da-doc.sh` no `archify` (2026-12-05, pasta que já existia): a skill passou a resolver o destino da documentação viva pela casa da doc.
- Antes dela, `lib-lar-fingido.sh` no `dual-git` (2026-11-13, pasta nova: `plugins/dual-git/lib/`); antes dela, `regua_texto.py` no `sec` (2026-10-24, pasta nova).
- Antes disso o salto foi de 113 para 115 cópias (45 pastas nas duas). <!-- acopla-ok: narrativa do salto medido na rodada; os comandos que produzem os números estão no bloco acima -->
- As **duas** cópias desse salto são do pente fino de 2026-08-21: `casa_da_doc.py` no `handoff` (o extrator passou a resolver a casa da doc pela cascata) e `resolve-dir.sh` no `fallow` (a réplica em Python virou reserva da cópia vendorada).
- A rodada anterior tinha trazido o classificador do **grão de módulo** (`grao-de-modulo.py`), vendorado em `archify` e no `doc-touch`.
- A rodada anterior tinha trazido a família da **casa da doc** (`casa_da_doc.py` + `lib-casa-da-doc.sh`), o resolvedor único de onde mora a documentação.
- A família do **lar fingido** (F4.3) é a receita única de fingir o HOME em teste (`lar-fingido.md` + `lar_fingido.py` + `lib-lar-fingido.sh`, com cobrador próprio). Nasceu em `_shared/` e foi vendorada em todo consumidor que fingia o lar à mão, cada um do seu jeito e três deles quebrando no Windows.
- Ela segue vendorada em cada consumidor (quantas cópias: `sed -n '/^SPECS=(/,/^)/p' scripts/sync-shared.sh | grep -v '^ *#' | grep -c 'lar.fingido\.'`), a última em `plugins/dual-git/lib/`.

Os quatro maiores contribuintes, todos vendorados por consumidor:
`resolve-plugin.sh` (18), `regua_texto.py` (12), `hook-json.sh` (12), `lib-tmpdir.sh` (11).

⚠️ **Esses quatro números e os dois de cima deixaram de ser promessa: viraram teste.**
`scripts/test_doc_vendoring_counts.py` reparseia o `SPECS` do `sync-shared.sh` e cobra as
frases literais deste parágrafo e da linha de `sync-shared.sh` em §3 — se um destino entrar
no mapa e ninguém tocar aqui, a suíte reprova [confirmado —
`python3 scripts/test_doc_vendoring_counts.py` nesta passada imprime `ok`]. Quem mais abre
o arquivo real desta doc num teste se lê sem cravar lista aqui:
`grep -rl 'architecture\.md' scripts plugins _shared .claude/hooks`.

⚠️ **A conta de release quadruplicou, e a razão é estrutural.** O que antes era "seis motores
copiados para quem consome" virou "a infraestrutura de hook inteira copiada para todo plugin
que tem hook". Uma correção em `hook-json.sh` é hoje **doze publicações**, não uma — o
`handoff` entrou na lista nesta rodada [confirmado —
`find plugins -name hook-json.sh | wc -l` devolve `12` neste run].

⚠️ **`resolve-plugin.sh` — o mais vendorado — deixou de varrer o cache inteiro em 2026-11-11**:

- **Por quê:** quem chama EXECUTA o que volta (`exec bash` no `SessionStart` do
  `sessionstart-deps.sh`, `exec_module` no `plan_state`).
- **O furo:** a terceira tentativa era `cache/*/<nome>/*/<rel>` — qualquer marketplace, versão
  mais alta —, então um plugin homônimo de outro marketplace virava código rodando com os
  privilégios do usuário.
- **Hoje:**
  - as três tentativas só aceitam o marketplace cravado em `MERCADO="pedro-plugins"` (a suíte
    da fonte o confere contra o `marketplace.json`);
  - a raiz de `CLAUDE_PLUGIN_ROOT` é resolvida por `pwd -P` antes de escolher irmão;
  - entre versões vale a que `installed_plugins.json` registra (sem registro, a mais alta
    entre pastas cujo nome É versão, por `escolhe_versao`);
  - nome ou caminho fora do molde (absoluto, com `..`, curinga) sai com **2** — o 3 continua
    sendo "não achei".
- [confirmado — cabeçalho e validação de argumentos do arquivo;
  `bash _shared/resolve-plugin.sh lixeiro ../x` → `caminho inválido (só relativo, sem '..')`,
  `rc=2`, e `python3 _shared/test_resolve_plugin.py` → `OK (59 checks)` neste run]

É um mapa explícito, não "todos os arquivos em todos os consumidores", porque consumidores
diferentes vendoram arquivos diferentes. `--check` não copia: roda `cmp -s` e sai 1 com
`DRIFT: …` se alguma cópia divergir. Verificado neste run:

```
$ bash scripts/sync-shared.sh --check
OK: cópias vendored idênticas a _shared/
```

**`journal.py` NÃO é vendorado** — só `collect_engine.py` é. [confirmado — o `SPECS` acima e
`find plugins -path '*/lib/*.py' -name journal.py`, que devolve uma linha só,
`plugins/project-skills/lib/`]

### 7.1 `collect_engine.py` — a camada de coleta

Concentra tudo que é mecânica de transcript, **sem nenhum julgamento de LLM**:

- **Resolução de workspace** — `resolve_project_root()` sobe até o 1º ancestral que é fronteira
  de projeto. `WORKSPACE_FILES` (copiado literal) = `pnpm-workspace.yaml`, `turbo.json`,
  `nx.json`, `lerna.json`, `go.work`; `MODULE_CONTAINERS` = `apps`, `packages`, `services`,
  `libs`, `modules`. `detect_modules()` + `_module_candidates()` varrem os containers com poda
  backend/frontend.
- **`infer_scope()`** — projeto-raiz dos arquivos editados; devolve `from_edits` e
  `project_root_is_boundary` justamente pra skill saber quando o destino foi chutado pelo cwd
  e precisa de confirmação humana. ⚠️ **Desde 2026-11-14 a contagem de edições deixou de ser
  o primeiro critério**: quem conserta a ferramenta edita mais nela do que no projeto que pediu
  o conserto (medido no handoff do `dual-git`: 24 edições no marketplace, 3 no projeto da
  missão, e o handoff caiu no marketplace). A ordem hoje é o projeto do cwd, depois o único
  editado com plano `active` em `.claude/plans/` (`_tem_plano_aberto`), e só então a contagem
  — que, quando decide, liga `project_ambiguous` para a skill perguntar.
- **Descoberta de transcript** — `discover_transcript()` em 3 níveis: `session_id` explícito
  (determinístico, o nome do `.jsonl` **é** o session_id) → sentinel por cwd → `.jsonl`
  mais recente do cwd. ⚠️ **O sentinel saiu do temporário compartilhado em 2026-11-11**: ali
  outro usuário local previa o nome e plantava o ponteiro. Hoje ele mora em
  `<CLAUDE_CONFIG_DIR ou ~/.claude>/handoff/claude-ata-session-<sha1(cwd)[:12]>`
  (`sentinel_path`) e só vale depois de `_le_sentinel` conferir arquivo comum (não symlink),
  dono e modo sem escrita de grupo/outros (só no POSIX), `transcript_path` existente DENTRO
  de `projects/` (comparado por componente, não por prefixo) e `session_id` no formato de id —
  senão vale o nome do `.jsonl`, e só cai se esse nome também não tiver formato de id. `discover_all_transcripts()` faz pré-filtro por nome-de-slug e só então
  abre o arquivo pra confirmar o `cwd` real — evita abrir centenas de transcripts à toa.
- **`collect()`** — itens crus por record; marca `gate: True` só no que é fala do humano. Fala
  dentro de rejeição de tool só conta quando o texto ABRE como a mensagem do próprio harness
  (`_REJEICAO_RE`, 2026-11-11): saída de ferramenta que por acaso contém *"the user said:"*
  não vira fala do dono.
- **`finding_id(text, raw_kind)`** = `sha1(texto completo normalizado + kind)[:16]`. Usa o texto
  **inteiro**, não a âncora truncada — duas falas com o mesmo prefixo colidiriam e a 2ª sumiria
  do journal.

Tolerância a falha explícita: `read_jsonl` usa `errors="replace"` e pula linha JSON corrompida
sem derrubar a rodada.

### 7.2 `green-cache.sh` — cache de suite verde

Registro compartilhado de "a suite passou verde **neste estado exato da árvore**". Feito pra
ser `source`ado. Consumidores nomeados no cabeçalho: Fase Gate do `qa-loop` (grava), `ship §2.5`
(consulta+grava) e o hook `pre-deploy-test-check.sh` do `ship`.

Semântica não-negociável, copiada do cabeçalho:

- Fail-open na direção **segura**: qualquer erro → MISS → a suite roda.
- **Gate vermelho NUNCA grava.**
- Chave = tree-hash do git **incluindo untracked**, via `GIT_INDEX_FILE` temporário +
  `read-tree HEAD` + `add -A` + `write-tree`. `git stash create` e `HEAD + diff` não servem:
  ignoram untracked → falso HIT.
- TTL de 24h **por linha** (epoch gravado no registro, não mtime do arquivo — um mark novo não
  pode ressuscitar registro vencido). Prune de arquivos >7d no mark.

Env vars, copiadas literal: `GREEN_SUITE_DIR` (default `$HOME/.claude/green-suite`) e
`GREEN_SUITE_TTL_SECS` (default `86400`). API: `green_tree_hash`, `green_cache_check`,
`green_cache_mark`; scope é `"full"` ou `"app:<nome>"`, e `full` satisfaz qualquer consulta.

### 7.3 `r8-tiers.json` + `r8_tiers.py` — o contrato de tier virou DADO

Contrato único de "que modelo/effort em cada etapa", compartilhado pelos dois motores
(`/sprint` decompõe→executa→revisa; `/qa-loop` revisa→planeja→conserta — as duas skills hoje
moram em `plugins/project-skills/skills/`). **É tudo Opus** — o
modelo saiu da equação e só o `effort` varia por etapa.

⚠️ **Desde 2026-08-03 a fonte da verdade é o JSON, não o markdown.** O `r8-tiers.md` passou a
ser **gerado** (`r8_tiers.py render`) e **nenhum SKILL.md carimba o valor** — a casca lê o JSON
da cópia vendorada e passa em `args`, e o script usa `args.tiers.executor.effort` em vez de um
literal. O defeito que originou a inversão está medido no cabeçalho do módulo, literal: *"trocar
seis valores custou 45 substituições em dois SKILL.md, três saíram invertidas e duas
sobreviveram a dois verificadores. A causa não era descuido — era o número morar em quinze
lugares."*

Os 6 tiers, lidos do JSON neste run [confirmado — `python3 -c` sobre `_shared/r8-tiers.json`,
`revised: 2026-08-03`, `model: opus`, `api_default_effort: high`]:

```
decompose   high      coordinate  medium    executor   medium
mechanical  low       diagnose    medium    finalize   medium
```

O fundamento, copiado do próprio JSON: *"O guia de migração manda varrer para baixo a partir do
padrão da API, que é `high`"* e *"Effort não encurta resposta — mexer nele move raciocínio, não
tamanho visível"*. Regra por rodada: rodada 1 usa `decompose`; rodadas 2+ usam `coordinate` e
processam só o delta; **CONFIRM e DIAGNOSE são sempre agentes dedicados**, em qualquer rodada.

Três verbos, todos lendo o mesmo JSON — `args` (o dicionário que a casca passa ao Workflow),
`render` (a tabela markdown) e `check` (falha se o markdown divergir do JSON, ou se um SKILL.md
voltar a carimbar um `effort` literal). O `check` é a **checagem A2 do release-gate**
[confirmado — `python3 _shared/r8_tiers.py check` → *"OK: R8 servido de
`_shared/r8-tiers.json`, sem cópia carimbada em SKILL.md"* neste run].

⚠️ **A regex `LITERAL` exige `model:` na mesma linha do `effort:`**, e isso é desenho: sem essa
âncora, o `effort: "low"` que o `/fallow` escreve no relatório dele — que não tem nada com o R8
— seria barrado por um gate de outro assunto.

### 7.4 `regua_texto.py` — a régua de forma, com perfil por artefato

As quatro checagens de forma (≤ 140 caracteres por bullet, uma frase por bullet, sem conectivo
de continuação abrindo, no máximo 6 bullets por bloco) **nasceram dentro do `visual_page.py` e
valiam só para a página**. Saíram de lá em 2026-08-03 porque os outros geradores — plano,
slide, texto de hook, relato do terminal — emitem texto que o mesmo humano lê com a mesma
pressa, e cada um estava livre para inventar a própria forma.

**Perfil, não régua única — e perfil não é exceção.** O cabeçalho é explícito: *"Não existe
perfil frouxo: os quatro cobram as quatro checagens. O que o perfil declara é o que, NAQUELE
artefato, não é redação."* Os cinco:

```
pagina     página, relatório, diagnóstico          140 / 6 bullets
plano      a árvore desenhada pelo programa fica FORA da régua
slide      ≤ 20 palavras por bullet, além do resto
hook       sem markdown (o canal não renderiza); cabeçalho abre com emoji
contexto   200 / 20 bullets — canal `additionalContext`, lido pelo modelo
```

Cada número tem procedência escrita no arquivo: `BULLET_MAX = 140` é *"o teto que o
`plan_state.DESC_MAX` já cobra (máx real medido: 137)"*, `SLIDE_PALAVRAS = 20` é o
`md2deck.STATEMENT_WORDS`, `HOOK_LINHAS = 6` é *"o orçamento do fim de turno
(`stop-plan-status.sh`)"*. O perfil `contexto` é o mais folgado **por eixo declarado**: ele
carrega inventário, e *"inventário cortado esconde item"*.

O consumidor **declara o perfil e não redigita a régua**. O `visual_page.py` hoje tem uma
constante só — `PERFIL = "pagina"` — e importa `erros_de_estilo`; os emissores de hook em Bash
chamam pela linha de comando (`printf '%s' "$MSG" | python3 regua_texto.py --perfil hook -`).
**Dezesseis arquivos chamam a régua** neste run — 9 em Python (`import`) e 7 em Bash (a linha
`REGUA="$SCRIPT_DIR/../lib/regua_texto.py"`) [confirmado — `grep -rln` por
`import regua_texto|erros_de_estilo` e `grep -rn regua_texto --include='*.sh'` sobre
`plugins/`, descontando as cópias vendoradas e os testes].

**Duas redes cobram que ninguém escape:**

- **`scripts/regua_call_check.py` (checagem I do release-gate)** — se um `.py` monta página, ele
  tem que chamar o módulo. O sinal é mecânico, não julgamento: literal de `DOCTYPE`, `<html`,
  `<div class=` ou uso de `template.html` de um lado; `import regua_texto` ou `erros_de_estilo`
  do outro. Isenção exige motivo escrito na linha (`# regua-ok: <motivo>`). O gate só olha o que
  ESTE commit traz — **gerador antigo fora da régua não trava ninguém, gerador tocado agora é
  barrado na porta**. [confirmado — `python3 scripts/regua_call_check.py` → *"OK — todo gerador
  de página chama a régua"*, `count: 0`]
- **`plugins/visual/lib/regua_audit.py`** — audita o HTML que **já está no disco** em
  `.claude/visual/`, que o validador do `visual_page.py` nunca alcança (ele só vê spec de página
  que ainda vai nascer). Imprime `arquivo · regra · trecho`, porque *"tem prosa nessas páginas"
  não é achado acionável enquanto ninguém diz QUAL página, QUAL regra e QUAL trecho*. A régua
  **não é redigitada** ali: o texto extraído volta pro `erros_de_estilo`, e o cabeçalho nomeia o
  motivo — *"uma segunda cópia da régua é exatamente o defeito que este módulo existe pra pegar:
  ela divergiria da primeira e cada lado ficaria coerente sozinho"*. Limite declarado: bloco
  `raw_html` não deixa marca no HTML renderizado, então não há como isentá-lo.

## 8. Módulos Python e dependências

Inventário mecânico agrupado. A lista viva de cada `lib/` se lê sem cravar nome aqui —
`for d in plugins/*/lib; do echo "== $d"; ls -1 "$d" | grep -v __pycache__; done` — e a
contagem por plugin sai de
`find plugins -path '*/lib/*.py' | awk -F/ '{print $2}' | sort | uniq -c | sort -rn`.
As cópias de `regua_texto.py` aparecem à parte porque são vendoring, não código do plugin
(§7.4):

```
plugins/project-skills/lib/ 79 dos 178 — o motor de doc inteiro (journal.py · pattern_check.py ·
                           organism.py · graph_map.py · doc_lint.py · historico.py ·
                           rastreio_etapas.py · curadoria_features.py ·
                           decisoes_estruturais.py · doc_load.py · collect_engine.py e
                           bash_posix.py vendorados),
                           o ciclo de vida do plano (plan_state.py · cobertura.py ·
                           completude.py · auditoria_plano.py · plan_entrada.py · regua_pronto.py),
                           a passada mecânica de largada (precheck_largada.py — QUATRO
                           passadas sobre os passos ABERTOS do plano escolhido por
                           `plan_state.py:pick_plan`: o passo isolado (as sete checagens
                           mecânicas), a SEQUÊNCIA, a CASA medida por execução e a
                           VIZINHANÇA — mais `rodada_seguinte`, que parte das RESPOSTAS da
                           rodada anterior. Cada achado vira PERGUNTA ao dono; o módulo NÃO
                           escreve no plano, e importa os irmãos em vez de reescrever régua
                           — `regua_pronto`, `auditoria_plano:ATO_DO_DONO`,
                           `decisoes_seladas:consultar`. **Quem mediu grava, quem larga
                           confere:** `--relatorio` grava veredito, decisões tomadas,
                           propostas e a marca do PLANO — e **nada da árvore**, porque
                           cada tique mexe no disco e venceria o relatório sozinho — em
                           `.claude/.sprint/precheck.json`
                           (fora do git, mesma casa do ledger de corridas), e `--confere`
                           sai 3 em QUATRO casos: relatório ausente, vencido (o plano
                           mudou), com proposta pendente ou com decisão em
                           aberto. A quinta lista, `adiadas`, é o achado ADIÁVEL — o que
                           não deu para MEDIR: não recusa a largada, mas o texto do
                           veredito `livre` a nomeia. A rodada N+1 tem linha de comando própria
                           (`--respostas <json>`), que regrava o relatório com as
                           propostas de reescrita — e nada é escrito no `.plan.json`.
                           Quem chama é o bloco 1 do disparo em
                           `skills/sprint/SKILL.md`, antes de armar o motor — `git grep -l
                           precheck_largada` devolve o módulo, a suíte dele, a skill,
                           `test_sprint_skill.py` e esta página),
                           o detector de trabalho órfão (orfaos.py — cruza `git status
                           --porcelain -uall` e os commits desde o último tique com os
                           passos ABERTOS do plano — pelo arquivo que o passo nomeia (o
                           campo `files` do nó quando existe; só na falta dele o recorte
                           de caminho na PROSA, que é peneira furada: no plano de
                           2026-08-12, 3 dos 39 passos abertos nomeavam caminho no texto) e
                           pelo id citado no assunto do commit — e devolve esses ids; é a largada do /sprint (`orfaos:r1`) que o roda,
                           antes de decompor, e a lista é SUSPEITA: quem julga é o revisor
                           por tarefa, quem marca é o tique com prova — a lista vai para o
                           ORQUESTRADOR (regra 9 do prompt dele), que despacha cada órfão
                           como TAREFA normal do bloco; reprovado, ele volta ao orquestrador
                           no `missing` da rodada seguinte e nenhum passo é marcado; o
                           que passa é marcado por RETOMADA — `tick --retomada`, que
                           exige na prova o veredito do revisor E o sha, as duas coisas
                           do rito feito à mão),
                           o registro de decisões seladas (decisoes_seladas.py — uma linha
                           por decisão do dono em .claude/decisoes-seladas.md na raiz do
                           projeto CONSUMIDOR, com fala literal + data + fonte e a
                           frase-chave inteira na mesma linha; `consultar` responde só pela
                           CHAVE EXATA — a fala normalizada é a própria pergunta — e sai 1
                           quando nenhuma cobre, que é a licença para perguntar; desde
                           2026-11-14 a linha só PARECIDA (o casamento por radical de antes)
                           sai de `sugerir`, marcada SUGESTÃO, para o dono ver ao lado da
                           pergunta e nunca aplicada sozinha, porque o registro é arquivo do
                           repositório; quem manda consultar ANTES de levar
                           qualquer pergunta ao dono é a régua única
                           `_shared/regua-de-pergunta.md`, vendorada ao lado de cada skill
                           que pergunta, o /sprint entre elas),
                           o ledger de corridas do projeto (ledger_corridas.py — uma entrada
                           append-only por run em .claude/.sprint/corridas.jsonl, fora do git;
                           quem escreve é o `registra-run`, com o retorno do motor colado
                           literal pela casca do sprint — campo vazio sai 2 e não grava;
                           a largada vai antes para .claude/.sprint/em-curso/<run>.json,
                           e corrida que não volta em 12h vira linha `morta-por-fora`
                           na leitura seguinte, com o não medido marcado `nao-medido`;
                           `serie` lê a série e devolve, por corrida, quanto o fechado
                           subiu contra a anterior da mesma missão e o custo por passo
                           fechado — é ele que responde se a missão avança ou gira; e
                           `relance` lê essa mesma série ANTES de relançar: causa que já
                           parou duas corridas sai 3, e a casca do sprint para sem chamar
                           o motor — a terceira tentativa na mesma pedra é decisão do dono),
                           o registro por PARADA do mesmo módulo (`parada` grava e `paradas`
                           lê .claude/.sprint/paradas.jsonl, append-only ao lado das corridas
                           — run_id · desfecho · causa · conserto · sha, os cinco obrigatórios,
                           vazio sai 2 e não grava; é o grão do LAÇO, não o do custo, e é dele
                           que a seção de problemas do relatório final é derivada),
                           o classificador da parada (retomada.py — lê o retorno cru do
                           motor.js e devolve, para cada `stopReason`, uma de TRÊS ações:
                           segue-no-motor · conserta-e-relanca · espera-dono; desfecho
                           que a tabela não conhece cai em espera-dono, e
                           `test_retomada.py` cobra que a tabela cobre todo `stopReason`
                           que o motor.js emite — hoje 10, número que sai do próprio teste),
                           o gravador de estado que não segue symlink (escrita_segura.py,
                           2026-11-12 — `grava_texto_seguro` por `mkstemp` + `os.replace`,
                           `anexa_texto_seguro` com O_NOFOLLOW, `cria_pasta_segura`, e o
                           `raiz=` que recusa pasta que sai do projeto por symlink de
                           diretório; quem importa sai de `grep -ln escrita_segura
                           plugins/*/lib/*.py | grep -v test_` (neste run: plan_state, journal,
                           decisoes_seladas, ledger_corridas, precheck_largada e historico),
                           porque um symlink
                           versionado com o nome de um arquivo de estado fazia a gravação
                           cair fora do projeto),
                           andamento.py, green-cache.sh (vendorado) e os resolve-*.sh
                           + as suítes `test_*` correspondentes (`ls plugins/project-skills/lib/test_*`)
plugins/vistoria/lib/      achado.py · fio_morto.py · inventario.py · medidor.py ·
                           pagina.py · plano_saida.py · suite_congela.py + as suítes
plugins/visual/lib/        visual_page.py · clareza.py · regua_audit.py + as suítes
plugins/lixeiro/lib/       causa.py · lixeiro.py · padroes_vazamento.py (vendorado) + suítes
plugins/handoff/lib/       collect_engine.py (vendorado) · casa_da_doc.py (vendorado) ·
                           extract_ata.py + test_handoff_skill.py
plugins/check-skills/lib/  varredura.py · padroes_vazamento.py (vendorado) + test_varredura.py
plugins/fallow/lib/        audit.py · report.py · fallow_cmd.py (a única porta para o `npx`:
                           `fallow@<versão fixa>`, `--ignore-scripts`, rodando numa pasta
                           vazia fora do projeto analisado) · resolve-dir.sh (vendorado)
                           + test_report.py · test_fallow_pin.py
plugins/slides/lib/        md2deck.py + test_md2deck.py
plugins/intent-guard/lib/  ledger.py + test_ledger.py · test_estado_fora_do_repo.py
plugins/branches/lib/      branch_state.py + test_branch_state.py
plugins/guardrails/lib/    askq_lint.py + test_askq_lint.py
plugins/bootstrap/lib/     conformance.py · cfgjson.py · script_audit.py (allow POR SCRIPT, §10)
                           · bash_posix.py, lar_fingido.py e regua_texto.py (vendorados)
                           + as suítes
plugins/2op/lib/           quem_serviu.py + test_quem_serviu.py
plugins/gauntlet/lib/      fecho_check.py + test_fecho_check.py
plugins/improve-workflow/lib/ sobras.py · medidor.py · registro.py · proposta.py ·
                           plano_saida.py + as suítes
plugins/grill-me/lib/      test_grill_me_skill.py
plugins/pr-externo/lib/    pr_externo.py (o dossiê de seis portões — natureza, duplicatas,
                           regras, ci, coerencia, corpo — e o verbo `hook` que a trava
                           chama; estado em ~/.claude/pr-externo/) + test_pr_externo.py
plugins/sec/lib/           sec.py · regua_texto.py (vendorado) · fixtures/ + test_sec.py
plugins/dual-git/lib/      SHELL, não Python: estacionar.sh · fechar.sh · inventario.sh ·
                           lib-lar-fingido.sh (vendorado) + test_devgit.sh — os
                           subcomandos próprios do `bin/devgit`

regua_texto.py (vendorado)  cópias idênticas — `find plugins -path '*/lib/*.py' -name regua_texto.py`
```

⚠️ **`plugins/project-skills/lib/` virou o maior `lib/` do repo por FUSÃO, não por
crescimento** — `journal.py`, `pattern_check.py`, `organism.py`, `graph_map.py` e `doc_lint.py`
vieram de `plugins/project-doc/lib/`, e `green-cache.sh` de `plugins/qa-loop/lib/`. Todo
ponteiro `plugins/project-doc/lib/…` ou `plugins/qa-loop/lib/…` em documento anterior a esta
rodada está morto.

**Grafo de import interno** (derivado de leitura dos imports não-stdlib — todos lazy, dentro de
função, exceto o do `doc_lint`):

```
doc_lint.py      → pattern_check   (import de topo: _extract_frontmatter_and_body, …)
pattern_check.py → organism        (find_organism, costuras_for_path)
pattern_check.py → journal         (touch_plan lê journal.load_ledger → last_commit)
journal.py       → collect_engine  (try/except ImportError → HAVE_ENGINE, degrada sem tier 4)
organism.py      → yaml (PyYAML)   (try/except ImportError → mini_yaml stdlib)
plan_state.py    → cobertura       (import lazy em 9 pontos: _requisitos_do_projeto,
                                    _jornadas_do_projeto, _artigos_do_projeto,
                                    _pecas_do_projeto, _passos_do_projeto, cmd_cobertura,
                                    brief_lines, _render_valor, _html_valor)
visual_page.py   → regua_texto     (import de TOPO, via sys.path.insert do próprio dir —
plan_state.py    → regua_texto      a cópia vendorada mora ao lado; ver §7.4)
visual_page.py   → clareza         (import de topo: erros_de_clareza RECUSA a página com
                                    termo já reprovado; revisao_do_spec AVISA os 5 pontos)
branch_state.py  → regua_texto
md2deck.py       → regua_texto
regua_audit.py   → regua_texto
```

⚠️ **A aresta pra `regua_texto` é a única que atravessa plugin**, e ela só funciona porque a
cópia mora dentro de cada `lib/`. O `sys.path.insert(0, dirname(__file__))` no topo dos
importadores existe por isso: **não há import cross-plugin no Claude Code**, e um
`from _shared.regua_texto import …` quebraria em toda máquina que instalou o plugin.

Os dois `try/except ImportError` são a mesma decisão de arquitetura: **stdlib-puro é requisito,
não preferência**. `journal.py` redefine `anchor_of`/`finding_id` idênticos ao `collect_engine`
quando ele falta, com comentário explícito de que qualquer divergência re-chavearia o journal.
`organism.py` traz um parser YAML de subconjunto testado **por paridade com PyYAML** — e que
**levanta erro** em construção fora do subconjunto, nunca produz parse errado silencioso.

### 8.1 `journal.py` — journal append-only + scrubber

- **Estado**: `.claude/.project-doc/findings.jsonl` (eventos) + `ledger.json`
  (`mined_sessions` como `{sid: mtime}`, `last_commit`, `distilled_hashes`).
- **`fold(events)`** é o estado vivo, e é um god node do grafo (§9): `discovered` cria,
  `invalidated` mata (sem apagar), `curated` sobrepõe o texto. Um id invalidado **permanece
  morto** mesmo que reapareça num `discovered` posterior — a morte é definitiva até uma
  curadoria explícita revivê-lo. [confirmado — leitura da função]
- **Delta de duas direções**: forward = sessões novas/que cresceram + commits novos; backward =
  `git diff` (working tree ∪ staged ∪ `last_commit..HEAD`) cruzado com as `anchors` → marca
  `stale`. **O lib nunca auto-invalida** — re-validação é julgamento do agente.
- **`self_path_match()`** trava o falso-positivo do monorepo: basename puro sem `/` só casa se
  **exatamente 1** arquivo mudado tem aquele nome.
- **Robustez de git**: `_commit_reachable()` — um rebase/amend órfã o `last_commit` e
  `git log orfão..HEAD` sai 128, perdendo todos os commits; o código trata como cold-start.
  ⚠️ Depois do reset de história desta rodada é exatamente esse ramo que vale.
  E o `last_commit` lido do `ledger.json` (que é arquivo do repositório) só vira argumento de
  git se passar em `journal.py:valid_sha` — hex minúsculo de 7 a 64 caracteres, por
  `fullmatch` —, e as revisões vão depois de `--end-of-options` quando o git entende (≥ 2.24):
  um valor `--output=<arquivo>` era lido como opção e sobrescrevia arquivo do usuário. Valor
  inválido é avisado no stderr e tratado como sem último commit. A mesma guarda tem cópia
  proposital em `pattern_check.py:valid_sha`. [confirmado — `journal.py:load_ledger`]
- **Scrubber em 4 camadas**, a barreira entre conversa-verbatim e git: (1) estruturado
  (PEM → connection string → JWT → prefixos de provider), (2) `chave=valor` de uma linha +
  pares JSON aninhados, (3) prosa (palavra-sinal + token de alta entropia), (4) token de alta entropia sem
  rótulo — inclusive no caminho ou na consulta de uma URL — sai do texto; só o que tem
  cara de código (pontuação fora do alfabeto de segredo) fica marcado `‹revisar?›`. Política escrita no arquivo: **nomes e contexto SIM,
  valores NÃO**; host/IP/porta/path/sha/uuid e identificadores (`pg_dump`) preservados. O valor
  sai e o doc fica com `‹cofre:LABEL:hash8›` (marca de "valor removido"; nome histórico).
  ⚠️ **O `hash8` é HMAC-SHA256 com um sal POR INSTALAÇÃO** (2026-11-11), não SHA-1 nu: a
  etiqueta vai para o journal versionado, e 32 bits sem sal deixavam quem tivesse o journal
  testar palpites offline. O sal (32 bytes, 0600) mora em
  `<CLAUDE_CONFIG_DIR ou ~/.claude>/project-skills/journal.salt`, nasce na primeira etiqueta e
  nunca sai da máquina; `PROJECT_DOC_SALT_FILE` troca o caminho. [confirmado —
  `journal.py:_sal_path`, `_sal` e `_vhash`]
- **Destino do valor**: política do usuário (`~/.claude/project-skills/segredos.json`, `journal.py segredos`): `descartar` (padrão), `gerenciador` (nada no disco; a doc aponta o item) ou `arquivo-local` (0600 em `~/.claude/project-skills/segredos/`, recusa pasta sincronizada e pasta do repo). Até 2026-11 o valor ia para o iCloud
  (`Cofre/<projeto>.env` + symlink `.claude/secrets/ops.env`); saiu porque era cópia em texto
  puro, sincronizada, que ninguém lia.

### 8.2 `pattern_check.py` — o contrato de "doc no padrão"

`CURRENT_GEN = "3.8"` (copiado literal). Cinco invariantes de disco, do docstring: (a) markers
`<!-- project-doc:v2 gen=X -->` e `:end` no `CLAUDE.md`, (b) frontmatter YAML em todo
`.claude/docs/*.md`, (c) `findings.jsonl` existe, (d) linha `doc-sig:` no frontmatter,
(e) `gen_found == CURRENT_GEN`.

`sig(docfile)` = `"<project>/<scope_basename>@gen=<CURRENT_GEN>#<sha256(body)[:8]>"`. **O hash8
é do corpo e independe da gen; só o rótulo `@gen=` vem do código** — daí a armadilha: `--sig`
sempre carimba o `CURRENT_GEN` do código. É por isso que existe `doc_set_gen()` (lê a gen do
MARKER do `CLAUDE.md`) e que `restamp()` reimpõe essa gen sobre a sig antes de gravar.
[confirmado — `sig()` usa `CURRENT_GEN` incondicionalmente; `restamp()` faz
`re.sub(r"@gen=[^#]*#", …)` com a gen do doc-set]

`restamp()` é o verbo que resolve um problema de ovo-e-galinha nomeado no próprio docstring:
**um doc não consegue citar o commit que o contém**. Quando código e doc entram no mesmo commit,
o carimbo só pode apontar pro anterior, e a janela de staleness enxerga a própria mudança que a
doc descreve. Três regras vieram de defeito: gen do DOC-SET (não do código), `doc-sig`
recomputada do corpo **depois** do frontmatter final, e **doc autoral é intocável**
(`authored-by: human` é pulado). Falha ALTO: sem `HEAD` resolvível não escreve nada
(*"carimbo pela metade é pior que carimbo velho"*).

⚠️ **Desde 2026-11-11 o carimbo trata o repositório como possivelmente hostil.**

- Doc cujo realpath sai do projeto é pulado (`pattern_check.py:_dentro_do_projeto`).
- Doc que é symlink só é seguido quando o alvo é um `.md` dentro da casa da doc ou da pasta
  do próprio doc (`_alvo_do_carimbo` — antes, um symlink versionado para `ledger.json` ou
  `README` era reescrito).
- A gravação é por `mkstemp` + `os.replace` (`_grava_atomico`), porque o `<doc>.tmp` de nome
  previsível seguia symlink.
- Toda substituição no frontmatter usa função no `re.sub`, para que texto vindo do
  `CLAUDE.md` ou do `project:` do doc nunca vire template.
- Cada recusa sai em `skipped` com o motivo.
- [confirmado — leitura dos símbolos; suíte nova
  `plugins/project-skills/lib/test_pattern_check_seguranca.py`]

Camadas por cima do contrato:

- **`scope_staleness()`** — ternário `fresh|stale|unknown`, **nunca finge fresco**. Usa
  `generated-commit:` (precisão de commit) quando resolvível, senão a janela por `generated:`.
  `git log` com falha devolve `None` (unknown), não set vazio.
- **`_scope_entries()`** (god node) — normaliza as entradas do scope pra root-relativo POSIX,
  aplica o fallback de módulo e filtra "açúcar humano" via `_looks_like_path()`. O parâmetro
  `field=` deixa ler `verified-by:` com a MESMA normalização — o comentário do arquivo diz por
  quê: *"sem isso o consumidor teria que reimplementar o split + fallback de módulo, e é
  reimplementação de função barata que deriva em silêncio"*.
- **`_extract_frontmatter_and_body()`** (god node) — a fatiadora `---\n…\n---\n` usada por
  `sig`, `restamp`, `scope_staleness`, `_scope_entries` e pelo `doc_lint`. Sem frontmatter
  devolve `('', conteúdo inteiro)`, então nada quebra em arquivo solto.
- **`docs_for_paths()` / `touch_plan()`** — o **índice inverso do scope**, base do `/doc-touch`:
  dado o diff, quais docs cobrem quais arquivos. `touch_plan` devolve `already_current` (doc mais
  novo que os arquivos que o afetam), `seam_review` (costuras tocadas → blast-radius),
  `unscoped_new`, `dead_scope` e `last_full_age_days`.
  - **`verified-by:` é excluído do `unscoped_new`** de propósito: uma suíte pertence ao
    `verified-by` do doc que ela prova, nunca ao scope — senão o doc viraria stale a cada edição
    de teste e a escalada touch→FULL dispararia sempre que nascesse um `test_*`.
  - **`last_full_age_days`** é o que dá autonomia de touch-vs-FULL a quem chama. O FULL é o
    **único** que avança `ledger.last_commit` (o touch é read-only nele), então a data desse
    commit *é* a data do último FULL. `None` = não resolvível — o consumidor trata como "não
    sei", nunca como "recente".

### 8.3 `organism.py` — costuras de monorepo

Parser + query engine do `.claude/organism.yaml`, que é **dado curado**: o módulo só lê e
responde três perguntas (`match`, `marker`, `verify-cite`). Princípio escrito no cabeçalho:
**"SISTEMA afirma, agente refuta"** — o módulo produz a afirmação (o que o path toca) e o gate
exige que a refutação cite algo real. Fail-open na borda: sem `organism.yaml`, `match` devolve
`[]` e o hook deixa passar. `classify_doc()` e `census()` sustentam a conformação de organismo
(§8.2 do `runtime.md`).

⚠️ **O casamento de glob deixou de ser regex em 2026-11-11.** Cada `**/` virava `.*(?:.*/)?`,
e vários deles contra um caminho que não casa levavam tempo exponencial — um `organism.yaml`
de repositório clonado travava o gate de edição. Hoje `organism.py:_glob_tokens` quebra o glob
em tokens e `organism.py:_matches` casa por um autômato de conjunto de posições, linear no tamanho do caminho,
com a mesma semântica de antes (`*` para em `/`, `**` atravessa). [confirmado — leitura das
duas funções; a classe é cobrada por `plugins/project-skills/lib/test_regex_lineares.py`]

### 8.4 `graph_map.py` — o grafo destilado pra casca

Destila `graphify-out/graph.json` num mapa compacto que dirige a leitura profunda da skill.
Decisões que importam, copiadas do arquivo:

- `STRUCTURAL_RELATIONS = {"contains", "defines", "method"}` — relação estrutural vira ruído no
  ranking de importância, então o **fan-in semântico** a exclui; o fan-in total fica exposto à parte.
- `build_map(..., top_files=40, top_gods=60)` — o corte de god nodes é **teto do programa**, não
  medição do repo, e o `god_ids` é derivado **depois** do corte pra `files[].god_nodes` bater com
  a lista exibida.
- `GENERIC_COMMUNITY_MIN = 4` — nome de comunidade repetido em 4+ comunidades é metadado
  repetido, não módulo; vai pra `generic_communities`.
- Sem grafo, devolve `{"available": false}` e sai **0**: *"ausência de grafo NÃO é erro (degrada
  gracioso)"*.

### 8.5 `ledger.py` (intent-guard) — caderno de pedidos

Caderno append-only dos pedidos verbatim do usuário, `1 JSON/linha` em `ledger.jsonl`, com
quatro eventos: `raw`, `classify`, `verdict`, `baixa`. Estado vivo = `fold` dos eventos, mesma
forma arquitetural do `journal.py`.

- **`fold` devolve DUAS listas de vivos, não uma** (`0.6.0`): `live` são os pedidos e as
  correções — o que **conclui** e portanto pode ser cobrado por veredito; `standing` são as
  entradas de classe `restricao`, que não concluem porque valem enquanto valerem. O comentário
  do arquivo dá o motivo dos dois lados: misturada aos pedidos a restrição *"nunca saía da lista
  de 'a fazer' e dava a impressão de trabalho parado"*, e o gate cobrava dela um veredito
  *"impossível: o cumprimento dela na conversa não é auditável por mim, por desenho"*. O retorno
  é `{"pending", "live", "standing", "entries"}`, e **todo consumidor que cobra lê só `live`** —
  `ledger.py:audit_check`, `ledger.py:apply_audit`, `ledger.py:cmd_verify` (inclusive o contador
  `remaining`) e a lista VIVOS do `ledger.py:cmd_status`. O `standing` aparece num bloco
  separado, rotulado *"COBRANÇAS PERMANENTES (N) — não concluem, então não entram na conta acima"*.
  [confirmado — leitura de `fold` e mapeamento mecânico dos 7 usos de `["live"]` para as funções
  que os contêm, neste run]
- **Restrição vira CONTAGEM, não lista de pendência** — `ledger.py:furos_da_regua` conta quantas
  vezes a régua de forma foi furada, lendo dois logs append-only: `~/.claude/state/prose-ceiling/bypass.log`
  (o guarda mecânico do teto de prosa) e `~/.claude/state/forma-relato/batidas.log` (o juiz de
  forma, contando só `motivo == "julgou"` com veredito diferente de `passa`). Devolve
  `(total, novos, fontes, marca)` — os dois números saem do mesmo log, então não é preciso
  escolher entre perder o histórico e perder o que é novo, e `fontes == 0` distingue *"log
  ausente"* de *"zero furo"*. [confirmado — leitura da função]
- **`intent_dir(cwd)`** (god node) é o resolvedor de onde o caderno mora, e **desde
  2026-11-12 ele mora FORA do repositório, por usuário**: raiz do git →
  `<CLAUDE_CONFIG_DIR ou ~/.claude>/intent-guard/state/<nome-da-pasta>-<sha256(realpath)[:12]>`
  (`ledger.py:_estado_do_projeto`, pasta 0700 por `_mkdir_privado`); sem raiz, segue o slug do
  path absoluto sob `~/.claude/intent/`. A chave é o **realpath** de propósito — o mesmo repo
  visto por symlink cai na mesma pasta, e dois projetos de mesmo nome não colidem pelo hash.
  O lugar antigo, `<raiz>/.claude/intent/`, é do repositório, e um clone podia trazer ali o
  ledger ou o desligador `off` que quisesse. `_migra_legado` leva **uma vez** `ledger.jsonl` e
  `off` da pasta antiga — só o que o git NÃO rastreia (o que um commit trouxe é rastreado) e
  sem seguir symlink; sem git para conferir, não migra; a pasta antiga fica como está.
  [confirmado — leitura dos três símbolos; `python3
  plugins/intent-guard/lib/test_estado_fora_do_repo.py` → *"19 ok, 0 falhas"* neste run]
- **`append(d, ev)`** (god node) é a única porta de escrita, e ela grava sob `locked()` —
  sessões concorrentes escrevem no mesmo arquivo. A trava tem **duas implementações**, porque
  `fcntl` é POSIX e não existe no Windows: `flock` quando o `import` do topo funciona,
  diretório de trava criado com `os.mkdir` quando `fcntl is None` [confirmado — o `import fcntl`
  do topo vive num `try` e `ledger.py:locked` tem os dois ramos; a classe está em §1.8b do
  `patterns.md`].
- **`ensure_exclude()` saiu junto** (2026-11-12): com o caderno fora da árvore do projeto
  não há o que esconder em `.git/info/exclude`, e o `record-raw` deixou de chamá-lo
  [confirmado — `grep -n ensure_exclude plugins/intent-guard/lib/ledger.py` volta vazio].
- **`tree_hash()`** + `EXEC_ARTIFACTS` — o veredito de entrega compara estado de árvore, e
  artefato de execução é filtrado pra não invalidar o veredito.
- Escada de custo: `RECIPES = {"git_synced": recipe_git_synced}` — pedido com receita mecânica é
  resolvido por CÓDIGO, sem agente. O juiz só ESCOLHE de um catálogo fechado.

### 8.6 `visual_server.mjs` — o único daemon

Node stdlib puro, HTTP local. Constantes copiadas literal: `PORT = Number(process.env.CLAUDE_VISUAL_PORT || 7755)`,
`HOST = '127.0.0.1'`, `STATE_DIR = ~/.claude/visual-state`, `IDLE_TIMEOUT_MS = 30 min`,
`MAX_BODY_SIZE = 256 KB`, `SESSION_RE = /^[a-zA-Z0-9_-]{4,64}$/`.

⚠️ **O CORS `'*'` saiu em 2026-11-11, junto com a premissa que o justificava.** Escutar só em
`127.0.0.1` não deixa o navegador do próprio usuário de fora — o cabeçalho do arquivo diz,
literal, *"any web page can fetch http://127.0.0.1:7755"*. Hoje:

- **Token por instalação.** `/state` (GET e POST) exige o header `X-Visual-Token` igual ao
  conteúdo de `~/.claude/visual-state/.token` (`TOKEN_RE = /^[0-9a-f]{64}$/`, arquivo 0600,
  comparação por `timingSafeEqual`). Quem chegar primeiro cria o token — `start.sh`, o daemon
  ou `visual_page.py:ensure_token` —, por arquivo temporário + `link`, para que nunca exista
  meio escrito nem um criador apague o de outro.
- **Origin e Host em lista fechada** (`ALLOWED_ORIGINS`: `null` da página aberta do disco e o
  próprio endereço do daemon; `ALLOWED_HOSTS` contra DNS-rebinding); o CORS só ecoa uma
  origem já aceita, nunca `*`. POST em `/state` só com `Content-Type: application/json`
  (`text/plain` pularia o preflight) — fora disso, `415`.
- **`/ping` não entrega o pid a quem traz Origin**, e **`/shutdown`** — o jeito de o `start.sh`
  parar o daemon sem `ps`/`kill`, que o Git Bash do Windows não alcança — exige assinatura
  HMAC-SHA256 do token sobre um carimbo de tempo (`SHUTDOWN_WINDOW_MS`), nunca o token, e
  recusa qualquer requisição com Origin.

A outra ponta mora em `visual_page.py`: a página carrega o token embutido
(`window.VISUAL_TOKEN`, só se casar com `TOKEN_RE`) e por isso é gravada em 0600
(`visual_page.py:write_private`); sem token possível, a página sai sem sync e cai no
copy/paste, nunca com segredo frouxo. [confirmado — leitura do cabeçalho e do roteamento do
`.mjs` e dos três símbolos do `.py`; `python3 plugins/visual/lib/test_visual_server.py` →
*"122 ok, 0 falhas"* neste run]

### 8.7 `plan_state.py`, `cobertura.py`, `visual_page.py`, `md2deck.py` — o HTML sai de programa, não de token

⚠️ **`plan_state.py` e `cobertura.py` MUDARAM DE PLUGIN nesta rodada**: saíram de
`plugins/visual/lib/` e passaram a morar em `plugins/project-skills/lib/`, junto com as skills
de plano que os consomem. O `visual` ficou com `visual_page.py`, `clareza.py` e
`regua_audit.py` — a montagem da página —, e a **árvore do plano** virou assunto do
`project-skills`. Quem citava o caminho antigo (skill, hook ou doc) aponta pra arquivo que não
existe mais. [confirmado — `ls plugins/visual/lib/` e `ls plugins/project-skills/lib/` neste run]

Quatro módulos, uma decisão. O cabeçalho do `visual_page.py` traz a medida que a motivou: as
páginas do `/visual` digitadas pelo modelo custavam **20-31 KB de HTML por página**, algo entre
5 e 8 mil tokens de saída cada; a página de plano, emitida por programa, gasta zero.

- **`plan_state.py`** transforma o plano de implementação em ARQUIVO
  (`.claude/plans/<id>.plan.json`), não em conversa. O argumento está no docstring e é
  estrutural, não de disciplina: todo consumidor re-derivava o plano por LLM, e re-derivação por
  LLM é lossy — encurta, renomeia fase e chuta se já foi executado. A correção: o modelo AUTORA
  uma vez (`init`) e daí em diante só MARCA (`tick`, que **recusa sem prova**, `EVIDENCE_MIN = 8`).
  Quem desenha a árvore é o programa. `PlanError` (god node) é a exceção única de todos os
  verbos; `DESC_MAX = 140` é limite de schema *"porque a linha didática é o produto do arquivo"*.
  O módulo tem **2653 linhas** e **13 subcomandos** — `init`, `tick`, `state`, `render`, `page`,
  `brief`, `cobertura`, `pendencia`, `reabrir`, `frente`, `open`, `close`, `reopen` [confirmado — `wc -l` e
  `grep -c 'add_parser('` sobre `plugins/project-skills/lib/plan_state.py` neste run devolvem
  `2653` e `13`]. Desde a primeira versão no repositório (`bf9eec17`, 2026-08-08: 2005 linhas
  e 11 subcomandos — `git show bf9eec17:plugins/project-skills/lib/plan_state.py | wc -l`)
  cresceu 648 linhas e ganhou **dois** verbos (`pendencia`, que grava no passo a decisão que o
  trava, em 2026-08-15, e `frente`, em 2026-08-20); desde a medida anterior desta doc (2603)
  foram +50 linhas e nenhum verbo. O resto do que entrou foi régua dentro dos
  verbos que já existiam — ver `regua_pronto.py`, importado no topo do arquivo. **Ele importa
  DUAS funções de lá, e a diferença entre elas é de política:** `erros_de_pronto` julga a
  redação do critério e é descontada pelo texto herdado (o `pronto` que já estava no disco não
  é recobrado); `criterio_cortado` — crase sem fechar, reticências, frase que para num
  conectivo — fica **fora** desse desconto de propósito, porque critério pela metade não diz o
  que provar e precisa ser recusado toda vez. [confirmado — o `from regua_pronto import` no
  topo, e as duas chamadas em `erros_do_plano` e `_erros_de_redacao_do_no`]
  - **O `merge` era a causa comum de quatro defeitos, e o conserto é uma regra só: o que o
    `init` não trouxe vem do arquivo.** A versão anterior preservava uma lista fixa de campos no
    nó e apenas `created` e `status` no topo do plano — então o segundo `init` apagava, calado, o
    bloco `requisitos` (a fonte que as tarefas citam), o `closed_at` e o `detail` da fase. Apagar
    de propósito continua possível e agora é uniforme: **declare a chave vazia**. [confirmado —
    `plan_state.py:merge`, laço `for key, valor in stored.items()`]
  - **Apagar a `pendencia` deixou de ser o jeito de destravar o tique**, porque o próprio `merge`
    a ressuscitava e a tarefa travava pra sempre. Quem resolve agora é o REGISTRO: `decidido`
    com uma `escolha` preenchida faz `plan_state.py:cmd_tick` passar, e a pergunta original fica
    no arquivo — é dela que o `reabrir` vive. [confirmado]
  - **`status: "done"` escrito à mão passou a ser recusado no `init`** quando a `evidence` não
    chega a `EVIDENCE_MIN`: o teto da prova é o mesmo dos dois lados, senão o `tick` cobra prova
    e o `init` a contorna. [confirmado — `plan_state.py:erros_do_plano`]
  - **O tique só anda sobre pré-check FRESCO (F22.10, R-32):** o `tick` reusa
    `marca()`/`confere_largada()`/`casa_do_relatorio()` de `precheck_largada.py` — relatório
    VENCIDO recusa citando a marca esperada e o comando que renova; relatório AUSENTE avisa e
    deixa passar (fail-open declarado: plano velho não ganha portão retroativo). Depois do save
    a marca é resselada sobre o plano ticado, então o frescor é imune ao próprio progresso. O
    escape segue o molde do plan-gate: `PLAN_STATE_PRECHECK=off`, dito no stderr, nunca em
    silêncio. [confirmado — `plan_state.py:PRECHECK_ESCAPE` e o `import precheck_largada`
    dentro do verbo, coberto por `test_plan_state.py`]
  - **`plan_state.py:le_plano`** é a única porta de leitura de um plano: arquivo ilegível vira
    `PlanError` dizendo QUAL arquivo e QUAL erro, em vez de traceback. Quem LISTA
    (`list_plans`) segue engolindo o arquivo torto, pra que um byte errado não derrube a
    listagem dos outros. [confirmado]
  - **O id do plano vira NOME DE ARQUIVO, então ele é conferido antes** (2026-11-11):
    `plan_state.py:id_de_arquivo_ok` só aceita letra, dígito, `.`, `_` e `-`, sem barra, sem
    `..` e sem começar por ponto; o `id` de dentro do `.plan.json` tem que ser o nome do
    arquivo (o `pick_plan` recusa, o `list_plans` pula com aviso), porque quem grava depois
    deriva o caminho do id. Toda gravação de plano passa por `grava_json_seguro`, que delega
    a `escrita_segura.py` e recusa destino que já é symlink. [confirmado — leitura dos
    símbolos]
  - **`plan_state.py:_detalhe`** é a regra ÚNICA da linha de baixo do item, lida pelas duas
    vistas e pelos dois formatos: a prova quando o passo está feito, `⛔ falta decidir: …`
    quando uma decisão trava o tique, a linha didática no resto. Enquanto eram duas cópias, a
    pendência era invisível justo na vista em que o dono aprova o plano. [confirmado]
  - **O validador foi partido em dois** porque quem MARCA precisa separar defeito da própria
    tarefa de defeito alheio, e uma exceção derruba tudo junto: `plan_state.py:erros_do_plano`
    **devolve a lista**, `plan_state.py:validate` a levanta como `PlanError`. É essa divisão que
    deixa o `tick` validar sem congelar o plano inteiro por causa de uma tarefa torta (§5 do
    `runtime.md`).
  - **A tarefa ganhou cinco campos**, todos opcionais no schema mas dois deles cobrados em tarefa
    nova (parâmetro `exigir` de `erros_do_plano`): `requisito` (o id do requisito que ela atende,
    **exatamente um** — *"tarefa que atende dois requisitos são duas tarefas: é essa regra que
    torna a tarefa atômica"*), `pronto` (como se prova que terminou), `grupo` (a natureza do
    trabalho), `pendencia` (a decisão que falta, e que **recusa o tique** enquanto nenhuma
    `decidido.escolha` a responder) e `decidido` (o registro da decisão tomada, que `plan_state.py:cmd_reabrir` desfaz
    devolvendo a pergunta ao campo `pendencia`). Teto de tamanho por campo, copiado do código:
    `pronto` e `pendencia` em `DESC_MAX`, `grupo` e `requisito` em 40.
  - **Duas vistas sobre os mesmos itens** — `execucao` (fase → tarefa, a de sempre) e `valor`
    (épico → requisito → grupo → tarefa). A segunda é **derivada, nunca armazenada**: o arquivo
    guarda fase→tarefa e a vista junta com o documento de requisitos. Texto sai por
    `plan_state.py:_render_valor`, HTML por `plan_state.py:_html_valor` — e neste, ao contrário
    do resto do `/visual`, **tudo nasce fechado** em `<details>`, com as marcas de atenção
    (⛔ pendência, ⚠️ bloqueado) somando para cima em `plan_state.py:_marcas` pra que a dobra não
    esconda o problema junto com o resto.
  - **A vista de valor sem eixo passou a DIZER isso em vez de sair vazia.** Medido em 14 planos
    reais: nenhum declara `requisito`, e a vista saía em branco — o que, num plano de 157
    tarefas, afirma por omissão que não há trabalho. `plan_state.py:_sem_eixo` detecta a
    situação (há plano, não há nenhuma tarefa com requisito), a página abre com o aviso e as
    tarefas são desenhadas sob um nó **"sem requisito"**, agrupadas por `grupo`. A lista de ids
    "tarefas sem requisito" some nesse caso, porque a árvore acima JÁ é ela inteira. [confirmado]
  - **`--mode approve --vista valor` é RECUSADO.** O veredito (Manter/Mudar/Remover) mora na
    FASE, e a vista de valor não desenha fase nenhuma: a página saía com a caixa de fechamento,
    os dois botões e ZERO item revisável, e o "Aprovar tudo" devolvia uma aprovação que ninguém
    deu. `plan_state.py:cmd_page` levanta `PlanError` explicando onde aprovar e como só ler.
    [confirmado]
  - **O resumo de fim de turno parou de afirmar prova sem olhar a prova.**
    `plan_state.py:brief_lines` dizia *"cada um com prova anexada"* por construção; hoje o
    trecho só entra depois de `plan_state.py:_com_prova` percorrer os passos feitos e conferir
    a `evidence`. [confirmado]
  - **Onde os requisitos são procurados** — cascata em `plan_state.py:_requisitos_do_projeto`:
    bloco `requisitos` no próprio plano (`_requisitos_do_plano`) → `$PLAN_REQS` → `docs/PRD.md` →
    `docs/REQUISITOS.md` → `{}`. **Nenhum documento não é erro**, é o caso comum — inclusive o
    deste repositório, que não tem PRD. A regra escrita no código: *"o requisito é obrigatório;
    o LUGAR dele é opcional"*.
- **`cobertura.py`** é o fio entre o requisito e a tarefa, e hoje tem **394 linhas**
  [confirmado — `wc -l` nesta rodada; nasceu com 79]. `cobertura.py:le_requisitos` lê o formato
  que o dono já escreve à mão
  (`- **S-4.3 Título** · F1 · Art. 6 — corpo. CA: ...`) e devolve `{id: {titulo, ca, ancora, epico}}`;
  `cobertura.py:mapa` cruza com as tarefas do plano e nomeia **quatro estados** — coberto, tarefa
  sem requisito (trabalho que ninguém pediu), requisito sem tarefa (pedido que ninguém planejou)
  e citação a requisito inexistente. O quarto **não é aviso: é erro que recusa gravar**, tratado
  em `plan_state.py:validate`. ⚠️ **Os quatro estados são o núcleo, não o total**: o módulo
  cresceu para cruzar o plano também contra os outros documentos de régua — `le_jornadas`,
  `le_artigos`, `le_pecas` e `le_passos` —, e desde 2026-08-13 o cruzamento com a lei corre nas
  DUAS direções (`artigos_sem_tarefa`: artigo que nenhuma tarefa representa, com número e nome).
  A lista viva dos baldes sai do próprio programa, não daqui:
  `python3 -c "import cobertura; print(sorted(cobertura.mapa({}, {})))"`. O docstring traz a medição que originou o módulo: num projeto
  real, 5 de 157 tarefas apontavam para algum dos 77 requisitos escritos — *"silêncio é o estado
  padrão de hoje; este módulo o torna impossível"*. `cobertura.py:resumo` é a linha única que
  todos os consumidores imprimem, pra que um só programa calcule o número.
- **`completude.py`** (novo em 2026-08-13, **263 linhas** nesta rodada) é o mesmo fio com os elos de cima e de
  baixo: **feature → requisito → tarefa → prova do tique** — e, desde 2026-08-16, o **quarto elo
  requisito → protótipo**: o requisito com campo `Jornada` é cruzado contra as superfícies do
  sidecar de protótipo (`le_superficies`, formato de `.claude/docs/prototipo/FORMATO.md`); jornada
  sem superfície real sai em `requisito_sem_prototipo`, jornada citada só em `lacuna:` sai como
  `lacuna_declarada` (fora da conta), e **sidecar ausente não esvazia o balde** — requisito com
  jornada sem sidecar nenhum é requisito sem protótipo. Ele não reparseia nada — a feature e o
  requisito saem do `cobertura`, a tarefa e a prova saem do `plan_state` —, lê **todos** os planos
  da pasta como um só (`_plano_unico`), porque requisito atendido por outro plano é requisito
  atendido, e separa de propósito as duas coisas que o "falta cobertura" solto misturava: `done`
  com prova abaixo de `EVIDENCE_MIN` é **mentira** (`tique_sem_prova`), tarefa não marcada é só
  trabalho que falta (`tarefa_pendente`). Uso: `python3 completude.py <features.md> <pasta-dos-planos>
  [<constituicao.md>] [<sidecar.prototipo.md>] [--json]`, saída 1 quando algum elo está furado.
  Suíte: `plugins/project-skills/lib/test_completude.py`.
- **`visual_page.py`** converte seis regras que viviam como prosa na SKILL.md em coisas
  impossíveis de violar — entre elas "nenhum rádio nasce `checked`", "`name` único por item",
  "ordem fixa decisions-box antes de feedback-box" e **"decisão/item sem nenhuma evidência crua
  na página é RECUSADO"**. O motivo escrito: *"prosa apodrece: a cópia do bloco `.decisions-box`
  colada na skill JÁ divergiu do template"*.
  - **O bloco de prova virou `<details>` que NASCE FECHADO**, com a contagem de linhas no
    cabeçalho clicável (`visual_page.py:r_evidencia`). Saída crua longa empurrava a decisão pra
    fora da tela, e a página existe pra decidir, não pra ler log. **Sem exceção por tamanho
    desde 2026-08-02**: a antiga `LINHAS_ABERTO = 6` deixava prova curta nascer aberta, e o dono
    mediu na tela quatro blocos abertos (4, 1, 6 e 3 linhas) que ele não pediu para ver. Sobrou
    uma válvula só: `"aberto": true` no spec força abrir — **revelar mais nunca esconde**, então
    esta é segura de deixar na mão de quem escreve. Bloco vazio não chega aqui: o validador
    recusa evidência sem `output`. [confirmado — `python3 plugins/visual/lib/test_visual_page.py`]
  - **`r_artefato()` emite a saída para ver o artefato grande.** A moldura fica pequena de
    propósito no fluxo do documento — artefato em tamanho natural quebra a leitura e empurra a
    decisão pra fora da tela —, e desde 2026-08-02 a barra carrega dois botões escritos pelo
    programa: **tela cheia** (a moldura INTEIRA em fullscreen, com a procedência junto, `Esc`
    volta) e **nova janela**. Três decisões, cada uma por um modo de falha: o link é
    `<a target="_blank">` e não `window.open()` porque bloqueador de popup mata o segundo e a
    página roda em `file://`; `.artefato:fullscreen` traz `background` próprio porque o
    navegador pinta branco por padrão e o tema escuro piscaria; sem Fullscreen API o clique cai
    em abrir-em-aba, nunca fica sem resposta. [confirmado — `python3 plugins/visual/lib/test_visual_page.py`]
  - **`erros_de_estilo()` recusa prosa em TODO campo de texto do spec** — título, corpo,
    pergunta, aviso, sumário. Quatro checagens: ≤ 140 caracteres por bullet, uma frase por
    bullet, sem conectivo de continuação abrindo, no máximo 6 bullets por bloco. Estourar é
    `exit 2` **sem escrever a página**, com a lista inteira de erros de uma vez. As regras e a
    calibração estão em `patterns.md §2.7`; o princípio que as gerou, no doc autoral
    `quality-goals.md`. [confirmado — `python3 plugins/visual/lib/test_visual_page.py`]
    ⚠️ **Desde 2026-08-03 a régua não mora mais aqui** — ela é `_shared/regua_texto.py` (§7.4),
    e o que sobrou neste módulo é a **declaração de perfil**: uma constante, `PERFIL = "pagina"`.
    A função homônima local continua existindo, mas só delega. O motivo é o mesmo que criou o
    módulo: enquanto a régua vivia dentro do gerador de página, plano, slide e texto de hook
    ficavam livres para inventar a própria forma. [confirmado — `git diff` do commit `7325d850`
    sobre `visual_page.py`: as constantes e as regexes saíram, entrou o `from regua_texto import`]
  - **`_tri()` dobra o corpo do problema e DERIVA o rótulo do dobrador.** O problema fica
    visível; consequência e proposta nascem fechadas, em `<ul>`. O texto do `<summary>` é o
    primeiro bullet da consequência mais a contagem do resto — promoção de conteúdo, não campo
    à parte, que seria onde amaciar um problema grave. `_placar()` acrescenta a contagem
    agregada no topo, sempre aberta. Medido na mesma página antes e depois: **89% → 46% de
    texto exposto de cara**. [confirmado — `python3 plugins/visual/lib/test_visual_page.py`]
  - **O `.tri` solto vira item de decisão quando há veredito** — `r_tri` emite o mesmo
    contrato do `item` (radios `fb-N` + `onFbChange` + textarea + contador em `ctx`), com o
    problema como título do feedback-head e o corpo do tri sem repeti-lo
    (`_tri(..., mostra_problema=False)`). Um bloqueio sobre o qual se decide não é
    informação, é item de decisão — mesmo desenho do `item`, com a profundidade do tri.
    [confirmado — `visual_page.py:r_tri`]
  - **O bloco `esquema` tira o desenho da mão de quem escreve o spec** (2026-08-20). Seis
    tipos — `escada`, `quadrantes`, `mapa`, `fluxo`, `glossario`, `placar` —, cada um uma
    função `_esq_*` que emite SVG/grid inline, sem lib e sem rede. O spec carrega só o
    CONTEÚDO. Nasceu de HTML artesanal redigitado a cada página pela válvula `raw_html`, e
    desenho redigitado diverge. Três decisões amarradas a um modo de falha: a cor sai de
    `var(--…)` do template e nunca de hex (hex fixo mente no tema claro); a seta do `mapa` é
    aparada na borda do retângulo (`_esq_borda`), porque seta de centro a centro entra por
    baixo da caixa; e o validador cobra a FORMA do dado — tipo conhecido, lista cheia, seta
    apontando pra caixa que existe, `estado` do `placar` dentro de `ESQ_ESTADOS` —, porque
    desenho meio montado vira buraco na página em vez de erro. O texto de dentro do desenho
    é a terceira isenção da régua de estilo (`patterns.md §2.7`): legenda de caixa de 130px
    não vira frase. **E o esquema virou PORTA da aprovação de documento** (2026-08-20): o
    `validate` recusa spec cujo bloco `aprovacao` com `doc_integral` não tem um `esquema`
    ANTES dele na ordem de leitura — a regra estava escrita na skill e não pegava nada; aqui
    ela pega (`visual_page.py:validate_spec`, comentário literal no código). Qual desenho
    cada documento canônico pede também saiu da prosa: `ESQUEMA_POR_DOC` mora no módulo e a
    skill aponta para a saída de `python3 visual_page.py schema`, *"porque lista de nome de
    documento copiada em texto é a que sai do lugar sem ninguém perceber"*. [confirmado —
    `python3 plugins/visual/lib/test_visual_page.py` → `285 passou · 0 falhou` neste run]
  - **`_plural()` existe DUAS vezes** — `visual_page.py:_plural` e `plan_state.py:_plural`, mesma
    assinatura, 2 linhas cada [confirmado — `grep -rn '^def _plural' --include='*.py' plugins/`
    devolve exatamente esses dois neste run]. Não é descuido: importar `plan_state` inteiro por
    um formatador de duas linhas custa mais que copiá-lo. Mesma lógica das três cópias de `_e()`
    logo abaixo.
- **`md2deck.py`** só transforma link de markdown em `<a>` quando o esquema é `http`, `https`,
  `mailto` ou relativo (`ESQUEMAS_OK`, conferido por `md2deck.py:url_segura` depois de tirar
  espaço e controle como o navegador faz): `javascript:`, `data:`, `file:` e o resto perdem o
  destino e fica só o texto, e o `href` escapa as duas aspas e sai com
  `rel="noopener noreferrer"` (2026-11-11). [confirmado — leitura de `url_segura` e `_link`;
  `python3 plugins/slides/lib/test_md2deck.py` → *"75 passou · 0 falhou"* neste run]
- **`_e()`** (god node) é o escape de HTML, e ele existe **cinco vezes** no repo —
  `visual_page.py`, `plan_state.py`, `branch_state.py`, `vistoria/lib/pagina.py` e
  `sec/lib/sec.py`. São implementações independentes, uma por emissor de HTML, não uma função
  compartilhada. [confirmado — `grep -rn --include='*.py' '^def _e('` neste run devolve os
  cinco]. ⚠️ **Escape de HTML não protege o shell**: onde o HTML carrega um comando para o
  dono copiar (o `git branch -d` da frente em `plan_state.py`), o valor passa por
  `shlex.quote` ANTES do `_e` (2026-11-11). E o `_e` do `branch_state.py` passou a escapar
  também a aspa simples (`&#39;`), porque o relatório usa atributo entre aspas simples.

### 8.8 `branch_state.py` — quais branches dá pra apagar

O problema, medido no cabeçalho: **`git branch --merged` mente por omissão** — só enxerga merge por ancestralidade, e squash-merge (o botão padrão do GitHub) produz sha novo.
- **`classify()`** (god node) devolve três categorias: `merged` (o git já reconhece), `equivalent` (conteúdo já na base por patch-id — exatamente o que o `--merged` perde) e `unique` (tem commit que só existe ali).
- A terceira é a razão de o módulo não apagar nada sozinho: *"uma limpeza em bloco mataria justamente o que você esqueceu de mergear"*.
- O único verbo que ESCREVE é `prune`, e ele exige nomes explícitos, cria tag de resgate antes de cada remoção e recusa branch com trabalho exclusivo.
- `BASE_FALLBACKS = ("main", "master", "trunk", "develop")`, `PARADA_DIAS = 30`.

### 8.9 `doc_lint.py` — lint mecânico do conteúdo da doc

Verifica afirmações da doc contra o repo real, nas quatro classes que o cabeçalho enumera:
env-var citada que nenhum arquivo lê, hash de commit que não resolve em `git cat-file`, ponteiro
`arquivo:N` morto, e contagem "N itens" seguida de lista com M≠N. Escape hatch: `<!-- lint:ignore TOKEN -->`
inline ou uma linha por token em `.claude/.project-doc/lint-allow.txt`. Roda só sobre o BODY —
o frontmatter fora, porque o hash8 da `doc-sig` confundiria o check de commit.

⚠️ **Desde 2026-11-12 o lint tem TRÊS saídas, não duas**:

- `0` limpo, `1` com FAIL e `2` **NÃO LIDO** — algum `--docs` não abriu, ou o escopo não
  tinha doc nenhum.
- Antes, doc que não abria devolvia lista vazia e o resumo dizia *"0 FAIL"*, um verde de
  medição que não houve.
- Hoje o resumo do stdout vira o aviso (*"NÃO LIDO: … o '0 FAIL' não vale"*), a mesma frase
  vai ao stderr, e a saída `--json` ganhou a lista `unread`.
- As regexes do lint também ficaram lineares (o padrão de caminho só nasce no início de um
  token; o de env var não atravessa linha), porque arquivo hostil de uma linha só travava a
  varredura.
- [confirmado — leitura do `main` e das regexes;
  `python3 plugins/project-skills/lib/test_doc_lint_nao_lido.py` → *"16 ok, 0 falhas"* neste run]

⚠️ **Depois do reset de história, o check 2 deste lint vira o mais barulhento do repo**: todo
hash citado em doc antiga deixou de resolver. [inferido — o mecanismo foi lido, o lint não foi
executado sobre os docs nesta rodada]

### 8.10 `doc_load.py` — quais documentos valem como RÉGUA hoje

Nasceu nesta rodada, em `plugins/project-skills/lib/doc_load.py`, com a skill
`skills/doc-load/SKILL.md` e a suíte `lib/test_doc_load.py` (`python3
plugins/project-skills/lib/test_doc_load.py` → *"53 passou · 0 falhou"* nesta passada).

Ele responde uma pergunta só, e responde por programa: **contra o que esta obra pode ser
julgada?** Três naturezas, com exigências diferentes (constantes `LEI`, `ACORDO` e o
minerado no topo do arquivo):

- **Lei** — `constituicao.md`, `quality-goals.md`, `constraints.md`. Vale com `ready` **ou**
  `approved`; só rascunho fica de fora. O comentário do arquivo diz por que não é mais
  estrito: exigir `approved` aqui *"apagaria o eixo de constituição de todo projeto que ainda
  não formalizou o de acordo"*.
- **Acordo** — `context.md`, `solution-strategy.md`, `glossary.md`, `architecture-intent.md`,
  `design.md`, `journeys.md`, `blueprint.md`, `features.md`. **Só** com `approved`, e o que
  teve o corpo mexido depois do de acordo sai como **reaberto**.
  ⚠️ **`design.md` só entra na cobrança de ausência quando o projeto TEM tela** (pente fino
  de 2026-08-21): `doc_load.py:tem_tela` reimplementa a MESMA regra de
  `hooks/lib-has-frontend.sh` (F2.2), a suíte cobra a paridade, e projeto sem tela sai com o
  denominador da lacuna reduzido (campo `canonicos` na saída). Existindo o arquivo, ele é
  lido normal — o que muda é só a cobrança do ausente, porque cobrança que não cabe ensina a
  ignorar cobrança.
- **Mapa** — os minerados (`architecture.md`, `patterns.md`, `data-stores.md`,
  `durability.md`, `runtime.md`). Serve para se situar; **nunca** para reprovar.

Campos da saída:
- `regua`, `marca_regua`, `ausentes` (mais `ausentes_lei`, `ausentes_acordo` e `ausentes_minerados`, a mesma lista separada por natureza), `dispensa`, `reabertos`, `correcoes_pendentes`.
- `anexos`: os sidecars de protótipo de `.claude/docs/prototipo/*.prototipo.md` (`le_anexos`), quarta natureza que **nunca** entra em `regua` nem em `marca_regua` — o protótipo troca de tela sem mudar a lei, e contaminar a marca congelada acusaria lei mexida à toa.
- Cada anexo sai com os dois gatilhos de reabertura nomeados (conjunto divergente do `conjunto-sig` · `design-sig` que não bate mais com o `anexo-de`).
- O formato do sidecar é lei própria: `.claude/docs/prototipo/FORMATO.md` (§1.10a de `patterns.md`).
- Ausência não é achado — projeto sem `constituicao.md` simplesmente não tem o eixo, e o programa não escreve nada em lugar nenhum: ele lê.

⚠️ **Mas ausência deixou de ser rodapé: desde 2026-08-12 ela abre o relatório.**
- O bloco `⚠️ LACUNA — N de 16 documentos canônicos não existem neste projeto` (15 em projeto sem tela — o denominador acompanha o campo `canonicos`) é a PRIMEIRA linha de `texto()`, com uma linha por natureza e o comando que a resolve ao lado (`/start escreve` para lei e acordo, `/doc extrai do código` para o mapa) — no fim da página, longe de qualquer ação possível, a lacuna era lida como enfeite.
- Quem cala o bloco é `dispensa.md` **com `motivo:` escrito**; dispensa sem motivo não cala e ainda ganha a linha que diz o que falta escrever.

⚠️ **E o bloco não é só aviso: ele PARA a missão.**
- A skill (`skills/doc-load/SKILL.md`, seção *"A oferta"*) manda que, saindo `⚠️ LACUNA`, nada mais aconteça — sem plano, sem código, sem abrir outro arquivo — até o dono ver o bloco literal e escolher entre preencher agora (chamando a skill que a própria saída nomeia) ou seguir sem régua assumindo o risco.
- Quem decide qual documentação o projeto vai ter é ele; silêncio não conta como resposta.
- Sem lacuna — ou com dispensa de motivo escrito — não há oferta e a missão segue direto.
- ⚠️ **Com o dono ausente, a espera vira pendência, não parada** — a mesma seção abre a saída para o modo autônomo (`/sprint`, headless): não espere resposta de quem não está lá; grave o bloco literal como pendência do relatório final e siga sem régua para o que falta.

⚠️ **A marca é a MESMA receita do shell, e isso é a decisão, não um detalhe.** É o `cksum`
POSIX do CORPO (frontmatter fora), reimplementado em Python para rodar onde não há shell, e
idêntico ao de `plugins/project-skills/hooks/lib-doc-mark.sh:doc_marca` — duas receitas
dariam dois números para o mesmo texto e a comparação nunca fecharia. A paridade está na
suíte, não na promessa.

⚠️ **Quem consome isto é PREÂMBULO, não etapa.** O par `/doc-load` → `/principles` abre toda
skill que especifica, planeja, implementa, testa ou revisa, e substitui a prosa *"leia a
constituição e o quality-goals"* que estava copiada com quatro redações diferentes. Em
conflito, **a régua do projeto ganha** — e a costura existe dos dois lados: a skill
`principles` já declara de si mesma que *"não decide o que ESTE sistema tem que ser: isso é
da constituição do projeto"*. Os arquivos que hoje abrem com o par se leem com
`grep -rl 'doc-load' plugins/*/skills/*/SKILL.md | grep -v 'skills/doc-load/'` (§2).

## 9. O knowledge graph como mapa de arquitetura

O módulo mudou de casa na fusão — o comando de hoje é
`python3 plugins/project-skills/lib/graph_map.py --project-root .`. Saída dele nesta passada:

```
stats: {'nodes': 6160, 'links': 8065, 'hyperedges_total': 12,
        'communities_named': 30, 'god_nodes': 60}
files listados: 40      hyperedges que passam o filtro: 6
```

Contra a medição de 2026-08-08 (`nodes: 3791`, `links: 4961`, `source_file distintos: 259`,
`built_at_commit: 2587006`, que não resolve mais: medição histórica que não dá para refazer).

Como ler esses números:

- ⚠️ **Eles valem para o `built_at_commit` da extração e só** (o `2587006` da medição antiga não resolve mais). Todo modo que ESCREVE doc roda `graphify update --force`
  antes, então mudam a cada rodada. O que é utilizável é o par número + `built_at_commit`.
- ⚠️ **Os 60 god nodes são o TETO, não uma medição** — `graph_map.py:build_map` corta em
  `top_gods=60`; o número não sobe nem que o repo dobre. Idem `files`, cortado em `top_files=40`.
- ⚠️ **Dos 12 hyperedges do grafo, 6 sobrevivem** ao filtro `hyper_min=0.85`.
- Comunidades nomeadas desta extração incluem `Fallow Report Generation`, `Marketplace Registry
  & Plugin Config`, `Documentation System (CLAUDE.md)`, `Context-Guard & Handoff Bridge`,
  `Graphify-Guard Net`, `Hook Config (PreToolUse)` e `Project-Doc Generator`.
- **É mapa, não verdade** — aponta onde olhar; confirme no código real.

Um god node deste grafo merece leitura como sintoma, não como componente: **`check()`**.
- Ele aparece definido em nove arquivos diferentes, todos suítes de teste, e nunca em código de produção [confirmado — `grep -rn --include='*.py' '^def check\('` neste run devolve `test_conformance.py`, `test_askq_lint.py`, `test_md2deck.py`, `test_plan_state.py`, `test_visual_page.py`, `test_journal.py`, `test_graph_map.py`, `test_doc_lint.py`, `test_pattern_check.py`, `test_branch_state.py`, `test_hook_contract.py`, `test_public_repo_check.py`].
- O fan-in alto dele não é acoplamento: é o **idioma de suíte deste repo** — sem framework, uma função `check(label, cond)` por arquivo, contador de ok/FAIL e uma linha de resumo no fim.
- `areas()` e `_make_project()` são a mesma coisa em escala menor: helpers de fixture dentro de `test_conformance.py` e `test_pattern_check.py`.

## 10. A receita de instalação — o manifest do bootstrap

`plugins/bootstrap/config/manifest.json` é a receita do que uma máquina nova instala. Chaves de
topo, lidas neste run: `version`, `description`, `marketplaces`, `skills`, `ferramentas_externas`.

Os marketplaces declarados, com quantos plugins cada um traz e quais nascem **desligados**
[derivado mecanicamente do arquivo neste run]:

```
agent-browser              1
claude-hud                 1
claude-plugins-official   14 plugins   desligados: claude-md-management, explanatory-output-style,  <!-- acopla-ok: saída derivada do próprio manifest, que é o ÍNDICE -->
                                                   github, security-guidance, sonatype-guide
impeccable                 1                                                       ← novo
obsidian-skills            1
openai-codex               1
pedro-plugins             26 plugins   desligados: graphify-guard  <!-- acopla-ok: saída derivada do próprio manifest, que é o ÍNDICE -->
voltagent-subagents       10 plugins   TODOS desligados  <!-- acopla-ok: saída derivada do próprio manifest, que é o ÍNDICE -->
```

O `pedro-plugins` declara os **26** plugins um a um — é isso que o `check_catalogo` compara <!-- acopla-ok: o manifest é o índice, e o check_catalogo é quem cobra a divergência -->
contra o `marketplace.json` (§10.2), e nesta rodada os dois conjuntos batem exatamente (a
diferença simétrica entre eles é vazia nos dois sentidos). Os dois plugins novos entraram
nele **ligados**, no mesmo commit de cada um, e o marketplace de terceiro `ponytail` saiu da
receita em 2026-11-14 (`523df32c`, *"o sync parava de religar o plugin que o dono removeu"*)
[confirmado — `git diff` do manifest desde a geração deste doc].

🔴 **A lista de desligados subiu para cinco e voltou para dois em 2026-08-08** (commit `3acb5335`), e o vaivém é a lição: `project-skills`, `vistoria` e `intent-guard` voltaram a nascer ligados. **Desligar de fábrica é decisão sobre quem instala, e ela envelhece junto com o plugin.** O `project-skills` nasceu desligado quando era esqueleto vazio; depois **recebeu sete skills** de outros plugins e continuou desligado — quem instalasse não receberia nenhuma delas, e nada acusava. O `intent-guard` estava fora por um defeito que já tinha sido consertado.

**Em 2026-08-09 a mesma lição cobrou mais dois:** `gauntlet` e `improve-workflow` passaram a nascer ligados. O caso do `gauntlet` mostra o custo do envelhecimento — o dono ligou o plugin na própria máquina para usá-lo, e a receita continuou dizendo o contrário; a saída que o `conformance.py` oferecia era *"rode o sync do bootstrap"*, que o **desligaria de volta** no meio do trabalho. Fica desligado só o `graphify-guard`, e é ele que separa "existe no catálogo" de "roda na máquina de quem instala".

⚠️ **Plugin desligado no manifest e LIGADO na máquina é desvio que o `conformance.py` acusa** — era o caso desta máquina de desenvolvimento para `project-skills` e `vistoria` antes do religamento, e por isso o desvio aparecia aqui em vez de no cliente.

⚠️ **Desde 2026-08-21 o merge de permissões pede CONSENTIMENTO, e desde a correção de segurança
de 2026-11 não há exceção.**

- **Por quê:** o `allow` de `config/settings-defaults.json` liga aprovação automática de
  comandos na máquina de quem instala — default de risco não nasce ligado (Artigo 2).
- **A trava:** o bloco `CONSENTIMENTO` de `plugins/bootstrap/hooks/lib/apply-config.sh` só
  mescla o bloco `permissions` quando a marca `~/.claude/pedro-plugins-permissions-ok` existe
  no disco.
- **Quem grava a marca:** o `/bootstrap` (setup, `apply-config.sh --consentir`), depois de
  mostrar a lista (`apply-config.sh --listar`).
- **A marca não é arquivo vazio: guarda o `sha256:` da lista de regras que o usuário viu,
  seguido das próprias linhas.** `cfgjson.py:cmd_consent_estado` a lê como:
  - `ok`;
  - `ausente`;
  - `antiga` (vazia, de versão anterior, ou adulterada);
  - `mudou` (com `+`/`-` por regra) — release que acrescenta regra invalida o "sim" antigo.
- **Sem marca válida**, env + flags seguem aplicados e as permissões esperam, com aviso na
  saída.
- A anistia antiga (uma permissão do Playwright citada em qualquer ponto do `settings.json`
  gravava a marca sozinha) foi removida.
- [confirmado — bloco `CONSENTIMENTO` de `apply-config.sh` e `cfgjson.py` lidos neste run]

**O que o allow aprova.** Nada que age fora da máquina nem roda código que o modelo escreveu
na hora:

- **Fora do allow:** `python*`, `node*`, `perl*`, `bun*`, `env*`, `xargs*`, `timeout*`,
  `WebFetch` e `browser_run_code`/`browser_evaluate`/`browser_file_upload`.
- **As únicas exceções são `python3` e `node` por script, não por diretório:**
  - `plugins/bootstrap/lib/script_audit.py` (novo em 2026-11-11) classifica cada script que as
    skills chamam e grava o retrato `config/plugin-scripts.baseline.json`;
  - quem cria processo, avalia texto como código, carrega código escolhido em tempo de
    execução, fala com a rede ou não dá para ler fica em `pedem_aprovacao` e ganha regra de
    `ask`;
  - o resto entra em `scripts` e ganha uma regra de `allow` com o caminho exato no cache do
    próprio marketplace (`cfgjson.py:_regras_de_scripts`, que reclassifica a cópia que está
    de fato no cache antes de liberar).
- **O `ask` fixo dos defaults é um só**, escrita dentro do cache
  (`Edit(/{{CLAUDE_DIR}}/plugins/cache/**)`, lido de `settings-defaults.json` neste run).
- **O teste de allow proibido reprova a CLASSE** (interpretador, embrulho, rede aberta, JS de
  navegador), não só os nomes já removidos.
- [confirmado — docstring de `script_audit.py` e `cfgjson.py:_regras_de_scripts`/`_regras_de_ask`
  lidos neste run; a suíte é `plugins/bootstrap/lib/test_script_audit.py`]

**O que o sync do hook instala.** O `session-sync.sh` chama o `apply.sh` sem argumento, e sem
`--install-new` o apply só liga e desliga o que já está instalado; marketplace de terceiro e
plugin novo do manifest viram um aviso (`systemMessage` + `additionalContext`) e esperam o
`/bootstrap`. [confirmado — `bash plugins/bootstrap/hooks/test_bootstrap_hooks.sh`]

### 10.1 Dependência externa de plugin — a terceira categoria do manifest

`ferramentas_externas.itens` lista binários que **plugins deste marketplace** precisam e que não são instaláveis via marketplace.
- A lista se lê do próprio manifest (`python3 -c "import json;print([i['comando'] for i in json.load(open('plugins/bootstrap/config/manifest.json'))['ferramentas_externas']['itens']])"` → `['graphify', 'jq', 'node', 'gh']` neste run).
- `node` e `gh` entraram no pente fino de 2026-08-21 — `node` porque o daemon de live-sync do `visual` e o renderizador do `archify` rodam nele (sem node os dois **avisam e degradam**, nenhum trava), `gh` porque as skills de `sprint` e `ship` conferem o run de CI por `gh run list/view`; `jq` carrega `requerido_por: []` de propósito (só o snapshot de máquina que CLONOU o repo o usa — acusar toda máquina sem jq seria alarme falso).
- O primeiro item, copiado literal:

```json
{"comando": "graphify", "pacote": "graphifyy",
 "instalar": "uv tool install graphifyy", "alternativa": "pipx install graphifyy",
 "licenca": "MIT", "requerido_por": ["graphify-guard"],
 "porque": "o graphify-guard procura graphify-out/graph.json e redireciona busca cega pro grafo;
            sem o binario ninguem cria esse diretorio e o guarda vira decorativo"}
```

A nota do bloco fixa a política: *"O bootstrap NAO instala sozinho — a skill setup confere e
oferece; o conformance acusa plugin habilitado com dependencia faltando (mesmo padrao do gate
meio-ligado)."* O `conformance.py:check_ferramentas_externas` **só cobra quando o plugin que
precisa está LIGADO** — quem não usa não é incomodado.

#### A statusLine é uma CADEIA de dois elos, e o de trás sai em silêncio

O `claude-hud` já era instalado pelo manifest, como marketplace e plugin. O que faltava era o
tratamento que o `graphify` tem: **alguém acusar quando ele está ligado e não está fazendo nada**.

A cadeia tem papéis distintos, e essa distinção é o cerne [confirmado — `ELOS_STATUSLINE` em
`conformance.py`]:

```
statusLine.command → context-guard-writer.sh   (ESCRITOR: grava o % da sessão)
                       └ encaminha via CLAUDE_STATUSLINE_FORWARD
                          → claude-hud/dist/index.js   (RENDERIZADOR: desenha a barra)
```

🔴 **Perder o escritor não quebra a tela** — e é exatamente por isso que passou. Medido em
2026-08-02 nesta máquina: `context-guard` habilitado, writer fora do comando, e o único
`/tmp/claude-context-pct-*` existente era um **fixture de teste de três dias antes**. Nenhuma
sessão real gravou. O guarda do context-guard depende desse arquivo para disparar; sem ele
nunca disparou, e a barra continuou perfeita o tempo todo.

`conformance.py:check_statusline_meio_ligada` cobra isso. Duas decisões de desenho que valem
copiar [confirmado — `test_conformance.py`, 6 casos]:

- **Procura no comando E no forward.** Olhar só o `statusLine.command` acusaria o renderizador
  toda vez que ele fosse o forward — que é o arranjo normal. Falso-positivo ensina a ignorar.
- **Cada elo carrega o próprio `conserto`**, porque o conserto é diferente por papel: o escritor
  volta com `/context-guard:setup`, o renderizador com `/claude-hud:setup`.

⚠️ **Trocar o `statusLine.command` sem mover o antigo para o forward mata o elo de trás.** Foi a
causa aqui, e o conserto preservou o comando anterior **inteiro** no forward — inclusive o
cálculo de `COLUMNS`, que se perderia se o forward fosse remontado à mão.

### 10.2 O contrato de forma (bootstrap v1.10.0) — regra, mecanismo e verificador

🔴 **Os DOIS mecanismos desta seção foram REMOVIDOS em 2026-08-09, a pedido do dono.** A regra (1), o output style `clean-style.md`, continua no ar e é hoje o contrato de forma inteiro. Os hooks (2) e (3), mais o `stop-regua-relato.py`, saíram do disco junto com o array `Stop` do `hooks.json` do bootstrap, e os checks que os cobravam saíram do `conformance.py` [confirmado — `git show b964df50 --stat` mostra os quatro arquivos deletados; `grep -c 'check_teto_rodou\|check_juiz_rodou' plugins/bootstrap/lib/conformance.py` → 0]. O que segue descreve o que existiu: leia como histórico do raciocínio, não como inventário do que roda.

Quatro peças, cada uma cobrindo o buraco da anterior — a (2b) nasceu em 2026-08-03.

**(1) A regra — `output-styles/clean-style.md`.** Frontmatter copiado literal:

```yaml
name: Clean Style
description: Resultado primeiro, prosa com teto, prova colada sem teto. …
keep-coding-instructions: true
force-for-plugin: true
```

O teto está escrito uma vez só, em prosa: *"até 6 linhas de prosa no total — 1 de resultado, até
4 de explicação, 1 de próximo passo. Esse é o único teto de tamanho que existe."* A prova vai
colada em bloco de código e **não conta no teto**. O arquivo também carrega a calibração que o
justifica: 71 respostas aprovadas contra 154 rejeitadas, e *"tamanho, bullets, header e primeira
linha são estatisticamente iguais nos dois grupos — forma não separa"*.

**(2) O mecanismo mecânico — `hooks/stop-prose-ceiling.py`** (Stop, 10s). Zero token. Conta
linhas de PROSA da última mensagem do assistente, tirando bloco de código e linha de tabela, e
bloqueia com `exit 2`. Constantes copiadas literal: `TETO_PADRAO = 6`, `MAX_BLOQUEIOS = 2`.

- **O teto nasce LIGADO.** `PROSE_CEILING_MAX` só AJUSTA o número — `0` ou lixo cai no padrão.
  Desligar exige `PROSE_CEILING=0`, que derruba o hook inteiro e é visível. O comentário registra
  por que a regra é essa: *"em 2026-07-30 este teto foi transformado em opt-in… A variavel nunca
  foi definida, entao o guarda ficou inerte e a primeira resposta seguinte ja estourou. Premissa
  que nasce desligada nao e premissa — e comentario."*
- Além do teto, três verificações sempre ligadas: **retórica no meio** (regex `RETORICA` com
  *"vale notar"*, *"dito isso"*, *"em outras palavras"*, *"deixa eu explicar"*, …), **menu de
  opções no fim** (*"decida e diga qual escolheu"*) e — **novidade desta rodada** — **veredito na
  1ª linha para pergunta fechada**.
- **A regra da pergunta fechada** tem três regexes e a interação entre elas é o desenho:
  `PERGUNTA_FECHADA` casa no FIM do texto do usuário (últimos 200 chars) coisas como
  `confirma|garante|passou|rodou|funciona|resolveu|terminou|fechou|pode|vale|preciso saber`;
  `PERGUNTA_ABERTA` **exclui** o caso em que um pronome interrogativo abre a frase
  (`como|por que|o que|qual|quando|onde|quem|quanto|explica|descreve`), porque *"'como faz pra
  funcionar?' pede explicacao, nao sim/nao — sem esta exclusao o guarda cobrava veredito de
  tudo"*; e `ABRE_COM_VEREDITO` aceita a primeira linha quando ela começa por
  `sim|nao|confirmo|nenhum|zero|passou|falhou|funciona|resolvido|pronto|feito|em parte|parcial|
  ainda nao|confirmado|inferido|depende`. Só reprova quando fechada **e não** aberta **e** a 1ª
  linha não abre com veredito. O comentário nomeia o caso real que a gerou: *"a resposta trouxe a
  varredura inteira, com prova, e nao dizia sim nem nao — e a devolutiva foi 'voce nao me
  respondeu'"*. [confirmado — leitura das três regexes e do bloco `if pergunta and …`]
- **Duas travas de honestidade.** `batida()` registra **TODA execução**, não só as que barram —
  o comentário explica: sem isso *"'o guarda nao rodou' e 'o guarda rodou e aprovou' sao
  indistinguiveis"*. E depois de `MAX_BLOQUEIOS` o hook **desiste** (senão trava a sessão), mas
  grava a desistência em `bypass.log` — teto conhecido, nunca silencioso.
- `CLAUDE_DIR = Path(os.environ.get("CLAUDE_CONFIG_DIR", Path.home() / ".claude"))`, e o
  comentário marca que é a **MESMA** regra do `lib/conformance.py:CLAUDE_DIR`: com `Path.home()`
  fixo, quem usa `CLAUDE_CONFIG_DIR` teria o hook escrevendo num lugar e o verificador lendo
  noutro — *"e o relatorio dizia 'nenhuma resposta furou o teto' com o teto furado"*.

**(2b) A régua nos BULLETS — `hooks/stop-regua-relato.py`** (Stop, 10s). **Nova nesta rodada.**
Zero token, como o vizinho. O buraco que ela fecha está escrito no cabeçalho: *"o canal do CLI
era o unico fora do alcance da regua… o relato que o modelo digita na resposta chegava ao dono
sem passar por regua nenhuma"*.

- **Divisão de trabalho declarada, pra não haver guarda em dobro**, literal do arquivo:
  *"teto de prosa -> VOLUME (quantas linhas) / esta regua -> os BULLETS (as linhas que abrem
  com •, - ou *)"*.
- **O perfil é `pagina` por DERIVAÇÃO, não por escolha** — o `regua_texto.py` define esse perfil
  como *«página, relatório, diagnóstico»*, e o relato de fim de turno é um relatório. O
  comentário barra explicitamente o outro candidato: **não** é o perfil `hook`, porque aquele
  proíbe `**` e crase por o canal do emissor de hook não renderizar markdown — e o canal do CLI
  renderiza.
- Bloco de código é PROVA e fica fora, como no vizinho. `MAX_BLOQUEIOS = 2` por resposta,
  estado em `REGUA_RELATO_STATE` (default `<CLAUDE_DIR>/state/regua-relato`), kill-switch
  `REGUA_RELATO=0`, fail-open em toda borda de infra.

**(3) O juiz de forma — `hooks/stop-forma-relato.py`** (Stop, 30s). É o
que regex não alcança: *"Nenhum padrao distingue '6 linhas densas' de '6 linhas vazias' — para
isso precisa de um leitor."*

- **Julga só a FORMA, em quatro critérios** nomeados no docstring: `limpeza` (sobra frase que não
  carrega fato?), `clareza` (dá pra agir depois de ler uma vez?), `didatica` (linguagem humana ou
  jargão?), `escaneabilidade` (o olho acha o resultado sem ler tudo?).
- **O gatilho tem duas partes, e a primeira é o dono do custo.** `usou_visual()` varre o turno
  de trás pra frente até o pedido humano e só deixa passar quem chamou a skill `visual`, digitou
  o comando ou escreveu em `.claude/visual/` (`MARCA_VISUAL`); qualquer outro fim de turno sai
  na batida `sem /visual no turno`, antes de gastar modelo. **O juiz é do `/visual`, não de todo
  fim de turno** — medido com o gatilho anterior (que era só o teste de relato): 463 julgamentos
  em 9 dias, ~25s cada, **US$ 19,26**, porque cada `claude -p` recarrega o `CLAUDE.md` global só
  pra devolver uma palavra.
- **A segunda parte é medida no próprio texto.** `e_relato()` exige as duas coisas: pelo menos um
  bloco de código (a prova colada) **E** `MIN_PROSA = 2` linhas de prosa fora dos blocos. O
  comentário registra a calibração: *"um relato bom e CURTO — o exemplo canonico tem 2 linhas de
  prosa e 4 de prova. Exigir 4 de prosa deixava passar exatamente os relatos que dao certo."*
- **A suíte do gatilho é `lib/test_forma_relato.py`** (5 casos, `PATH` sem `claude` pra medir só
  o gatilho): turno sem `/visual` não gasta modelo · skill, comando e página escrita chegam ao
  juiz · `/visual` de turno anterior não vaza pro turno seguinte.
- **O veredito é de uma linha só**, formato fechado no prompt: `PASSA` ou
  `REPROVA: <o defeito em ate 12 palavras, no imperativo>`. O prompt manda ser severo — *"na
  duvida entre PASSA e REPROVA, escolha REPROVA"* — e isenta a prova: *"Bloco de codigo e PROVA:
  nao conta como excesso, e a ausencia dele nao reprova."*
- **Anti-recursão explícita.** O subprocesso `claude -p` herdaria os hooks deste marketplace e
  chamaria o juiz de novo, então o filho roda com `FORMA_RELATO="interno"` — que desliga **sem
  sujar o log**. `FORMA_RELATO=0` é outra coisa: é o kill-switch do dono, e esse **grava batida**.
- **FAIL-OPEN em tudo que não for reprovação explícita**: sem `claude` no PATH, timeout
  (`TIMEOUT_S = 25`), `rc != 0`, saída vazia ou veredito ilegível → passa. *"Guarda que trava a
  sessao por infra e pior que guarda nenhum."*
- **Estado com variável própria**, e o comentário diz por quê: `FORMA_RELATO_STATE` existe porque
  *"isolar o teste via CLAUDE_CONFIG_DIR tirava a credencial do `claude -p` junto, e o juiz
  passava a aprovar tudo por fail-open"*. Default: `<CLAUDE_DIR>/state/forma-relato`.
  Modelo: `FORMA_RELATO_MODEL` (default `haiku`).
- **Teto conhecido, medido e escrito no arquivo**: com um `CLAUDE_CONFIG_DIR` sem credencial o
  `claude -p` sai com `rc=1` e "Not logged in", e o juiz aprova tudo em silêncio. O sintoma fica
  na batida como `juiz sem resposta`, e é isso que a checagem (3) abaixo cobra.

**(4) O verificador — `lib/conformance.py`.** Compara o estado VIVO da máquina contra o contrato
versionado, **em modo relatório: nunca escreve nada**. Decisão de projeto no docstring: *"a
ferramenta mostra o desvio, quem le decide."* Sai 0 conforme / 1 com desvio, e nunca bloqueia.

`Report.desvio(area, o_que, evidencia, conserto)` e `Report.conforme(area, o_que)` (os dois god
nodes desta fatia) são o formato único de saída: **todo desvio carrega evidência E o comando que
corrige**, e nenhuma checagem imprime nada por conta própria.

A lista de checagens, copiada literal da constante `CHECAGENS`:

```python
CHECAGENS = [check_plugins, check_claude_md, check_teto_unico,
             check_output_style, check_skills, check_hooks_duplicados,
             check_gates_enganosos, check_teto_rodou, check_juiz_rodou, check_bypass_teto,
             check_ferramentas_externas, check_catalogo]
```

As que carregam decisão de arquitetura:

- **`check_juiz_rodou` — a checagem nova desta rodada.** Lê `<CLAUDE_DIR>/state/forma-relato/batidas.log`
  e existe por um motivo declarado no docstring: *"O juiz de forma e fail-open por desenho: sem
  esta checagem, 'nao esta barrando' e 'nao esta rodando' voltam a ser indistinguiveis — o
  defeito original do teto."* Três saídas: (a) log ausente → *"o juiz de forma nunca executou"*,
  com o conserto apontando pro array `Stop` do `hooks.json` (*"hook fora dele e ignorado em
  silencio, e `claude plugin validate` passa mesmo assim"*); (b) `juiz sem resposta` > `julgou`
  → *"o juiz esta mudo"*, com a causa provável nomeada (credencial, `claude -p` com `rc=1`) e a
  régua de teste `claude -p --model haiku ok`; (c) última batida há mais de 24h → mudo por
  inatividade. **Só cobra de quem tem o `bootstrap` habilitado** — numa máquina sem o plugin não
  há guarda pra rodar, e acusar ali seria desvio inventado. [confirmado — leitura da função
  inteira; a suíte exercita os quatro ramos, ver §13]
- **`check_teto_rodou`** é o gêmeo mecânico, lendo `state/prose-ceiling/batidas.log`, e o
  docstring guarda a medição que criou a categoria: *"uma resposta de 9 linhas passou as 09:21 e
  o primeiro registro de bloqueio no disco era das 09:36… esta checagem chegou a carimbar
  'nenhuma resposta furou o teto' com o guarda mudo."*
- **`check_hooks_duplicados`** compara **por ferramenta**, não por string de matcher (o matcher é
  uma alternância). Do cache só vale a versão mais alta de cada plugin. E **só conta quem
  BLOQUEIA**: `bloqueia()` procura `permissionDecision`+`"deny"` ou `exit 2`, respeita o marcador
  `# conformance: default-warn`, e **assume o pior quando não consegue ler o arquivo**.
  `alvo()` só aceita token que carregue `${CLAUDE_PLUGIN_ROOT}/` (ou sem chaves) **e** resolva
  pra um script existente sob a raiz do plugin — os comentários registram os dois defeitos que
  isso fechou: `'<script>.sh 2>/dev/null'` virava dois alvos e o fantasma caía no "assume o pior",
  e token absoluto escapava da raiz porque `raiz / "/abs"` devolve `/abs`. O conserto sugerido
  **não manda cortar**: *"colisao so e DEFEITO quando os gates tem o MESMO proposito… Este item e
  para VOCE julgar, nao para cortar no automatico."*
- **`check_gates_enganosos`** pega duas coisas: gate marcado `off` no disco com o plugin dele
  ainda habilitado, e **`.mode` homônimo em duas pastas** — *"o defeito e a EXISTENCIA do
  duplicado, nao o valor dele — editar o inerte nao muda comportamento nenhum e nao avisa"*.
  Quando nenhuma cópia mora na pasta que ele sabe ler, ele **recusa eleger um vencedor**, porque
  o conserto apontaria pra uma pasta que nem existe.
- **`check_plugins`** distingue **AUSENTE de DESLIGADO** lendo `plugins/installed_plugins.json`
  (`_refs_instaladas`), porque `claude plugin enable` num plugin não instalado falha. Sem essa
  fonte, `None` → fail-open pro comportamento antigo.
- **`check_skills`** trata "declarada e não instalada" como **nota, não desvio**, e a
  justificativa é sobre quem recebe o repo: *"em maquina de outra pessoa isso viraria uma
  acusacao por skill que ela nunca pediu — e desvio permanente em quem nao usa ensina a ignorar o
  relatorio inteiro"*.
- **`check_catalogo`** compara o `marketplace.json` publicado contra a receita: plugin no catálogo
  que não está no manifest *"nunca chega em maquina nenhuma — e ninguem descobre, porque nada
  mais compara os dois lados"*. **Máquina sem o marketplace instalado sai calado.**
- **`check_claude_md`** mostra o diff mas **não prescreve a direção**, e oferece os dois `cp`:
  *"quem edita o repo de proposito quer o contrario de quem escreveu uma regra nova na maquina"*.
- Uma checagem que estoura **não derruba o relatório**: o loop do `main()` pega `Exception` e
  transforma em desvio da área `interno`.

## 11. Decisões de arquitetura

Cada uma é uma regra que sobreviveu a um defeito, com o arquivo e o símbolo onde ela mora.

- **O estado vem do arquivo, nunca do julgamento do modelo.** É a mesma forma em quatro
  módulos: `journal.py:fold`, `ledger.py:fold`, `plan_state.py` (autora uma vez, marca depois) e
  `conformance.py` (lê a máquina, não pergunta). Onde há LLM no caminho — o juiz de forma, o
  auditor de entrega do intent-guard — ele **escolhe de um conjunto fechado** ou emite **uma
  linha em formato fixo**, nunca redige o estado.
- **Fail-open na borda de infra; fail-loud quando há evidência.** Todo hook sai 0 sem `jq`, sem
  `python3`, sem raiz resolvível. Mas `pattern_check.restamp` **recusa escrever** sem `HEAD`
  (*"carimbo pela metade e pior que carimbo velho"*) e `scope_staleness` devolve `unknown` em vez
  de `fresh` quando o git falha. A direção do fail depende de qual erro é mais caro.
- **Guarda que não registra execução é indistinguível de guarda ausente.** Nasceu de uma medição
  (§10.2) e hoje é padrão: `stop-prose-ceiling.py:batida`, `stop-forma-relato.py:batida` e
  `stop-regua-relato.py:batida` gravam **toda** execução, e `check_teto_rodou` /
  `check_juiz_rodou` transformam a ausência em desvio.
  ⚠️ **A régua dos bullets grava `batidas.log` e `bypass.log` como os vizinhos, mas ainda não tem
  checagem no `conformance.py`** — se ela ficar muda, ninguém acusa. [confirmado — `CHECAGENS`
  não lista nada de `regua-relato`; o hook escreve em `state/regua-relato/`]
  O corolário: teto conhecido (o hook desiste após 2 bloqueios) vira **número visível**
  (`bypass.log` → `check_bypass_teto`), nunca silêncio.
- **Estado mutável mora em `~/.claude/…`, nunca dentro do plugin** — `${CLAUDE_PLUGIN_ROOT}` é
  cache reescrito a cada bump. E estado por-sessão em `/tmp` **tem que** ser chaveado por
  `session_id`, senão sessões concorrentes se contaminam (o escape do gate de plano, o cap de
  nudges, o anti-loop dos dois Stop hooks).
  ⚠️ **Desde o pente fino de 2026-08-21 o corolário é programa: payload SEM `session_id`
  libera (`exit 0`) em vez de cair num sentinela `unknown`** — o fallback `unknown` era um
  arquivo compartilhado por toda sessão sem id, exatamente o defeito cross-sessão que o
  context-guard v1.2.0 tinha consertado e que renascia por outra porta. Quem carrega a
  guarda se lê pelo comentário padrão dela:
  `grep -rl 'payload sem sessão' plugins/*/hooks/*.sh | wc -l` devolve **12** neste run.
- **Uma expressão só para resolver caminho, compartilhada pelos dois lados.**
  `hooks/lib-project-root.sh` para os hooks do gate de plano; `CLAUDE_DIR` idêntico entre
  `stop-prose-ceiling.py` e `lib/conformance.py`. Quando os lados divergem, **cada um fica
  coerente sozinho e o conjunto mente** — que é a falha mais cara porque não aparece em teste
  isolado.
- **Vendoring com fonte-da-verdade declarada e drift checável.** `_shared/` é a fonte; as
  cópias (a conta viva está em §7) são derivadas; `sync-shared.sh --check` acusa divergência e o gate A do commit roda isso.
- **Regra que vale para um artefato vale para todos os que o mesmo humano lê — então ela sai do
  gerador.** A régua de forma nasceu dentro do `visual_page.py` e virou `_shared/regua_texto.py`
  com **perfil por artefato** (§7.4). O corolário é o desenho: *"não existe perfil frouxo — o que
  o perfil declara é o que, NAQUELE artefato, não é redação"*. Uma segunda cópia da régua seria o
  defeito, não a solução: *"ela divergiria da primeira e cada lado ficaria coerente sozinho"*.
- **Contrato que muda de valor vira DADO, não prosa.** O R8 morava carimbado em SKILL.md, e
  trocar seis valores custou 45 substituições com três invertidas (§7.3). Hoje é
  `_shared/r8-tiers.json`: a vista humana é **gerada**, a casca **passa em `args`**, e a checagem
  A2 do commit barra quem voltar a carimbar. É a mesma regra do bullet acima, aplicada a número
  em vez de forma.
- **Stdlib-puro é requisito, não preferência.** Os dois `try/except ImportError` (`journal.py` →
  `collect_engine`, `organism.py` → PyYAML) existem porque a máquina do cliente pode não ter
  nada. O fallback de YAML **levanta erro** fora do subconjunto suportado em vez de produzir
  parse errado silencioso.
- **Regra em prosa apodrece; recorte não.** Está escrito em três lugares independentes:
  `askq-humanize.sh` (*"a regra… já existe em prosa no CLAUDE.md e não pegava"*), `visual_page.py`
  (*"a cópia do bloco colada na skill JÁ divergiu do template"*) e o `.gitignore` do repo
  (*"368 ocorrências do nome do dono entraram enquanto isto era só um parágrafo"*).
  O caso desta rodada é `doc_load.py` (§8.10): a instrução *"leia a constituição e o
  quality-goals do projeto"* estava copiada em prosa dentro de cada skill que julga alguma
  coisa, com quatro redações diferentes, e virou **programa** invocado como preâmbulo. O
  cabeçalho do arquivo nomeia o defeito que isso fecha: *"prosa copiada diverge no primeiro
  conserto, e a divergência é silenciosa — nenhum dos lados está errado sozinho"*.
- **No Windows, o interpretador é suspeito até responder.** O verde de ponta a ponta na
  perna Windows da CI custou uma varredura de classe, não um conserto de caso, e deixou três
  regras: (1) executor Python que chama shell pega o binário de `bash_posix()`
  (`_shared/bash_posix.py`, vendorado — `find plugins -name bash_posix.py | wc -l` devolve
  **7** neste run), porque o `bash` do PATH no Windows é o do WSL e, sem distro, responde
  reclamação em UTF-16 **com código 0** — a régua não é estar no PATH, é RESPONDER; sem bash
  nenhum, a suíte PULA o caso declarando, em vez de reprovar código certo; (2) todo leitor de
  arquivo declara `encoding="utf-8"` no `open()`, porque o default do Windows é cp1252 e o
  primeiro acento vira exceção (a varredura passou pelos leitores de `_shared/`, `plugins/` e
  `scripts/`); (3) caminho temporário sai de `tempfile.gettempdir()`, nunca de `/tmp` cravado
  (`plan_state.py:_sentinel_sessao`; o `collect_engine.py:discover_transcript`, que era o
  exemplo daqui, deixou o temporário de vez em 2026-11-11 — o sentinel dele foi para a pasta
  do usuário, §7.1). O que volta do resolvedor de shell ainda só é
  aceito se EXISTIR no disco (`plan_state.py:_roda_resolvedor`, as duas defesas no docstring).
  [confirmado — leitura dos três símbolos neste run]
- **O que vem do repositório é ENTRADA, não confiança** (rodada de segurança de 2026-11-11 a
  2026-11-14). Um clone pode trazer symlink, campo ou pasta com o nome que quiser, então todo
  valor lido de arquivo versionado passa por uma porta antes de virar caminho, argumento ou
  comando: gravação de estado sem seguir symlink (`escrita_segura.py`, §8), SHA validado antes
  de ir ao git (`journal.py:valid_sha`, `pattern_check.py:valid_sha`), id de plano conferido
  antes de virar nome de arquivo (`plan_state.py:id_de_arquivo_ok`), parte de caminho que sai
  da casa recusada (`casa_da_doc.py:casa`), irmão resolvido só no próprio marketplace
  (`resolve-plugin.sh`, §7), comando para o dono copiar por `shlex.quote`, estado de gate fora
  da árvore do projeto (`ledger.py:_estado_do_projeto`, §8.5) e analisador de terceiro rodando
  fora do projeto com versão fixa (`fallow_cmd.py`). A direção é a mesma do resto do repo:
  recusar dizendo o porquê, nunca seguir calado.
- **O gate compara com um retrato, não exige zero.** O gate E do `release-gate.sh` usa
  `.claude/hook-contract.baseline.json` e só barra o que **PIOROU** — o comentário do arquivo
  explica: *"os achados que já existiam e foram aceitos não travam ninguém, mas hook novo que
  bloqueia sem teto, sem botão de desligar ou com binário fixo é barrado"*. É o que impede a
  regra de apodrecer por ser severa demais.

## 12. Divergências vivas

- ⚠️ **O retrato numérico do contrato de hooks voltou a ficar atrás do repo — sem que o gate
  reclame.** O baseline registra **54 registros / 41 scripts / 42 achados**; a medição de hoje
  é **56 / 43 / 41** — os dois hooks dos plugins novos entraram sem achado nenhum (nomes no
  molde), e um achado 🟡 R5 sumiu (o `session-sync.sh` do bootstrap) [confirmado —
  `python3 -c "import json;d=json.load(open('.claude/hook-contract.baseline.json'));print(d['entries'],d['scripts'],len(d['findings']))"`
  contra `python3 scripts/hook_contract.py | head -1` e `| tail -3`, neste run]. O gate E
  compara **achados**, não contagem, e nada PIOROU:
  `python3 scripts/hook_contract.py --baseline .claude/hook-contract.baseline.json` imprime
  *"Nenhum achado. Todos os hooks batem com o contrato."* Regravar o retrato é o que faria o
  número voltar a descrever o repo.
- ⚠️ **Um achado 🔴 ALTA aceito, não resolvido**: `ship/pre-deploy-test-check.sh` bloqueia com
  `exit 2` e não tem teto de devoluções (`R1-cap-ausente`, sob o cabeçalho
  `plugins/ship/hooks/pre-deploy-test-check.sh` do relatório). Está no
  baseline, então não trava commit — mas continua sendo o único hook do repo que pode devolver
  para sempre. O scanner passou a enxergar hook em Python em 2026-12-05: bloqueio é
  `sys.exit(2)` ou `return 2` dentro de `main()` quando o arquivo termina em
  `sys.exit(main())` (`hook_contract.py:_py_blocks`), e teto é `if <contador> >= <CONSTANTE>:`
  (`CAP_PY_COUNTER`, estrito de propósito — *"detectar cap inexistente é o erro CARO"*). Com
  isso a régua de artefato passou a ser lida como quem **bloqueia**, e o teto novo dela é o
  que a mantém fora do `R1` [confirmado — `hook_contract.measure` sobre
  `pretooluse-artefato-regua.py` devolve `blocking: pyReturn2Main` e `cap.counter` na linha
  do `TETO_DEVOLUCOES`; `python3 scripts/test_hook_contract.py` → `OK` neste run].
- ⚠️ **`pi-plugins/` no disco, untracked e gitignorado** (`.gitignore:71`). Não é fonte de nada;
  quem der `grep` na raiz do repo vai encontrar código duplicado que não é distribuído.
- ⚠️ **A atribuição de terceiro do `archify` não está mais em lugar nenhum rastreável.**
  `grill-me` carrega `author` de terceiro no `marketplace.json` (`grill-with-docs`, que também
  carregava, saiu do catálogo — §5); a entrada do `archify` não. A procedência vivia em mensagem de commit, e a história foi recriada. [confirmado —
  leitura do catálogo]
- ⚠️ **Todo hook de plugin só carrega no `SessionStart`**, então sessão já aberta no momento
  da instalação fica descoberta até o próximo `/clear`. O registro disso morava no cabeçalho
  dos três `Stop` do bootstrap, que saíram do disco em `b964df50` (§10.2) — hoje o bootstrap
  não registra nenhum `Stop` (§6), e a limitação vale igual para os hooks novos.

## 13. Verificação

As suítes `plugins/*/lib/test_*.py` que ESTA passada executou — **14 das 95 que o repositório
tem hoje** (`ls plugins/*/lib/test_*.py | wc -l` neste run); quem roda todas é a esteira
(`bash scripts/suite.sh`), nunca esta lista —, saída literal da última linha de cada uma:

```
plugins/bootstrap/lib/test_conformance.py       :: 57 ok · 0 FAIL
plugins/branches/lib/test_branch_state.py       :: OK
plugins/guardrails/lib/test_askq_lint.py        :: ── 54 passou · 0 falhou ──
plugins/intent-guard/lib/test_ledger.py         :: test_ledger: OK
plugins/project-skills/lib/test_doc_lint.py     :: TODOS OS 44 CHECKS PASSARAM   # acopla-ok: saída literal da suíte
plugins/project-skills/lib/test_doc_load.py     :: 53 passou · 0 falhou
plugins/project-skills/lib/test_graph_map.py    :: TODOS OS 23 CHECKS PASSARAM   # acopla-ok: saída literal da suíte
plugins/project-skills/lib/test_journal.py      :: TODOS OS 123 CHECKS PASSARAM  # acopla-ok: saída literal da suíte
plugins/project-skills/lib/test_organism.py     :: test_organism: abertura apresenta o herdado item a item (S-12) ✓
plugins/project-skills/lib/test_pattern_check.py:: TODOS OS 101 CHECKS PASSARAM  # acopla-ok: saída literal da suíte
plugins/project-skills/lib/test_plan_state.py   :: OK
plugins/project-skills/lib/test_cobertura.py    :: OK
plugins/slides/lib/test_md2deck.py              :: 75 passou · 0 falhou
plugins/visual/lib/test_visual_page.py          :: 285 passou · 0 falhou
```

⚠️ **Cinco caminhos dessa lista mudaram sem que uma linha de teste mudasse** — as suítes de
doc saíram de `plugins/project-doc/lib/` e as de plano de `plugins/visual/lib/` para
`plugins/project-skills/lib/`. Quem tiver comando de teste decorado do run anterior recebe
"No such file or directory", não falha de teste.

As suítes de hook do portão de plano, que nasceram nesta rodada:

```
$ bash plugins/project-skills/hooks/test_plan_gate.sh    →  ── 120 passou · 0 falhou ──
$ bash plugins/project-skills/hooks/test_portao_unico.sh →  ── 6 passou · 0 falhou ──
$ bash plugins/project-skills/hooks/test_motor_gate.sh   →  OK (26 checks)
$ bash scripts/sync-shared.sh --check                    →  OK: cópias vendored idênticas a _shared/
```

**As cinco suítes que nasceram com a régua de forma** (§7.4), executadas nesta passada
[confirmado — saída literal de cada uma]:

```
$ python3 _shared/test_regua_texto.py                    →  71 passou · 0 falhou
$ python3 scripts/test_regua_call_check.py               →  20 asserts ok ✓ (0 gerador fora da régua hoje)
$ python3 plugins/visual/lib/test_regua_audit.py         →  OK
$ python3 plugins/guardrails/hooks/test_artefato_regua.py →  27 checks ok, 0 falhas
$ python3 _shared/r8_tiers.py check                      →  OK: R8 servido de _shared/r8-tiers.json
```

**Três suítes nasceram na rodada de consertos**, e as três cobrem exatamente o que não tinha
teste: os dois gates e a leitura do arquivo de plano pela skill de handoff. Saída literal
[confirmado — as três executadas nesta passada de `/doc-touch`]:

```
$ bash    .claude/hooks/test_release_gate.sh              →  OK (73 checks)
$ bash    plugins/visual/hooks/test_exitplan_gate.sh      →  OK (14 checks)
$ python3 plugins/handoff/lib/test_handoff_skill.py       →  OK
```

**As suítes da rodada de QA desta passada** — todas em `scripts/`, e todas cobrindo
*cobradores*, não código de produto: a primeira mira esta doc (§7), a segunda o `README.md`
e a terceira a lei da própria skill de autópsia. Saída literal [confirmado — as três
executadas nesta passada de `/doc-touch`]:

```
$ python3 scripts/test_doc_vendoring_counts.py            →  ok
$ python3 scripts/test_readme_counts_check.py             →  todos verdes
$ python3 scripts/test_autopsia_check.py                  →  tudo verde
```

**O cobrador que nasceu no pente fino de 2026-08-21** — `scripts/test_regua_hook_msgs.py`
mede a linha LITERAL que todo hook shell emite (`hj_deny`/`hj_block`/`systemMessage` e as
atribuições de `MSG`/`CTX`) contra o teto do perfil `hook` da régua de texto, fechando o
furo que a checagem I declarava (ela só cobre gerador **Python**; hook shell ficava fora).
As recusas dos hooks foram reescritas em cabeçalho + bullets na mesma passada, para caber no
teto. Isenção por linha: `msg-ok: <motivo>`. Saída literal nesta passada:

```
$ python3 scripts/test_regua_hook_msgs.py  →  regua-hook-msgs: OK — 129 hooks medidos, nenhuma mensagem acima do teto.
```

Elas TÊM cobrador de commit — o **check J** do `release-gate.sh` roda
`scripts/test_*.py` e `scripts/test_*.sh` quando o commit toca `scripts/`, `hooks/` ou
`.gitattributes`, e reprova também o **glob vazio** (suíte renomeada não pode deixar o gate
verde sem rodar nada).

⚠️ **Os checks que a suíte do release-gate ganhou nesta rodada cobrem um falso positivo do
GATILHO, não de uma checagem.** (Quantos ela tem hoje sai do próprio comando:
`bash .claude/hooks/test_release_gate.sh | tail -1`.)

- **O defeito:** o gate lia o corpo de um heredoc como se fosse comando. Texto colado dentro
  de um `<<EOF` que **mencionasse** as palavras do gatilho (`git commit`) disparava o gate e
  bloqueava a edição — aconteceu 3× em 2026-08-09.
- **O conserto:** `.claude/hooks/release-gate.sh:sem_heredoc` apaga o corpo do heredoc antes
  do `re.split` que tokeniza o comando.
- **Os dois casos novos da suíte:** *"corpo de heredoc não dispara o gatilho"* e *"o comando
  real DEPOIS do heredoc continua disparando"*.
- [confirmado — `bash .claude/hooks/test_release_gate.sh` → `OK (73 checks)` neste run]

⚠️ **`.claude/hooks/test_release_gate.sh` fica FORA dos dois globs do check D/F** — ela mora em
`.claude/hooks/`, não em `plugins/<nome>/`, então nenhum commit a dispara automaticamente.
Nem o check J a alcança: os globs dele são `scripts/test_*` e `plugins/*/hooks/test_*.py`,
e ela não casa nenhum dos dois. [confirmado — a régua do
gate está em `patterns.md` §5.2]

**As suítes que nasceram depois da geração deste doc e cobrem o que ele passou a descrever**
— os dois plugins novos e a rodada de segurança de 2026-11-11 a 2026-11-14. Saída literal da
última linha [confirmado — todas executadas neste run]:

```
$ bash    plugins/pr-externo/hooks/test_pr_externo_hook.sh        →  tudo ok
$ python3 plugins/pr-externo/lib/test_pr_externo.py               →  tudo ok
$ python3 plugins/visual/lib/test_visual_server.py                →  122 ok, 0 falhas
$ python3 plugins/intent-guard/lib/test_estado_fora_do_repo.py    →  19 ok, 0 falhas
$ python3 plugins/project-skills/lib/test_escrita_segura.py       →  50 ok, 0 falhas
$ python3 plugins/project-skills/lib/test_pattern_check_seguranca.py → TODOS OS 86 CHECKS PASSARAM
$ python3 plugins/project-skills/lib/test_doc_lint_nao_lido.py    →  16 ok, 0 falhas
$ python3 plugins/project-skills/lib/test_regex_lineares.py       →  test_regex_lineares: 57 ok, 0 falha(s)
$ python3 plugins/project-skills/lib/test_journal_segredos.py     →  test_journal_segredos: 117 ok, 0 falha(s)
$ python3 plugins/project-skills/lib/test_decisoes_seladas_chave_exata.py → 25 ok, 0 falhas
$ python3 plugins/bootstrap/lib/test_script_audit.py              →  56 ok · 0 FAIL
$ python3 plugins/fallow/lib/test_fallow_pin.py                   →  test_fallow_pin: 0 falha(s)
$ python3 scripts/test_hooks_subida_termina.py                    →  8 ok · 0 falha(s)
```

Uma suíte antiga ganhou casos na mesma rodada, sem ter nascido nela (criada em `b18c40b9`,
2026-08-08; reescrita em 2026-11-11 — `git log --diff-filter=A -- _shared/test_resolve_plugin.py`):

```
$ python3 _shared/test_resolve_plugin.py                          →  OK (59 checks)
```

O `dual-git` tem suíte em shell (`plugins/dual-git/lib/test_devgit.sh`), que esta passada
não executou.

### 13.1 As duas suítes que cobrem o código novo desta rodada

- **`plugins/bootstrap/lib/test_conformance.py` — 57 checks em 30 funções `teste_*`** <!-- acopla-ok: saída literal da execução e do grep citados logo abaixo -->
  [confirmado — `grep -c "^def teste_"` neste run devolve `30`; a execução imprime `57 ok · 0
  FAIL`]. A função `teste_juiz_de_forma_mudo()`, que exercitava os quatro ramos do
  `check_juiz_rodou`, saiu junto com ele (§10.2): `grep -c 'teste_juiz_de_forma_mudo'` no
  arquivo devolve 0, e `CHECAGENS` não lista mais `check_teto_rodou` nem `check_juiz_rodou`.
- **`plugins/bootstrap/hooks/test_bootstrap_hooks.sh`** — a contagem é a última linha da
  execução, `104 ok · 0 FAIL` neste run [confirmado — execução; os blocos do juiz de
  forma e da régua de bullets saíram da suíte junto com os hooks de `Stop` que eles cobriam
  (§10.2, remoção de 2026-08-09)]. O bloco do **consentimento de permissões** (pente fino de
  2026-08-21, §10) segue: sem a marca no disco o merge entrega env + flags e deixa o `allow`
  de fora; com a marca, o `allow` dos defaults entra inteiro; um texto solto no
  `settings.json` não vale como marca — os casos estão na saída da suíte, sob
  *"-- permissões só entram com a marca de consentimento"* e *"-- um texto solto no
  settings.json não vira consentimento"*. Os blocos mais novos são da correção de segurança
  de 2026-11-11 (§10): *"-- allow padrao nao aprova o que age fora da maquina"*, *"-- C1:
  nenhum script que executa comando tem regra de allow"*, *"-- I2: a marca guarda o hash da
  lista aprovada"* e *"-- o SessionStart avisa do que é novo e não instala nada sozinho"*.

### 13.2 Contrato dos hooks

```
$ python3 scripts/hook_contract.py          (recorte da saída deste run; o "│ comando" de cada achado foi omitido)
Contrato dos hooks — 56 registros, 43 scripts distintos

plugins/bootstrap/hooks/hooks.json
  🔴 ALTA  R6-nome-evento-errado post-plugin-command.sh: o nome diz que roda em 'post', mas está registrado em posttooluse:24
  🔴 ALTA  R6-nome-fora-do-molde session-sync.sh: o nome não diz quando roda nem se barra — molde: <evento>-<verbo>-<assunto> (…):8
  … + os demais achados 🔴 R6-nome-* (39 no total)
plugins/ship/hooks/pre-deploy-test-check.sh
  🔴 ALTA  R1-cap-ausente     bloqueia (exit2) e não tem teto de devoluções:407
plugins/project-skills/hooks/sessionstart-doc.sh
  🟡 MÉDIA  R5-sem-failopen    usa python3 sem guarda de ausência (command -v … || exit 0):185

Total: 41 achado(s) — 40 alta · 1 média · 0 baixa
```

⚠️ **O relatório agrupa pelo ARQUIVO onde mora a prova, não uma linha por achado**: os
`R6-nome-*` saem sob o `hooks.json` do plugin (o defeito é o nome registrado ali), e `R1`/`R5`
sob o próprio script (o defeito é o corpo dele); o número depois do último `:` é a linha
nesse arquivo.

O rodapé da própria ferramenta é a régua de como usar isso: *"Cada achado é ONDE OLHAR, não
veredito. Confira no arquivo antes de consertar."*

⚠️ **Os 39 achados `R6-nome-*` são de RÉGUA NOVA, não de código novo.**

- O scanner passou a cobrar um molde de nome (`<evento>-<verbo>-<assunto>`, com lista fechada
  de verbos), e quase todo hook do repo é anterior a ele — inclusive os do `project-skills`,
  que só mudaram de diretório.
- Os hooks dos dois plugins novos (`sessionstart-avisa-privado.sh`,
  `pretooluse-barra-pr-externo.sh`) nasceram no molde e não somam achado.
- Sobrou **um** 🟡 R5, o do `sessionstart-doc.sh`; o do `session-sync.sh` do bootstrap não
  aparece mais (`python3 scripts/hook_contract.py | grep -B1 'MÉDIA'` neste run).

⚠️ **A queda de registros ao longo das últimas rodadas não removeu comportamento**:

- São os três `ExitPlanMode` virando um portão único que chama os outros dois (§6).
- O total corrente é o que a primeira linha do comando imprime — nunca um número copiado dela.
