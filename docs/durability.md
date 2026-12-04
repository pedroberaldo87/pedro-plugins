---
generated: 2026-12-03
generated-commit: 32bcbfd1
project: pedro-plugins
scope:
  - .gitignore
  - .git/info/exclude
  - plugins/project-skills/lib/plan_state.py
  - plugins/project-skills/lib/cobertura.py
  - .claude/suite-congela.baseline.json
  - .claude/fio-morto.baseline.json
  - .claude/custo-gatilho.baseline.json
  - .claude/desacoplamento.baseline.json
  - .claude/decisoes-seladas.md
  - plugins/project-skills/lib/decisoes_seladas.py
  - plugins/project-skills/lib/andamento.py
  - plugins/project-skills/hooks/posttooluse-andamento.sh
  - plugins/handoff/skills/handoff/SKILL.md
  - _shared/green-cache.sh
  - plugins/project-skills/lib/journal.py
  - plugins/bootstrap/hooks/hooks.json
  - plugins/bootstrap/hooks/session-sync.sh
  - plugins/bootstrap/hooks/lib/snapshot.sh
  - plugins/bootstrap/hooks/lib/git-sync.sh
  - plugins/bootstrap/lib/conformance.py
  - plugins/intent-guard/lib/ledger.py
  - plugins/context-guard/hooks/context-guard-reset.sh
  - plugins/guardrails/hooks/scope-cop.sh
  - plugins/guardrails/hooks/askq-humanize.sh
  - plugins/visual/server/visual_server.mjs
  - plugins/visual/skills/visual/config.default.json
  - .claude/hook-contract.baseline.json
  - plugins/bootstrap/hooks/post-plugin-command.sh
  - plugins/dual-git/bin/devgit
  - plugins/dual-git/lib/fechar.sh
  - plugins/dual-git/hooks/sessionstart-avisa-privado.sh
  - plugins/pr-externo/lib/pr_externo.py
  - plugins/project-skills/lib/escrita_segura.py
verified-by:
  - plugins/bootstrap/hooks/test_bootstrap_hooks.sh
  - plugins/bootstrap/lib/test_conformance.py
  - plugins/intent-guard/lib/test_ledger.py
  - plugins/project-skills/lib/test_journal.py
  - plugins/project-skills/lib/test_plan_state.py
  - plugins/project-skills/lib/test_cobertura.py
  - plugins/handoff/lib/test_handoff_skill.py
doc-sig: pedro-plugins/.gitignore@gen=3.8#7539c9d8
---

# Durabilidade

Par obrigatório de **data-stores.md**: cada depósito listado lá tem um bloco aqui — inclusive (e principalmente) os que não têm cobertura nenhuma.

Cobertura, neste documento, significa uma coisa só: **está rastreado pelo git E existe no remote**. Nada mais protege nada aqui.

🔴 **Leia o §0 antes de qualquer outra seção.** Hoje o repositório trocou de história, e o efeito é maior que o de qualquer regra de `.gitignore` já escrita aqui.

---

## 0 · O corte de hoje: a história anterior não está no remote

[confirmado, rodado nesta sessão] O repo foi recriado como **um commit órfão**, sem ancestral comum com a história anterior. A história antiga continua no disco desta máquina, alcançável por refs locais — e **só por elas**.

⚠️ **O quadro deste parágrafo mudou em 2026-08-10, e para melhor** — o trabalho que vivia só
na branch foi publicado, então o remote deixou de reter um commit só. O corte órfão continua
verdadeiro (a história ANTERIOR a `2587006` segue fora do remote); o que caiu foi o segundo
risco, o de "quase tudo só existe nesta máquina".

⚠️ **Remedido em 2026-12-03: a história foi reescrita de novo, e todo hash citado abaixo
(e no resto deste documento) deixou de resolver.** `git cat-file -t` falha para `2587006`,
`196a7ca`, `f1ba311`, `d743f10`, `086351b`, `251d6ac`, `bfbe936` e os demais testados. A
raiz de hoje é outra, com a mesma data. O bloco de 2026-08-10 logo abaixo fica como
histórico; o estado medido neste run é este:

```bash
$ git log --reverse --format='%h %ad %s' --date=short | head -1
2dd4123e 2026-07-31 pedro-plugins: marketplace de plugins para Claude Code
$ git rev-list --count HEAD                          # 661
$ git rev-list --count --all                         # 1389
$ git rev-list --count --tags --not HEAD --remotes   # 721 — só alcançáveis por tag LOCAL
$ git log --tags --not HEAD --remotes --reverse --format='%h %ad' --date=short | head -1
61a20456 2026-04-07
$ git ls-remote --heads origin | wc -l               # 5  (main entre elas)
$ git ls-remote --tags origin | wc -l                # 0
$ git tag -l | wc -l                                 # 30 (9 archive/ · 17 rescue/ · 4 resgate/)
```

- [confirmado] O quadro de fundo não mudou: a história anterior a 2026-07-31 (o commit mais
  velho só-local é de 2026-04-07) e as tags de resgate seguem **só nesta máquina** — o remote
  continua com zero tags. Das 30 tags locais, **24** não têm ancestral comum com o `HEAD`
  (`git merge-base HEAD <tag>` vazio), todas `archive/`, `rescue/` ou `resgate/`.
- [confirmado] `refs/heads/main` local **deixou de ser** a história antiga: hoje aponta para
  a história nova, igual a `origin/main`. O que segura a história antiga são só as tags.

```bash
$ git log --format='%H %cI %s' | head -1
196a7ca48e2a1adb1e6b6c1144ea03e398891843 2026-08-10T12:12:43-03:00 feat(bootstrap): 1.17.0 — instalar deixa de exigir jq…

$ git rev-list --count HEAD          # alcançável do HEAD/remote
216
$ git rev-list --count --all         # alcançável de QUALQUER ref local
515

$ git ls-remote --heads origin
196a7ca…  refs/heads/main
196a7ca…  refs/heads/metodologia-vira-mecanismo
435cfa8…  refs/heads/publicar
$ git ls-remote --tags origin
(nenhuma saída)
```

- [confirmado] O remote tem **três** branches e **zero** tags. As 216 do `HEAD` estão
  offsite; as 299 restantes (515 − 216) seguem só nesta máquina, e continuam sendo a
  história anterior ao corte mais o que nunca foi empurrado.
- ⚠️ **A tag de resgate `archive/main-orfa-2026-08-10`, criada nesta rodada antes de
  reapontar a `main` local, é LOCAL** — `git ls-remote --tags` segue vazio. Rede de
  segurança que mora na mesma máquina do risco não é backup.
- [confirmado] `git merge-base HEAD archive/docs/readme-20260728` devolve **vazio** — não há ancestral comum entre a história nova e a antiga.
- [confirmado] A história antiga vive em `refs/heads/main` (local, `f1ba311`, **291** commits, o mais antigo `d743f10` de `2026-04-07T23:51:34-03:00`) e nas **6** tags `archive/*`, todas com o objeto presente localmente (`git cat-file -e` OK nas seis).
- [confirmado] O working tree atual está limpo e a branch de trabalho é `publicar`, apontando para o mesmo commit do remote:
  ```bash
  $ git status -sb
  ## publicar...origin/main
  ```

**Consequência de durabilidade, sem maquiagem:** [confirmado] **395 commits** — toda a história de 2026-04-07 até 2026-07-31 10:10, mais as 6 tags de resgate do `/branches` — passaram de *cobertos* para *existentes em uma única máquina*. Nenhum `git push` da configuração atual os leva: o push empurra `publicar → origin/main`, e nada mais. Perder este Mac hoje perde a história inteira e mantém só o retrato de hoje.

⚠️ [inferido] `git gc` agressivo depois de `refs/heads/main` e as tags saírem do caminho apagaria esses objetos sem aviso — objeto não alcançável por ref nenhuma é lixo do ponto de vista do git. Enquanto as refs locais existirem, os objetos ficam.

---

## 1 · O mecanismo: git + o remote no GitHub. Só isso.

[confirmado] Não há camada de backup própria. O que protege o que está rastreado é o histórico do git local mais o remote `origin`:

```bash
$ git remote -v
origin	git@github.com:pedroberaldo87/pedro-plugins.git (fetch)
origin	git@github.com:pedroberaldo87/pedro-plugins.git (push)
```

- **Quem copia:** o próprio `git push`, manual na esmagadora maioria dos casos (a exceção é o §1.1).
- **Para onde:** GitHub, `pedroberaldo87/pedro-plugins`, via SSH.
- **Offsite:** sim — o remote está fora da máquina de trabalho.
- **Frequência:** a cada push. Não há agendamento (§1.2).
- **Retenção:** [confirmado, remedido em 2026-12-03] o `HEAD` — igual à `main` do remote — alcança **661** commits (`git rev-list --count HEAD`; eram 1 até 2026-08-10 e 216 depois da publicação daquele dia). Ainda não é "histórico completo do git": a história anterior ao commit órfão continua fora — ver §0.
- **Tamanho:** [confirmado, HEAD = `cc9aefe7`] `du -sh .git` → **40M**; `git ls-files | wc -l` → **812** arquivos rastreados.
  ⚠️ **Parte dos 40M ainda é objeto que o remote não tem** — os **721** commits só alcançáveis por tag local (§0).
- [confirmado] `git ls-files -i -c --exclude-standard | wc -l` → **0**: nenhum arquivo ignorado ficou rastreado por engano. Essa é a régua escrita no cabeçalho do próprio `.gitignore`.

Distribuição do que está rastreado hoje (derivado mecanicamente no run de 2026-12-03):

```bash
$ git ls-files | awk -F/ '{print $1}' | sort | uniq -c | sort -rn
 636 plugins   # acopla-ok: saída crua do comando acima, medida no run
  85 scripts
  32 _shared
  26 docs
  17 .claude
   3 .github
   1 README.md   (+ README.pt-BR.md, SECURITY.md, CONTRIBUTING.md, LICENSE,
                   GEMINI.md, AGENTS.md, .windsurfrules, .cursorrules, .gitignore,
                   .gitattributes, assets, .claude-plugin — 1 cada)
```

### 1.1 · O único push automático cobre um arquivo só

[confirmado] Existe **um** caminho de commit+push automático (`lib/git-sync.sh`, disparado por dois gatilhos — abaixo), e ele é deliberadamente estreito.

- **Ativação (não só existência):** `plugins/bootstrap/hooks/hooks.json` registra o hook `SessionStart` apontando para `${CLAUDE_PLUGIN_ROOT}/hooks/session-sync.sh`, e o plugin está ligado na máquina:
  ```bash
  $ python3 -c "import json;print(json.load(open('~/.claude/settings.json'.replace('~','$HOME')))['enabledPlugins']['bootstrap@pedro-plugins'])"
  True
  ```
  Versão em `plugins/bootstrap/.claude-plugin/plugin.json`: **1.17.32** (lida em 2026-12-03).
- **Cadeia:** `session-sync.sh` → fetch barato → `pull --rebase --autostash` → `lib/apply.sh` → `lib/snapshot.sh` → `lib/git-sync.sh`.
- **Um segundo gatilho, mesmo destino.** O array `PostToolUse` do mesmo `hooks.json` (matcher `Bash`) registra `hooks/post-plugin-command.sh`: depois de um `claude plugin` que muda instalação, ele roda o mesmo `lib/snapshot.sh` → `lib/git-sync.sh`, sem throttle. O que ele empurra é o mesmo arquivo único descrito abaixo. [confirmado — cabeçalho e `GIT_SYNC_SH` de `post-plugin-command.sh`]
- **Throttle:** `session-sync.sh` define `THROTTLE_SECONDS="${PEDRO_PLUGINS_THROTTLE_SECONDS:-86400}"` e pula o ciclo se o último sync foi há menos que isso **e** o remote não avançou. Bypass literal do arquivo: `PEDRO_PLUGINS_FORCE_SYNC`.
- **O que ele empurra:** `lib/git-sync.sh` define `MANIFEST_REL="plugins/bootstrap/config/manifest.json"` e commita com `git commit --only "$MANIFEST_REL"`. Nenhum outro arquivo é estagiado, por desenho. Trabalho não commitado nunca é salvo por este caminho.
- **Guarda anti-propagação:** em `session-sync.sh`, se `apply.sh` sai com código ≠ 0 o snapshot é pulado inteiro — senão um manifest regenerado a partir de estado degradado viraria "nova verdade" para as outras máquinas. O script ainda assim dá `touch "$LAST_SYNC_FILE"` para não repetir a tentativa a cada sessão.
- **Item pendente também pula o snapshot (desde 2026-11-11).** O `SessionStart` deixou de instalar marketplace ou plugin de terceiro: `apply.sh` sem `--install-new` só imprime as linhas `pendente: marketplace|plugin …`, e `session-sync.sh` as junta numa mensagem que manda rodar `/bootstrap`. Com `PENDENTES` não vazio o snapshot é pulado, pelo mesmo motivo da falha — regenerar o manifest a partir do que esta máquina tem apagaria do repositório os itens que ela ainda não instalou. O gatilho do `PostToolUse` faz a mesma conferência (`apply.sh --listar-pendentes`) e pula snapshot **e** push. **Consequência de durabilidade:** numa máquina com pendência o manifest para de ser empurrado por qualquer dos dois gatilhos até o `/bootstrap` instalar a lista. [confirmado — `session-sync.sh` e `post-plugin-command.sh`; teste abaixo]
- **Snapshot preserva chave mantida à mão, por REGRA e não por enumeração.** `lib/snapshot.sh` regenera o manifest com `jq -n` e depois relê o arquivo do disco:
  ```bash
  GENERATED_KEYS='["version","description","marketplaces"]'
  PRESERVED_KEYS="$(jq --argjson gen "$GENERATED_KEYS" \
    'with_entries(select(.key as $k | $gen | index($k) | not))' "$MANIFEST_PATH")"
  ```
  A lista é do que o script **gera**; o filtro é o complemento. Chave nova mantida à mão sobrevive sem ninguém lembrar de editar a lista.
- **Snapshot é ADITIVO — nunca remove entrada.** A união por `name` dentro de cada marketplace está no mesmo arquivo:
  ```bash
  ($antigos + $m.plugins) | group_by(.name) | map(if length > 1 then .[1] else .[0] end)
  ```
  O comentário no código dá o motivo: não há como distinguir *desinstalado* de *a CLI não listou desta vez*, então a leitura segura é a que nunca remove. Rede sobre a rede: se o total ainda assim encolher, o script loga `warning: manifest encolheu N -> M (não deveria: a união é aditiva)` — alarme, não bloqueio.
- **Coberto por teste** [confirmado, rodado em 2026-12-03]:
  ```
  $ bash plugins/bootstrap/hooks/test_bootstrap_hooks.sh
  -- snapshot preserva chave mantida a mao
    ok   chave arbitraria sobrevive ao snapshot
    ok   skills sobrevive ao snapshot
  -- round-trip: o snapshot devolve o manifest inteiro
    ok   2a rodada e idempotente
  -- o SessionStart avisa do que é novo e não instala nada sozinho
    ok   o manifest não foi reescrito pelo snapshot
  -- I1: post-plugin-command nao faz snapshot nem push com item pendente
    ok   com item pendente o hook nao roda snapshot nem push
  104 ok · 0 FAIL
  ```

**Consequência de durabilidade:** para todo o resto do repo (código dos plugins, docs, scripts) o push é **manual**. E para os depósitos do §3 não é que o push seja manual — é que **não há push a dar**: eles não estão no índice.

### 1.2 · O que NÃO existe (verificação mecânica negativa)

Rodado nesta sessão, na raiz do repo:

```bash
$ crontab -l
crontab: no crontab for <usuario>

$ find . -name "*.plist" -o -name "*.timer" -o -name "*.service"
(nenhuma saída)

$ grep -rniE "crontab|systemd|launchd|launchctl|pg_dump|mysqldump|restic|borg|rsync" \
    --include="*.sh" --include="*.py" plugins/ _shared/ scripts/ .claude/hooks/ | wc -l
7
```

[confirmado] As **7** ocorrências são todas prosa em `plugins/fallow/lib/audit.py` e `plugins/fallow/lib/report.py`, que citam cron/systemd como *gatilhos externos que a análise estática não enxerga*. Nenhuma configura cópia.

**Não há crontab, unit/timer de systemd, plist de launchd, nem script de dump/rsync/restic/borg. A única cópia é o push.**

### 1.3 · O repositório privado do `dual-git` — implementado, inativo NESTE repositório

Mecanismo novo de 2026-11-13: o plugin `dual-git` dá a um projeto um segundo git, **privado**, só para `.claude/` — controle em `.git/dev.git`, ou `git config devgit.modo unico` em projeto que não publica código. `devgit fechar "<mensagem>"` (`lib/fechar.sh`) faz `add` + `commit` + `push` só de `.claude/`; `/handoff` passou a rodá-lo no fim do SALVAR quando `devgit` está no caminho de comandos (passo 4b do `SKILL.md`); e o `SessionStart` do plugin (`hooks/sessionstart-avisa-privado.sh`, kill-switch `DEVGIT_AVISO=0`) diz quantos arquivos e commits do privado estão sem envio.

- **Neste repositório não está ligado** [confirmado em 2026-12-03]: `.git/dev.git` não existe e `git config devgit.modo` volta vazio — `devgit` sai 2 aqui. O plugin está habilitado na máquina (`dual-git@pedro-plugins: True` em `enabledPlugins`), mas sem privado criado ele não copia nada. **Todo o §3 continua sem cobertura.**
- **O que ele cobriria, se ligado:** os depósitos dentro de `<projeto>/.claude/` que o público ignora — atas, handoffs, planos, journal, saída do `/visual` (§3.2, §3.4, §3.5, §3.7b, §3.19). No modo com `.git/dev.git`, o `devgit` grava `/secrets/` e `/worktrees/` no `info/exclude` do privado a cada chamada (bloco `if [ "$unico" -eq 0 ]` de `plugins/dual-git/bin/devgit`); no modo único nada é gravado ali, e quem decide o que fica fora é o `.gitignore` do próprio projeto. Não alcança nada de `~/.claude/`.
- **Cobertura real só com remoto:** sem `origin` no privado, `fechar.sh` commita e sai 1 com *"o commit ficou só neste disco"* — mesma máquina do risco.

---

## 2 · Ativos COM cobertura

### 2.1 · Código dos plugins — `plugins/**`

- [confirmado, 2026-12-03] **636** arquivos rastreados sob `plugins/` (`git ls-files plugins | wc -l`), presentes no commit que o remote tem.
- Inclui os hooks, as skills, as libs Python e a fonte compartilhada `_shared/`, com **32** arquivos rastreados hoje (`git ls-files _shared | wc -l`), `r8-tiers.json` (§2.5) entre eles.
- Cobertura real: perder a máquina e clonar de novo devolve o código dos plugins tal como está hoje.

### 2.2 · Catálogo do marketplace — `.claude-plugin/marketplace.json`

- [confirmado] Rastreado. **É o índice — a lista de quem está distribuído e em que versão não se copia para cá**, porque a cópia defasa e o arquivo não:

  ```bash
  python3 -c "import json;m=json.load(open('.claude-plugin/marketplace.json'));print(len(m['plugins']));[print(p['name'],p['version']) for p in m['plugins']]"
  ```
- 🔴 **Em 2026-08-09 o índice ENCOLHEU, e isso não é perda de cobertura — é fusão.** `sovai`, `qa-loop` e `project-doc` deixaram de existir como plugins e foram absorvidos pelo `project-skills` (commits `086351b` e `1f575e9`). Todo depósito que tinha um dos três como dono passou a ter o `project-skills`, e os caminhos de código andaram junto (`plugins/project-doc/lib/journal.py` → `plugins/project-skills/lib/journal.py`, e assim por diante). **Nenhum depósito mudou de lugar no disco por causa disso** — o que mudou foi quem o escreve. [confirmado — `ls plugins/` e o índice acima não têm mais nenhum dos três]
- [confirmado] O espelho `plugin.json` ↔ `marketplace.json` fecha em todas as entradas — nenhuma diverge. É o check B do release-gate, e ele passa hoje.
- Cobertura real: quem instala pelo marketplace só depende deste arquivo e do `plugins/**` — ambos no remote.

### 2.3 · Documentação gerada — `docs/*.md` e `.claude/CLAUDE.md`

- [confirmado, remedido em 2026-08-20] **A doc desceu para `docs/` na raiz** (a casa da doc mudou; `.claude/docs/` deixou de existir neste repo — quem precisa do caminho pergunta ao resolvedor `casa_da_doc`, ver `architecture.md`). Continua tudo rastreado, então a cobertura é a mesma: `git ls-files docs` devolve os `.md` canônicos (arquitetura, runtime, patterns, data-stores, durability, constituição, quality-goals e os aprovados do ex-post) mais `docs/fluxos/` e `docs/prototipo/`. Sob `.claude/` restam **17** arquivos rastreados (`git ls-files .claude | wc -l`, 2026-12-03) — índice (`CLAUDE.md`), limites, o registro `decisoes-seladas.md`, baselines, `settings.json`, os hooks do gate com suas suítes e o hook de SessionStart `sessionstart-avisa-cadeia.sh` com a sua; nenhum doc de projeto (a lista exata sai de `git ls-files .claude`):
  ```bash
  $ git ls-files docs | wc -l    # os docs, agora na raiz
  $ git ls-files .claude         # índice, baselines, hooks do gate — sem docs
  ```
- Tudo o mais que o `.claude/` do repo carrega hoje está no §3 — a assimetria é o ponto do `.gitignore`, seção 1 (*registro de trabalho pertence a quem escreveu, não a quem instala*).

### 2.4 · O manifest do bootstrap — `plugins/bootstrap/config/manifest.json`

- [confirmado] É o **único** artefato com push automático (§1.1) e o único caminho de recuperação da *lista de terceiros* numa máquina nova. `plugins/**` cobre o código; só o manifest cobre quais marketplaces de terceiros existiam e quais plugins estavam ligados.

### 2.5 · Contrato de tier dos motores — `_shared/r8-tiers.json`

Depósito **novo em 2026-08-03** (commit `5288bc5`). Ver `data-stores.md §A7` para a anatomia.

- 🟢 **Coberto.** [confirmado] `git ls-files | grep r8-tiers` encontra a fonte (`_shared/r8-tiers.json`) **e** as cópias vendoradas, hoje dentro do `project-skills` (skills `sprint` e `qa-loop` — as duas herdeiras dos plugins fundidos em 2026-08-09). Nenhuma delas carrega caminho de máquina nem segredo — é valor de configuração, viaja limpo.
- **Consequência de durabilidade: a cobertura melhorou por conta da mudança, não apesar dela.** O mesmo dado antes vivia disperso no texto de dois `SKILL.md` — versionado, mas sem lugar único de verdade, e o cabeçalho de `_shared/r8_tiers.py` mede o custo disso: *"trocar seis valores custou 45 substituições em dois SKILL.md, três saíram invertidas"*. Um valor em quinze lugares está tecnicamente coberto e praticamente irrecuperável, porque restaurar exige saber qual das cópias estava certa.
- **O que a redundância é hoje, e por que ela é segura:** três cópias idênticas por construção (`md5` igual nas três nesta rodada), com um verificador que acusa divergência — `scripts/sync-shared.sh --check` para o vendoring e o check **E3** do release-gate (`r8_tiers.py check`) para o markdown gerado e para literal reaparecendo em `SKILL.md`. Rodado nesta sessão: `OK: R8 servido de _shared/r8-tiers.json, sem cópia carimbada em SKILL.md`. [confirmado]
- ⚠️ **O que a cobertura do git NÃO devolve:** o campo `porque` de cada tier é julgamento escrito à mão. `git checkout` traz o arquivo de volta; um arquivo regenerado do zero traria os `effort` e não os motivos.

### 2.6 · Registro de limites aceitos — `.claude/limites-aceitos.md`

Depósito **novo em 2026-08-03** (commit `1e59b55`). Ver `data-stores.md §A8` para a anatomia.

- 🟢 **Coberto.** [confirmado] Rastreado (2.091 bytes), e entra na lista de arquivos sob `.claude/` que estão no índice (§2.3).
- **Por que ele merece cobertura e a saída que ele descreve não:** as 82 páginas de `.claude/visual/` que ele isenta são gitignoradas e regeneráveis (§3.19). O que não é regenerável é a **decisão de não consertá-las**, com o motivo e o comando de reconferência ao lado. Perder as páginas custa nada; perder este arquivo faz o mesmo desacordo voltar como dívida esquecida ou como conserto reflexo — o texto do próprio arquivo nomeia os dois.
- **Mesma classe dos baselines A5/A5a (§3.6, §3.6a): julgamento embutido.** A diferença é o sentido — o baseline é um retrato regenerável com uma decisão implícita no ato de recongelar; aqui a decisão é o conteúdo inteiro, e nenhum comando a produz.
- ⚠️ **Nenhum verificador o lê** [confirmado — nenhum hook nem script do repo o referencia]. O arquivo declara o que revoga cada limite, mas quem confere é humano. Um limite vencido continua no arquivo até alguém rodar o comando que ele mesmo prescreve — e a §3.19 abaixo já mostra um número que saiu do lugar.

### 2.7 · Diagrama como documento — `docs/fluxos/`

Depósito **novo em 2026-08-16**. Ver `data-stores.md §A9` para a anatomia.

- 🟢 **Coberto.** [confirmado — `git ls-files docs/fluxos/`, remedido em 2026-08-20 após a descida da doc para `docs/`] Rastreado, e entra na mesma lista de arquivos da doc no índice (§2.3).
- **Por que ele passou a merecer cobertura:** até 2026-08-16 todo desenho nascia em `.claude/archify/`, que é gitignorado como `.claude/visual/` — e ali ele tinha a durabilidade de artefato de sessão, ou seja, nenhuma. A decisão do dono promoveu fluxo, arquitetura e desenho de módulo a documento: se o texto entra no commit, o desenho que descreve a mesma coisa entra junto.
- **O que se perde e o que não:** o HTML é **derivado** do doc curado, então um clone o regera pelo `/doc-touch`. O que não volta é o doc que o originou — e esse já está coberto pela §2.3.
- ⚠️ **A régua do repositório público vale aqui:** HTML com caminho absoluto de máquina dentro é reprovado pela checagem H do gate de commit, e é por isso que este depósito tem uma linha própria em vez de herdar a da §2.3 em silêncio.

### 2.8 · A lei do sidecar de protótipo — `docs/prototipo/FORMATO.md`

Depósito **novo em 2026-08-16**. Ver `data-stores.md §A10`.

- 🟢 **Coberto.** [confirmado — `git ls-files docs/prototipo/`, remedido em 2026-08-20] Rastreado, pela §2.3.
- **Por que ele mora dentro do clone e não numa spec:** o cobrador (`plugins/project-skills/lib/test_sidecar_prototipo.py`) precisa lê-lo em **qualquer** máquina; lei que fica fora do que o clone recebe é lei que o cobrador não alcança.
- **Insubstituível na parte que é acordo.** O formato se re-escreve; o **de acordo do dono** sobre ele, não — e é ele que a marca do frontmatter (`approved-sig`) protege.

### 2.9 · As decisões seladas do dono — `.claude/decisoes-seladas.md`

Depósito **novo em 2026-08-20**. Ver `data-stores.md §A12`.

- 🟢 **Coberto quando existe** — não está no `.gitignore`, então nasce rastreado e viaja em todo clone e em todo espelho da §1. **Neste repositório ele já existe e viaja rastreado** (`git ls-files .claude/decisoes-seladas.md` → listado; 34 linhas seladas): a cobertura está exercida, não só pronta. [confirmado nesta rodada] <!-- acopla-ok: saida crua de comando citada como prova, e o proprio texto diz que o que vale e o comando -->
- **Por que precisa viajar com o clone:** quem consulta é um programa que roda na máquina de quem clonou (`decisoes_seladas.py consultar`), a partir da raiz do projeto. Registro que ficasse em `~/.claude/` daria uma decisão do dono válida numa máquina e inexistente na outra — e a pergunta repetida voltaria justamente na máquina nova.
- **Insubstituível.** É fala do dono, com data e fonte: nenhum comando a regera. Mesma classe da §2.6, e com a mesma consequência — perder o arquivo é perder o motivo, não um número.
- **Viajar com o clone tem o outro lado, e o código passou a tratá-lo (2026-11-14).** Num clone o arquivo chega de fora, então `consultar` só responde com a linha cuja frase-chave normalizada é a própria pergunta; o que casa de leve sai de `sugerir`, que o chamador mostra ao dono e nunca aplica. E `selar` grava por `anexa_texto_seguro`, que recusa escrever através de symlink. [confirmado — docstrings de `decisoes_seladas.py:consultar` e `sugerir`]


---

## 3 · Ativos SEM cobertura

Cada bloco abaixo diz o mesmo em variações: existe no disco desta máquina, não existe em lugar nenhum além dela.

### 3.1 · A história anterior do repo — as tags locais `archive/*`, `rescue/*` e `resgate/*`

- [confirmado, remedido em 2026-12-03] **721** commits só alcançáveis por tag local (`git rev-list --count --tags --not HEAD --remotes`); o mais velho é de 2026-04-07. `refs/heads/main` local já não guarda a história antiga — aponta para o mesmo commit da `main` do remote (§0). São **30** tags locais e **zero** no remote; **24** delas não têm ancestral comum com o `HEAD`.
- [confirmado] As tags de resgate do `/branches` (`archive/<branch>-<data>`) existem localmente e **não** no remote. `plugins/branches/skills/branches/SKILL.md` documenta a rede como "toda branch apagada vira `archive/<branch>-<data>`" e é explícito que apagar no remoto é decisão separada — hoje a tag em si também é local-only.
- [confirmado, remedido em 2026-12-03] As refs `origin/*` locais casam com o remote: `git for-each-ref refs/remotes` lista `origin/HEAD` mais **5** branches, e `git ls-remote --heads origin` devolve as mesmas **5**. Nenhuma ref remota local está defasada — e nenhuma delas carrega a história das tags acima.
- Perder a máquina perde: o histórico de por que cada decisão foi tomada, e a única forma de ressuscitar as branches arquivadas.

### 3.2 · Journal do project-doc — `.claude/.project-doc/`

- [confirmado] Ignorado por `.gitignore:27` (`git check-ignore -v`, 2026-12-03). `du -sh` → **4,8M**; `findings.jsonl` com **1133** linhas; ao lado, `ledger.json`, `lint-allow.txt` e um diretório `backups/` (também local).
- Natureza (de `plugins/project-skills/lib/journal.py`): append-only. `append_events()` só escreve linhas novas; `fold()` reconstrói o estado vivo por id, em ordem cronológica — `discovered` cria, `invalidated` mata sem apagar, `curated` sobrepõe o texto; `live_findings()` filtra o que sobrou vivo e aplica a curadoria.
- Isso corta pela raiz a perda *parcial* (nada é reescrito) e não faz nada contra a perda *total* do arquivo.
- ⚠️ O docstring do módulo ainda descreve o journal como "versionado — é o veículo do conhecimento" (`state_dir()`); [confirmado] no `.gitignore` de hoje ele **não é**. A intenção do código e a regra do repo divergem, e a regra é que vale.
- O scrubber (`scrub()`) existe justamente porque o journal *era* a barreira para o git: ele tira o valor-secreto do texto (§3.17) e preserva nome/host/porta. Com o journal fora do índice, o scrubber virou defesa em profundidade, não a única barreira.

### 3.3 · Grafo do graphify — `graphify-out/`

- [confirmado] Ignorado por `.gitignore:56` (`git check-ignore -v`, 2026-12-03; seção *retrato desta máquina — regenerável, e carimba caminho absoluto e hostname*). `du -sh` → **75M**, o maior depósito local do projeto.
- Regenerável por `graphify update . --force` (AST, sem LLM). A perda custa tempo de recomputação, não conhecimento — [inferido] a passada com LLM do `/graphify` é a parte cara, e essa sim não é reconstruída pelo `update`.

### 3.4 · Atas de sessão — `.claude/ata/`

- [confirmado] Ignorado por `.gitignore:17`. **32** arquivos, **1,9M**.
- Escritas pelo `/handoff` (`plugins/handoff/lib/extract_ata.py`). Nenhuma cópia.
- Desde 2026-11-14 o `/handoff` fecha com `devgit fechar` (passo 4b do `SKILL.md`), que levaria as atas para o repositório privado — **neste repositório o privado não existe** (§1.3), então o passo sai 2 e segue sem cópia.

### 3.5 · Planos ticáveis — `.claude/plans/*.plan.json` e `~/.claude/plans/`

- [confirmado, remedido nesta rodada] `.claude/plans/` ignorado por `.gitignore:18`. **25** arquivos no repo (**644K**, 566.589 bytes de JSON); `~/.claude/plans/` está em **1,1M** — era 2,3M na rodada anterior, e a queda é o encolhimento do harness, não apagamento nosso.
- ⚠️ **Costura desalinhada, verificada nos dois lados** [confirmado, reconferido nesta rodada]: o docstring de `plugins/project-skills/lib/plan_state.py` diz que o plano mora em `<raiz>/.claude/plans/<id>.plan.json` e é "VERSIONADO no git de propósito: a dor é perda". `git check-ignore -v .claude/plans/` devolve `.gitignore:18`. O motivo escrito no `.gitignore` (registro de trabalho, com nome de cliente e caminho de máquina) venceu; o comentário do código ficou para trás.
- 🔴 **O que está sem cobertura AUMENTOU nesta rodada, e não em bytes.** O arquivo passou a guardar cinco campos novos por tarefa (`requisito`, `pronto`, `grupo`, `pendencia`, `decidido`) e um bloco `requisitos` no topo do plano. O bloco é a **fonte de requisitos** para projeto sem documento separado — *"o caso deste repositório, que não tem PRD"* [confirmado, docstring de `_requisitos_do_plano`]. Ou seja: num projeto assim, o `.plan.json` deixa de ser só o registro do que foi feito e passa a ser **o único lugar onde o que o sistema deve fazer está escrito**. Perdê-lo passou a perder também o pedido, não só a execução. E a dependência ficou mais forte nesta rodada: a skill `handoff` passa a **copiar verbatim** o `pronto` e a `pendencia` do arquivo para o documento de retomada, em vez de redigi-los de novo — sem o arquivo, a sessão seguinte volta a inventar o critério de pronto. [confirmado — `plugins/handoff/skills/handoff/SKILL.md` + `plugins/handoff/lib/test_handoff_skill.py`]
- [confirmado, derivado nesta rodada] **Os campos saíram do papel: 568 tarefas (de 744) nos 31 planos trazem `requisito` e `pronto`, 17 arquivos têm o bloco `requisitos` no topo e 63 tarefas têm `decidido`.** A exposição descrita acima deixou de ser só do formato — é conteúdo de hoje, e é conteúdo sem cópia. O `grupo` (58) e a `pendencia` (10) saíram do zero nesta rodada, e entram na mesma exposição.
- O que o formato protege sozinho: `save()` grava por `grava_json_seguro` → `escrita_segura.py:grava_texto_seguro`, que cria o temporário com `mkstemp` (nome aleatório) na mesma pasta e faz `os.replace()` — escrita atômica, então falha no meio não corrompe o plano; e destino que já é symlink é recusado em voz alta em vez de gravado "através" (2026-11-11). O id do plano só vira nome de arquivo se passar em `id_de_arquivo_ok` (sem barra, sem `..`). `merge()` recusa renomear um id existente sem `--rename`, mantém nós que não vieram no `init` novo e **recarrega do arquivo tudo o que o `init` omitiu** — um init que esquece não apaga histórico, pelo mesmo motivo que não apaga a prova. `cmd_tick()` exige `--evidencia` com pelo menos `EVIDENCE_MIN = 8` caracteres e recusa tarefa com decisão em aberto; `erros_do_plano()` fecha a mesma porta no `init`, recusando `status: "done"` com prova abaixo do mesmo teto. `cmd_reabrir()` desfaz uma decisão registrada em `decidido`, devolvendo-a a `pendencia` — reversibilidade por construção, não por backup.
- 🔴 **A perda mais cara deste depósito não era o disco falhar: era o próprio programa apagar.** Até a rodada de consertos, `merge()` preservava uma lista fixa de campos no nó e apenas `created`/`status` no topo — então **o segundo `init` do mesmo plano apagava, calado, o bloco `requisitos`, o `closed_at` e o `detail` de toda fase**. Num projeto sem documento separado, o bloco `requisitos` é *o único lugar onde o que o sistema deve fazer está escrito* (parágrafo acima): perdê-lo não era só perder texto — desligava também o portão que recusa citação a requisito inexistente, porque sem fonte a checagem não roda. Os 31 planos no disco carregam **138 blocos `detail`** que estavam nessa exposição. Hoje a preservação vale para toda chave ausente, e apagar de propósito é declarar a chave **vazia**. [confirmado — `plan_state.py:merge`; os 138 derivados com `json.load` sobre os 31 arquivos nesta rodada]
- **Leitura tem porta única que nomeia o estrago:** `le_plano()` converte arquivo ilegível ou JSON inválido em erro com o CAMINHO e a CAUSA, dizendo que o conserto é à mão *"porque é o registro do que já foi feito, e nada aqui o reescreve"* — em vez do traceback que não dizia sequer qual arquivo estava torto. `list_plans()` segue engolindo o arquivo quebrado de propósito: um byte errado não pode derrubar a listagem dos outros 12. [confirmado]
- ⚠️ **Desde 2026-11-11 há um segundo jeito de um plano sumir da listagem sem sumir do disco:** `list_plans()` pula, com aviso só no stderr, o arquivo cujo campo `id` difere do nome (`<id>.plan.json`), e `pick_plan()` recusa abri-lo pedindo conserto à mão — quem grava deriva o caminho do `id`, e um `id` divergente escolheria onde o plano cai. O arquivo continua inteiro; o que se perde é a visibilidade até alguém corrigir o campo. [confirmado — `plan_state.py:list_plans` e `pick_plan`]
- 🟡 **A `evidence` ganhou FORMA em 2026-08-03, e isso muda o que se perde junto com o arquivo.** `cmd_tick()` passou a recusar prova acima de `BULLET_MAX = 140` caracteres num bloco só — a condição é `len(ev) > BULLET_MAX and len(prova_bullets(ev)) < 2`, e `prova_bullets` quebra só onde quem escreveu já separou (`\n`, ` · `, `; `, ` + `). **Saída crua de comando passa inteira**, porque já vem quebrada; o teto morde o texto redigido pelo modelo. [confirmado, `plugins/project-skills/lib/plan_state.py:cmd_tick`]
- **Consequência de durabilidade: a prova ficou mais densa e continua sem cópia.** A recusa empurra a `evidence` para saída de comando e sha em vez de parágrafo — mais verificável e menos reescrevível de memória. Um plano perdido antes custava uma narrativa que alguém poderia recontar; hoje custa o registro literal do comando que rodou e do que ele devolveu, que ninguém reconstitui de cabeça.
- ⚠️ **O teto vem de fora do módulo** (`from regua_texto import BULLET_MAX`, e `DESC_MAX = BULLET_MAX`), da cópia vendorada que mora ao lado do `plan_state.py`, em `plugins/project-skills/lib/` — uma das **10** que o `sync-shared.sh` mantém. Perder a cópia não perde plano, mas faz o `plan_state.py` parar de importar: a régua compartilhada virou dependência de execução do depósito, não só do renderizador. [confirmado]
- **A prova já gravada não é reavaliada** — a recusa é do momento de gravar. Os planos no disco com prova antiga em bloco único seguem válidos e nada os migra.
- 🟢 **Uma classe de corrupção silenciosa fechou em 2026-08-09:** `save()` passou a escrever `status: "todo"` em toda tarefa que chegar sem o campo. Antes, tarefa sem `status` sumia das contagens — *"não é feita, não é pendente, e a soma por fora erra"*, medido no dia em que duas tarefas sem o campo fizeram **218 virar 217**. **Consequência de durabilidade:** o arquivo no disco deixou de poder guardar uma tarefa invisível, e a normalização mora no ponto por onde **toda** escrita passa, não em cada comando — quem gravar por um caminho novo herda a correção sem saber que ela existe. [confirmado, `plugins/project-skills/lib/plan_state.py:save`]
- [confirmado, medido nesta rodada] O depósito cresceu de 25 para **31** planos (**775K**), e hoje há **um só** `status: "active"` (`2026-08-12-os-quatro-itens`) — o impasse dos dois ativos simultâneos, que era o estado do disco na rodada anterior, se desfez (20 `done`, 6 `abandoned`). ⚠️ Outros **quatro** arquivos continuam abertos sem status nenhum (`2026-08-05-constituicao-e-onda-0`, `2026-08-05-portabilidade-windows`, `2026-08-06-doc-em-apresentacao`, `2026-08-06-os-quatro-issues-que-sobraram`), e o que se perde com eles é o mesmo: nada os copia.
- Nada disso é cobertura: protege contra o plano *virar outro*, não contra o arquivo sumir.
- Coberto por teste [confirmado, rodado em 2026-12-03]: `python3 plugins/project-skills/lib/test_plan_state.py` → `OK` (**386** asserções `ok`, por `grep -c '^\s*ok'` na saída; eram 348) e `python3 plugins/project-skills/lib/test_cobertura.py` → `OK` (**73** asserções `ok`, mesma contagem).

#### 3.5.1 · O calculador do fio — `plugins/project-skills/lib/cobertura.py`

- [confirmado] **NÃO é depósito.** 394 linhas nesta rodada (nasceu com 79), nenhuma escrita em disco. Lê um markdown de requisitos — e os outros documentos de régua, por `le_jornadas`, `le_artigos`, `le_pecas` e `le_passos` —, cruza com o plano e devolve os quatro estados do fio (coberta · sem requisito · requisito órfão · citação inexistente) mais os cruzamentos com a lei, as jornadas, as peças e os passos. A lista viva dos baldes sai do programa: `python3 -c "import cobertura; print(sorted(cobertura.mapa({}, {})))"` de dentro de `plugins/project-skills/lib/`.
- **Consequência de durabilidade: nenhuma direta, e uma indireta que importa.** Perder o arquivo é perder código, que está no `plugins/**` coberto pelo remote (§2.1). Mas a saída dele — a cobertura entre requisito e tarefa — **é derivada em toda leitura, nunca armazenada**, então não há o que envelhecer nem o que restaurar: some junto com o plano e volta junto com ele.

### 3.6 · Retrato do contrato dos hooks — `.claude/hook-contract.baseline.json`

- 🟢 **Voltou a ser RASTREADO, e este bloco estava desatualizado** [confirmado nesta rodada — `git ls-files .claude/hook-contract.baseline.json` devolve o caminho e `git check-ignore -v` não casa nada]. Ele saiu da seção *retrato desta máquina* do `.gitignore` quando **perdeu a chave `root`**, que gravava o caminho absoluto da máquina que mediu. Sem ela o retrato viaja, e outra máquina reproduz a comparação.
- Chaves de topo hoje: `entries`, `scripts`, `findings`, `measured` — nenhum caminho de máquina (`grep -c '/Users/'` devolve 0). Ver `data-stores.md §A5`.
- **Consequência de durabilidade:** o check E do release-gate deixou de depender de um baseline local. A família de retratos (§3.6a, §3.6b — sete hoje, e a lista viva sai de `git ls-files '.claude/*.baseline.json'`) está inteira coberta pelo git — o "único que não viaja" descrito aqui deixou de existir.
- Regenerável pela varredura de contrato; o que a perda custa é o *julgamento* das isenções aceitas, que vive em prosa no `patterns.md`, não o contrato em si.

### 3.6a · Retrato do custo do fim de turno — `.claude/stop-budget.baseline.json`

Nasceu em 2026-08-02. Irmão do §3.6, e a diferença de cobertura entre os dois é toda a graça. Ver `data-stores.md §A5a` para a anatomia.

- 🟢 **Este é RASTREADO** — `git ls-files` o encontra. Ao contrário do §3.6, ele não carrega caminho absoluto de máquina (só `plugin`, `script`, `linhas`, `timeout`), então **viaja no repositório e está coberto pelo backup do git**.
- **Consequência prática:** o gate de deriva do fim de turno funciona em qualquer clone; o gate de contrato (§3.6) não, porque o baseline dele mora só nesta máquina.
- Regenerável por um comando (`--stop-budget --json`). O que a perda custa é a **decisão**: recongelar é o ato de aceitar uma piora, e um retrato regenerado do zero aceita silenciosamente o estado atual, seja ele qual for.

### 3.6b · Os quatro retratos novos — `desacoplamento`, `suite-congela`, `custo-gatilho`, `fio-morto`

Nasceram nesta rodada e levaram a família de baselines de dois para seis. Anatomia em `data-stores.md §A5d`. A lista viva sai de `git ls-files '.claude/*.baseline.json'`.

- 🟢 **Todos RASTREADOS, logo COBERTOS pelo backup do git** — e desde que o §3.6 perdeu a chave `root` e voltou ao índice, **a família está inteira coberta**: não há mais o caso de um baseline que só existe nesta máquina.
- 🟢 **O sétimo, `.claude/artigo8.baseline.json` (2026-08-21), ENTROU no índice e passou a ter a mesma cobertura dos outros** — enquanto esteve de fora, o check **V** saía 0 em qualquer clone sem o arquivo, verde por falta de retrato e não por mérito; hoje o retrato viaja com o repositório. Quantos achados ele congela sai do comando, nunca daqui [confirmado nesta rodada — `git ls-files '.claude/*.baseline.json'` → **7** caminhos, o sétimo entre eles].
- **Consequência prática:** os checks que leem esses retratos — inclusive o **E**, do contrato dos hooks — funcionam em qualquer clone.
- **RPO/RTO:** o mesmo do repositório — perde-se o que não foi commitado, e restaurar é um `git checkout`.
- ⚠️ **O que a perda custa é a DECISÃO, não o dado.** Regerar qualquer um é um comando; um retrato regenerado do zero aceita, em silêncio, o estado atual — inclusive a regressão que alguém tinha barrado ontem. Vale sobretudo para o `desacoplamento.baseline.json`, cujas entradas são dívida que alguém leu e decidiu tolerar — **71** hoje (`python3 -c "import json;print(len(json.load(open('.claude/desacoplamento.baseline.json'))))"`, 2026-12-03; a última leva entrou com o plugin `pr-externo`).

### 3.21 · Worktrees das frentes de missão — `~/.claude/worktrees/<repo>/<id-do-plano>`

- **Novo em 2026-08-20 (R-42).** A largada do `/sprint` monta aqui a worktree da frente (branch `frente/<id-do-plano>`); é onde os commits de bloco vivem até o rito de fechamento mesclar na main (`skills/sprint/SKILL.md`, rito 2b).
- 🔴 **SEM COBERTURA até o merge** — trabalho commitado só na branch local morre com o disco. Mitigações que já existem: a sonda de CI empurra a branch pro origin quando usada (`git push -u origin`), a tag `rescue/` do rito precede todo passo destrutivo, e `scripts/frente_orfa_check.py` acusa frente esquecida (aviso, nunca gate).

### 3.20 · Memória de duração e estado da missão — `~/.claude/andamento/`

Nasceu em 2026-08-08. Anatomia em `data-stores.md §B13`.

- **Dono novo desde 2026-08-09:** o gancho que a escreve mudou de `plugins/sovai/hooks/posttooluse-andamento.sh` para **`plugins/project-skills/hooks/posttooluse-andamento.sh`**, junto com a fusão dos três plugins (§2.2). O módulo `plugins/project-skills/lib/andamento.py` já morava lá. **O depósito não se mexeu** — mudou o escritor, não o disco.
- 🔴 **SEM COBERTURA NENHUMA** — mora fora do repositório, em `${CLAUDE_CONFIG_DIR:-~/.claude}/andamento/`, como todo o bloco (B). Nenhum mecanismo o copia.
- 🔴 **O `duracoes-*.json` é o único ativo do inventário que NÃO é reconstruível nem por comando nem por um evento passado.** Grafo e baselines se regeneram; atas e journal registram algo que aconteceu e pode ser relido. Aqui o dado *é* a estatística acumulada: a mediana de uma suíte só existe porque ela rodou dezenas de vezes nesta máquina.
- **O que MAIS mora aqui desde 2026-08-09, e não é da mesma classe:** `ativo-*` (só o do motor `gauntlet`), `sinal-*`, `placar-*`, `trabalho-*`, `doc-*` e `onda-*` passaram a nascer nesta pasta na casa única (§3.15b). São **efêmeros por sessão**: perder não custa nada, e a próxima missão os recria. A pasta ficou, portanto, **mista** — um ativo insubstituível ao lado dos descartáveis, no mesmo `rm -rf`.
- **`onda-<sid>` (2026-08-09) entra como efêmero, e a perda dele é invisível de propósito.** Ele guarda a rodada em curso e o par feitos/total do plano só para a barra de status desenhar (`data-stores.md §B13`); o dado de verdade continua sendo o `.plan.json` versionado no repositório (§3.4), de onde o número é recontado a cada marcação. Apagar tira uma informação da barra até o próximo `tick`, e nada além disso. **RPO: total. RTO: a próxima marcação.**
- ⚠️ **A exposição herdada da mudança de casa é SOBRAR, não perder** (a mesma do §3.15b): `ativo-*` esquecido bloqueia sub-agente na sessão inteira e `trabalho-*` esquecido faz a barra dizer "rodando" para sempre. O gancho apaga o `trabalho-*` **nas duas pastas** antes de qualquer saída antecipada, justamente por isso; o `ativo-*` expira por idade (`GAUNTLET_TTL_MIN`, default 720 min) e a expiração vira linha em `expirados.log`. [confirmado — `plugins/project-skills/hooks/posttooluse-andamento.sh` e `plugins/gauntlet/hooks/pretooluse-gauntlet.sh`]
- 🔴 **E o SOBRAR era o risco real desta pasta — não o perder.** A expiração por idade existia, mas quem a disparava era o gate no `pretooluse`: ela só rodava **quando alguém da própria sessão consultava**, e sessão morta não consulta mais. Medido em 2026-08-10: **cinco `ativo-*` órfãos vivos ao mesmo tempo, o mais velho de 75 horas**. Desde então a varredura roda também no desenho da barra (`andamento.py:expira_sinais`, chamada de `linha_motor`), que é o único ponto com frequência garantida em toda sessão viva — e ela apaga o **conjunto** da sessão vencida, não só o sinal, porque estado sem dono reaparece na barra de quem reusar o id. É a única "cobertura" desta pasta, e ela **limpa**, não copia: a natureza do dado é efêmera. [confirmado — os cinco morreram na primeira leitura, com o autor `barra` no `expirados.log`]
- **`motorid-<sid>` (2026-08-12) entra como efêmero, e a perda dele agora tem consequência declarada.** Ele lista quem está de pé na sessão (`dono\tmotor`, uma linha por motor) e é o que faz o `encerra` saber que ainda há missão viva antes de apagar o sinal. **Perder = o sinal volta a cair no primeiro `encerra`**, que é o defeito de 2026-08-12 reaparecendo — a barra fica muda com trabalho rodando. A rede embaixo é `andamento.py:ressuscita_sinais`, chamada no mesmo desenho da barra: sinal ausente com motor registrado é **reaceso**, e registro mais velho que `SPRINT_TTL_MIN` é apagado em vez de reacender para sempre. **RPO: total. RTO: o próximo `arma`.** [confirmado — `test_andamento.py`, bloco "aviso apagado com execução viva é REACESO pela varredura da barra"]
- **RPO: total. RTO: semanas de uso** — para o `duracoes-*.json`. Apagar não quebra funcionalidade — o narrador do fluxo 19 volta a sair só com o relógio, sem estimativa —, mas a memória recomeça do zero e só volta com o tempo. Para os efêmeros, RTO é a próxima missão.
- **Nada acusa a perda.** Não há verificador que leia esta pasta; um `rm -rf` passaria despercebido até alguém notar que as estimativas sumiram. É lacuna declarada, não cobertura.

### 3.7 · Ledger do intent-guard — `${CLAUDE_CONFIG_DIR:-~/.claude}/intent-guard/state/<nome>-<hash>/`

- 🔴 **Mudou de casa em 2026-11-12, e saiu de vez de qualquer árvore versionável.** `ledger.py:_estado_do_projeto` monta a pasta POR USUÁRIO: `<config>/intent-guard/state/<nome-da-raiz>-<12 hex do sha256 do realpath da raiz>/`, criada `0700` por `_mkdir_privado`. O motivo escrito no código e no `SKILL.md`: um repositório clonado não pode desligar nem pré-satisfazer os gates com arquivo versionado. `ensure_exclude()` deixou de existir — o código não escreve mais no `.git/info/exclude`. [confirmado — `plugins/intent-guard/lib/ledger.py`] Anatomia em `data-stores.md §B4`.
- **Migração, uma vez só:** `_migra_legado` copia `ledger.jsonl` e `off` da casa antiga **apenas se o git não os rastreia** e só quando a pasta nova ainda não existe; `audit-*.json` fica para trás (é carimbado com o tree-hash do momento e se refaz). **A casa antiga não é apagada.** [confirmado — `test_estado_fora_do_repo.py`, 19 ok, entre eles `off versionado não migra`]
- [confirmado, medido em 2026-12-03] Estado deste repositório na casa nova (`d="$(python3 plugins/intent-guard/lib/ledger.py resolve-dir --cwd "$PWD")"`): **8** arquivos (`ls -A "$d" | wc -l`), **3,7M** (`du -sh "$d"`), `ledger.jsonl` com **2380** linhas (`wc -l < "$d/ledger.jsonl"`), pasta `drwx------`.
- [confirmado] A casa antiga, `<projeto>/.claude/intent/`, continua no disco como resto: **79** entradas (`ls -A .claude/intent | wc -l`), **3,0M** (`du -sh .claude/intent`), ainda duplamente invisível — `.gitignore:33` **e** `.git/info/exclude:18`, linha que a versão anterior escreveu e que nada remove.
- **Consequência de durabilidade:** a cobertura segue **nenhuma**, mas o motivo mudou de natureza — antes estava fora do índice por regra do `.gitignore`; hoje mora em `~/.claude/`, como todo o bloco (B), e nem o privado do `dual-git` (§1.3) o alcançaria.
- Natureza: append-only com lock. `append()` só escreve; `fold()` deriva o estado vivo; `locked()` faz o load+append atômico, evitando ids `r-N`/`p-N` duplicados quando hooks concorrentes chamam ao mesmo tempo.
- ⚠️ **A trava passou a ter duas implementações e um teto, em 2026-08-10, e isso muda o que ela GARANTE.** Onde há `fcntl` (POSIX) é `flock(LOCK_EX)`, exclusão de verdade. Onde não há — Windows —, é um diretório `ledger.lock.d` criado com `os.mkdir`, atômico em qualquer sistema de arquivos. **Nos dois caminhos a espera tem teto de 5 s, e estourado o teto o programa segue SEM a trava**: a escolha está escrita no código (*id duplicado é incômodo visível, missão pendurada é dano*) e o efeito de durabilidade é que **id duplicado é desfecho possível**, não impossível — sob concorrência alta e sustentada, o append continua, o arquivo não corrompe, mas dois eventos podem nascer com o mesmo `r-N`. Quem lê o ledger não pode assumir id único como invariante forte.
- [confirmado, 2026-12-03] O plugin está **ligado** nesta máquina (`intent-guard@pedro-plugins: True` em `enabledPlugins`) — o ledger da casa nova é fluxo vivo; o da casa antiga é histórico parado.
- Coberto por teste [confirmado, rodado em 2026-12-03]: `python3 plugins/intent-guard/lib/test_ledger.py` → `test_ledger: OK`; `python3 plugins/intent-guard/lib/test_estado_fora_do_repo.py` → `19 ok, 0 falhas`.

#### 3.7a · O fallback do caderno — `~/.claude/intent/<slug-do-cwd>/`

`[TODO: sem cobertura declarada]` — o bloco existia no `data-stores.md §B6` e não tinha par aqui. Declarado agora.

- **O que é:** o mesmo ledger do §3.7, para os `cwd` que **não** têm raiz de projeto. `ledger.py:intent_dir` só cai aqui quando `project_root(cwd)` devolve vazio; com raiz de projeto o caderno vive na pasta por usuário do §3.7. ⚠️ Este caminho usa `~/.claude` fixo (`expanduser`), não `CLAUDE_CONFIG_DIR` como o do §3.7. **Nada de pedro-plugins está aqui** — os slugs no disco são de outros caminhos. [confirmado — `ls ~/.claude/intent`]
- 🔴 **Cobertura: NENHUMA, e é estruturalmente pior que a do §3.7.** O caderno do projeto ao menos mora dentro de uma árvore que alguém poderia versionar por decisão; este mora fora de qualquer repositório por construção — não há índice a que ele pudesse pertencer.
- **RPO = ∞, RTO = irrecuperável.** Mesma natureza do §3.7: histórico de intenção, append-only, sem regenerador. Perder é perder.

#### 3.7b · Handoffs e briefings no repo — `.claude/HANDOFF*.md`, `.claude/BRIEFING-*.md`

`[TODO: sem cobertura declarada]` — citados no `data-stores.md` (região C) e sem par aqui até agora.

- [confirmado, 2026-12-03] Ignorados por `.gitignore:24` e `:26`, na seção *registro de trabalho*. `git check-ignore -v .claude/HANDOFF.md` → `.gitignore:24`.
- O `devgit fechar` do passo 4b do `/handoff` os levaria ao privado; aqui o privado não existe (§1.3).
- 🔴 **Sem cobertura**, e a perda não é só do texto: eles são **fonte de mineração** do journal (`journal.py:collect_handoffs` lê os bullets das seções de `HANDOFF_SECTIONS` e os transforma em findings do tipo `handoff`). Perder os arquivos **depois** da mineração preserva os findings já colhidos no §3.2; perder os dois é perder o conhecimento e a fonte de uma vez.
- **Por que ficam fora do índice:** é a mesma regra que tira as atas — registro de sessão acumula nome de cliente e caminho de máquina sem ninguém revisar, e este repositório é público.

### 3.8 · Cache de suite verde — `~/.claude/green-suite/`

- [confirmado] Fora do repo por desenho: `_shared/green-cache.sh` define `GREEN_SUITE_DIR="${GREEN_SUITE_DIR:-$HOME/.claude/green-suite}"` com o motivo no cabeçalho — *NUNCA dentro do plugin, o cache `${CLAUDE_PLUGIN_ROOT}` é reescrito a cada bump de versão*.
- [confirmado] **35** arquivos, **140K** (eram 48 / 192K — a poda de 7 dias alcançou os mais velhos).
- **Perder isto não custa nada.** A semântica é fail-open na direção segura: qualquer erro vira MISS e a suite roda. TTL por linha em `GREEN_SUITE_TTL_SECS` (default `86400`), e `green_cache_mark()` faz `find "$GREEN_SUITE_DIR" -type f -mtime +7 -delete` — o próprio código já poda. É o único depósito deste documento cuja perda é um não-evento.
- Costura verificada nos dois lados [confirmado]: a fonte é `_shared/green-cache.sh`, as cópias vendoradas são `plugins/project-skills/lib/green-cache.sh` e `plugins/ship/hooks/green-cache.sh`, e o consumidor concreto é `plugins/ship/hooks/pre-deploy-test-check.sh`.

### 3.9 · Aprendizado cross-projeto do qa-loop — `~/.claude/qa-loop/journal/`

- [confirmado] **76K**, **2** arquivos no diretório `journal/`. `plugins/project-skills/skills/qa-loop/SKILL.md` nomeia `~/.claude/qa-loop/journal/telemetry.jsonl` ("sobrevive a reinstalar o plugin") e `~/.claude/qa-loop/journal/learnings.md` (cross-projeto, acumula).
- Sobreviver a reinstalar o plugin não é sobreviver a perder a máquina. Este é o depósito cuja perda é irrecuperável por natureza: acumulado ao longo de rodadas, não regenerável.

### 3.10 · Estado do live-sync do `/visual` — `~/.claude/visual-state/`

- [confirmado] `plugins/visual/server/visual_server.mjs` define `const STATE_DIR = path.join(os.homedir(), '.claude', 'visual-state')` e escreve `<session>.json` mais um `latest.json` a cada POST do browser.
- [confirmado, remedido em 2026-12-03] `ls ~/.claude/visual-state | wc -l` → **616**, `du -sh` → **3,1M**. Continua sem prune.
- **Um arquivo novo aqui, `.token` (2026-11-11), e ele é segredo, não estado.** `visual_server.mjs` cria `STATE_DIR` em `0700` e o `TOKEN_FILE` em `0600` (quem chegar primeiro entre `start.sh`, `visual_page.py` e o daemon); toda requisição a `/state` tem que trazer o valor no cabeçalho `X-Visual-Token`, e a página gerada o leva embutido. **Perder:** um token novo nasce na próxima criação; [inferido da leitura de `loadToken`/`tokenOk`, não exercitado] o daemon lê o token uma vez ao subir, então página gerada com o token antigo deixa de falar com ele até ser regerada. Sem cópia, e é o certo — backup de segredo seria a exposição.
- Costura verificada nos dois lados [confirmado]: `visual_server.mjs` escreve `latest.json`; `plugins/guardrails/hooks/scope-cop.sh` lê o mesmo caminho — `VISUAL_STATE="$HOME/.claude/visual-state/latest.json"` — para descobrir se há plano em curso. Um lado escreve, o outro lê, hoje.
- Perda: o estado por sessão é descartável (o HTML é regerado); o `config.json` é o que dói menos e some mais fácil.

### 3.11 · Preferência do `/visual` — `~/.claude/visual-state/config.json`

- [confirmado] Estado real na máquina, lido nesta sessão:
  ```json
  { "auto_mode": false,
    "auto_triggers": { "plan_min_items": 3, "decision_min_options": 2,
                       "diagnostic_min_problems": 3, "explanation_min_lines": 40 } }
  ```
- [confirmado] O default de fábrica é o contrário: `plugins/visual/skills/visual/config.default.json` traz `"auto_mode": true`. O arquivo versionado é a **semente**, não o valor vivo — o `SKILL.md` manda explicitamente ler o `config.json` e não presumir.
- **Consequência de durabilidade:** perder `~/.claude/visual-state/config.json` não perde dado, mas **inverte comportamento** — a máquina volta a `auto_mode: true` na próxima semeadura. É a perda mais barata em bytes e a mais visível em uso.

### 3.11a · Banco de lições de clareza — `~/.claude/visual-state/licoes-clareza.json`

- **O banco de regras de escrita das páginas.** Escrito por `plugins/visual/lib/clareza.py` (`registrar`); lido por ele (`licoes`, `check`) e por `plugins/visual/lib/visual_page.py`, que **recusa a página** que traz um termo já reprovado. Caminho em `clareza.py:BANCO`, sobre `STATE_DIR = ${CLAUDE_CONFIG_DIR:-~/.claude}/visual-state`. Quantas regras existem agora — o número sai do comando, nunca daqui:

  ```bash
  python3 -c "import json,os;print(len(json.load(open(os.path.expanduser('~/.claude/visual-state/licoes-clareza.json')))['licoes']))"
  ```
- 🔴 **É o depósito de (B) que NÃO se regenera** (o outro é o `duracoes-*.json` do §3.20, e por motivo diferente). Cache, sessão e preferência voltam sozinhos ou custam um comando. Este é **conhecimento acumulado com custo de aquisição real** — cada regra nasceu de uma reprovação de um leitor externo sobre uma página específica, e a reprovação não acontece de novo se o arquivo sumir. **Só as de fábrica voltam** (moram no código, em `clareza.py:SEMENTE`); as aprendidas, não.
- **Cobertura hoje: NENHUMA.** Ele mora em `~/.claude/`, fora de todo repositório, e nenhuma das rotinas da seção 2 o alcança. Perdê-lo é silencioso: o `carrega()` cai na semente sem erro, e a única pista é o contador do `licoes` voltar ao tamanho da `SEMENTE`.
- **Consequência prática:** o mesmo defeito de escrita volta a passar, e volta a ser descoberto pelo mesmo caminho caro — uma página inteira escrita, reprovada por um leitor, e reescrita.
- **Conserto barato, ainda não feito:** ele é um JSON pequeno e append-only por natureza; versioná-lo no repositório (ou copiá-lo junto do `config.json`) o levaria de "sem cobertura" a "coberto pelo git" sem nenhum mecanismo novo.

### 3.12 · Logs dos vigias de edição e de pergunta — `~/.claude/guardrails/`

- [confirmado, remedido em 2026-12-03] **3,3M** (`du -sh ~/.claude/guardrails`). `plugins/guardrails/hooks/scope-cop.sh` define `HOOK_DIR="${CLAUDE_CONFIG_DIR:-$HOME/.claude}/guardrails"`, com `MODE_FILE="$HOOK_DIR/scope-cop.mode"` e `LOG_FILE="$HOOK_DIR/scope-cop.log"`; `plugins/guardrails/hooks/askq-humanize.sh` usa `HOOK_DIR="$HOME/.claude/guardrails"` e `LOG_FILE="$HOOK_DIR/askq.log"`.
- ⚠️ [confirmado] Os dois resolvem o diretório de forma **diferente**: o scope-cop respeita `CLAUDE_CONFIG_DIR`, o askq usa `$HOME` fixo. Numa máquina com `CLAUDE_CONFIG_DIR` setado, os dois logs caem em pastas distintas.
- Auto-poda embutida: ambos truncam o log (`tail -n 2000` no scope-cop, `tail -n 1000` no askq). O arquivo não cresce sem limite — e isso significa que **o registro antigo já é descartado por desenho**, antes de qualquer questão de backup.
- Ao lado dos logs há sentinelas por sessão (`scope-cop.blockstreak.<session-id>`, `askq.count.<session-id>`), descartáveis.
- 🟡 **O `askq.log` virou dado privado em 2026-11-11** — guarda o `tool_input` cru (pergunta, prévia de código, texto colado). O askq roda sob `umask 077` e aperta a pasta para `700` e o log para `600`. O scope-cop não faz o mesmo: medido hoje, a pasta está `drwx------` (efeito do askq) e o `scope-cop.log` segue `-rw-r--r--`. Não muda a cobertura (nenhuma); muda o que uma cópia ingênua desta pasta exporia.

### 3.13 · Batidas do juiz de forma do relato — `~/.claude/state/forma-relato/`

🔴 **REMOVIDO em 2026-08-09, a pedido do dono.** Os três hooks de `Stop` do `bootstrap` (`stop-prose-ceiling.py`, `stop-forma-relato.py`, `stop-regua-relato.py`) saíram do disco e o array `Stop` do `hooks.json` deixou de existir [confirmado — `git show 251d6ac --stat` e `python3 -c "import json; print(list(json.load(open('plugins/bootstrap/hooks/hooks.json'))['hooks']))"` → `['SessionStart', 'PostToolUse']`]. O que segue é HISTÓRICO: descreve o que existiu, não o que roda. O estado em disco que eles escreviam continua lá e ninguém mais o lê.

**Código novo desta rodada.** `plugins/bootstrap/hooks/stop-forma-relato.py` é um hook `Stop` que chama um modelo (`claude -p --model` com `FORMA_RELATO_MODEL`, default `haiku`) e só roda quando o turno passou pelo **`/visual`** (`usou_visual()`) **e** a resposta é um **relato** (*pelo menos um bloco de código E ≥ `MIN_PROSA = 2` linhas de prosa*). Sem o `/visual` a batida é `sem /visual no turno` e nenhum modelo é chamado.

- **Ativação confirmada** [confirmado]: está no array `Stop` de `plugins/bootstrap/hooks/hooks.json`, com `"timeout": 30`, ao lado do `stop-prose-ceiling.py`.
- **O que ele escreve:** `batida()` acrescenta uma linha JSON por execução em `<CLAUDE_CONFIG_DIR>/state/forma-relato/batidas.log`; e um arquivo-contador por (sessão + hash da resposta) para o anti-loop de `MAX_BLOQUEIOS = 2`. O diretório sai de `ESTADO`, que aceita override por `FORMA_RELATO_STATE` — [confirmado no comentário do código] a var própria existe porque isolar o teste via `CLAUDE_CONFIG_DIR` tirava a credencial do `claude -p` junto e o juiz passava a aprovar tudo por fail-open.
- **Por que o log é o ativo, e não subproduto:** o hook é fail-open em tudo que não seja reprovação explícita — sem `claude` no PATH, timeout, rc≠0 ou veredito ilegível, ele **passa**. Sem `batidas.log`, *"o juiz não está barrando"* e *"o juiz não está rodando"* são indistinguíveis. O log é a única prova de qual dos dois é o caso.
- **Estado real desta máquina** [confirmado, lido nesta sessão]:
  ```bash
  $ wc -l < ~/.claude/state/forma-relato/batidas.log
  228
  $ python3 -c "..."   # contagem por motivo, e veredito dos que julgaram
  {'sem texto': 74, 'nao e relato': 79, 'julgou': 50, 'stop_hook_active': 25}
  vereditos: {'passa': 30, <20 reprovações, cada uma com o defeito em texto livre>}
  ```
  ✅ **Mudou de estado nesta rodada.** Na anterior eram 12 batidas, todas `sem texto`, e o juiz nunca tinha chamado o modelo. Hoje ele julgou **50** vezes, aprovou 30 e reprovou 20. `~/.claude/state/` foi de 48K para **204K**, e o diretório do juiz responde por **104K** disso.
- 🔴 **A perda passou a ter conteúdo, não só contagem.** Cada uma das 20 reprovações grava o defeito em texto livre no campo `veredito` — frases como *"Resultado no parágrafo 3, primeira linha não diz nada"*. **Esse texto não existe em nenhum outro lugar**: não é derivável do transcript, não é regenerável (exigiria re-julgar cada resposta com o modelo), e é a única lista escrita de onde a régua de forma falhou na prática. Enquanto o log só tinha `sem texto`, apagá-lo custava um número; hoje custa o único corpus de calibração da régua.
- **Cobertura:** nenhuma. `~/.claude/` inteiro está fora de qualquer repo.
- Coberto por teste [confirmado, rodado nesta sessão] — `plugins/bootstrap/hooks/test_bootstrap_hooks.sh`:
  ```
  -- juiz de forma do relato
    ok   resposta curta nao gasta modelo
    ok   relato bom passa
    ok   relato ruim reprova
    ok   o juiz respondeu de verdade (nao foi fail-open)
    ok   FORMA_RELATO=0 desliga o juiz
    ok   transcript inexistente e fail-open
  ```
  O quarto caso existe porque os outros três verdes não valem se o juiz estiver mudo.

### 3.14 · Contadores e furos do teto de prosa — `~/.claude/state/prose-ceiling/`

🔴 **REMOVIDO em 2026-08-09, a pedido do dono.** Os três hooks de `Stop` do `bootstrap` (`stop-prose-ceiling.py`, `stop-forma-relato.py`, `stop-regua-relato.py`) saíram do disco e o array `Stop` do `hooks.json` deixou de existir [confirmado — `git show 251d6ac --stat` e `python3 -c "import json; print(list(json.load(open('plugins/bootstrap/hooks/hooks.json'))['hooks']))"` → `['SessionStart', 'PostToolUse']`]. O que segue é HISTÓRICO: descreve o que existiu, não o que roda. O estado em disco que eles escreviam continua lá e ninguém mais o lê.

`plugins/bootstrap/hooks/stop-prose-ceiling.py` é o vizinho mecânico: roda em todo turno, custa zero token, e nesta rodada ganhou **a regra do veredito na primeira linha**.

- **Ativação confirmada** [confirmado]: primeiro item do array `Stop` em `plugins/bootstrap/hooks/hooks.json`, `"timeout": 10`.
- **A regra nova, copiada do arquivo:** quando a última fala do usuário casa `PERGUNTA_FECHADA` e **não** casa `PERGUNTA_ABERTA` (pronome interrogativo abre pergunta que pede explicação), a primeira linha não-vazia da resposta tem que casar `ABRE_COM_VEREDITO` — senão entra o problema `"pergunta fechada sem veredito na 1a linha"`. O comentário registra o caso real que originou: a resposta trouxe a varredura inteira, com prova, e não dizia sim nem não.
- **O que ele escreve** em `<CLAUDE_CONFIG_DIR>/state/prose-ceiling/`:
  - `batidas.log` — uma linha por execução, inclusive as que aprovam;
  - `bypass.log` — uma linha por resposta que **furou** o teto (o hook desiste após `MAX_BLOQUEIOS = 2` para não travar a sessão);
  - um arquivo-contador por (sessão + hash do texto inteiro).
- **Estado real desta máquina** [confirmado]:
  ```bash
  $ wc -l < ~/.claude/state/prose-ceiling/batidas.log
  341
  $ python3 -c "..."   # contagem por motivo
  {'sem texto do assistente': 163, 'aprovou': 146, 'stop_hook_active': 25, 'barrou': 7}
  $ wc -l ~/.claude/state/prose-ceiling/bypass.log
  wc: .../bypass.log: open: No such file or directory
  ```
  O guarda **passou a barrar**: 7 bloqueios, contra 0 na rodada anterior. O `bypass.log` segue inexistente — nenhuma resposta reincidiu duas vezes na mesma chave, que é a condição para o hook desistir.
- **Consequência de durabilidade específica do `bypass.log`, e ela dobrou nesta rodada:** ele é o registro dos furos conhecidos, o próprio conserto sugerido pelo verificador é `rm` (§3.15), e agora **um segundo programa depende dele** — `ledger.py:furos_da_regua` conta cada linha do `bypass.log` como um furo e reporta ao dono (§3.14-b). Não há cópia; apagado é apagado, e o efeito deixou de ser só "o conformance esquece" para incluir "o dono passa a ver menos furos do que houve".
- **Volume dos três diretórios** [confirmado]: `du -sh ~/.claude/state` → **204K** (forma-relato 104K · prose-ceiling 96K · intent-guard 4,0K), contra 48K na rodada anterior.
- ⚠️ **Teto conhecido, documentado no cabeçalho do arquivo:** hook de plugin só carrega no `SessionStart` — sessão já aberta no momento da instalação fica descoberta até o próximo `/clear`.

### 3.14-b · A marca de "até onde o dono já viu" — `~/.claude/state/intent-guard/olhado`

Depósito **novo nesta rodada** (ver `data-stores.md` §B10), e o menor do inventário: um
arquivo com um número. Escrito e lido por `plugins/intent-guard/lib/ledger.py:furos_da_regua`.

- **Estado real desta máquina** [confirmado, medido nesta rodada]:
  ```bash
  $ ls -l ~/.claude/state/intent-guard/olhado
  -rw-r--r--  17 bytes
  $ python3 -c "…; print(ledger.furos_da_regua())"
  (20, 20, 1, PosixPath('~/.claude/state/intent-guard/olhado'))
  #  ↑ total, novos-desde-a-marca, nº de fontes que responderam
  ```
- **Cobertura: NENHUMA, e a perda é aceita** [confirmado — decisão desta rodada]. O arquivo
  vive fora do repositório, não entra em backup nenhum, e nada o replica.
- **O que se perde se sumir:** o "desde a última vez que você olhou" volta a valer o total
  inteiro — a contagem de furos aparece toda como nova. **O total não se perde**, porque ele
  é derivado dos logs do §3.13 e do §3.14, não deste arquivo.
- **Por que a perda é aceita:** o arquivo é um marcador de leitura, não um registro. O dano
  de perdê-lo é ver de novo um número que já tinha visto — enquanto o dado que importa (as
  linhas de furo) continua nos dois logs vizinhos. Recriar custa um `cmd_status`.
- ⚠️ **O que NÃO é aceito calado:** os logs de onde a contagem sai (§3.13, §3.14) continuam
  sem cópia, e ali a perda é real — o texto dos vereditos de reprovação não se regenera.

### 3.15 · Quem lê esses logs — `check_juiz_rodou` e `check_teto_rodou` no conformance

🔴 **REMOVIDO em 2026-08-09, a pedido do dono.** Os três hooks de `Stop` do `bootstrap` (`stop-prose-ceiling.py`, `stop-forma-relato.py`, `stop-regua-relato.py`) saíram do disco e o array `Stop` do `hooks.json` deixou de existir [confirmado — `git show 251d6ac --stat` e `python3 -c "import json; print(list(json.load(open('plugins/bootstrap/hooks/hooks.json'))['hooks']))"` → `['SessionStart', 'PostToolUse']`]. O que segue é HISTÓRICO: descreve o que existiu, não o que roda. O estado em disco que eles escreviam continua lá e ninguém mais o lê.

**Código novo desta rodada.** `plugins/bootstrap/lib/conformance.py` ganhou `check_juiz_rodou`, registrado ao lado de `check_teto_rodou` e `check_bypass_teto` na lista de checagens do módulo.

- **O que lê:** `check_juiz_rodou` monta `CLAUDE_DIR / "state" / "forma-relato" / "batidas.log"` e passa por `le_batidas()`, que devolve (contagem por motivo, idade da última em horas, resumo legível).
- **Como decide** (do próprio código):
  - arquivo ausente → desvio `"o juiz de forma nunca executou"`, com o conserto apontando para o array `Stop` de `plugins/bootstrap/hooks/hooks.json` — *hook fora dele é ignorado em silêncio e `claude plugin validate` passa mesmo assim*;
  - `mudo > julgou`, onde `mudo` soma os motivos que começam com `"juiz sem resposta"` → desvio `"o juiz esta mudo"`, com a causa comum nomeada: `claude -p` saindo com rc=1 e "Not logged in";
  - última batida com mais de 24h → desvio de silêncio;
  - senão → conforme.
- **Guarda de escopo:** as duas checagens saem cedo se `bootstrap@` não estiver ligado em `enabledPlugins` do `settings.json`. Acusar guarda ausente numa máquina que não instalou o guarda seria desvio inventado.
- ⚠️ **O furo do verificador continua no código, mas deixou de ser o caso deste disco** [confirmado]: com o `batidas.log` real de hoje (**228** linhas, `julgou` **50** e `juiz sem resposta` **0**), `mudo > julgou` é falso **por mérito** e a idade é recente — a checagem carimba "juiz de forma ativo" e desta vez ela está certa. O que não mudou: um log composto só de `sem texto` seguiria passando como saudável, porque o verificador cobre *não rodou* e *rodou e o modelo não respondeu*, e não cobre *rodou e nunca chegou ao modelo*.
- **Consequência de durabilidade:** esses `batidas.log` deixaram de ser log e viraram **entrada de um verificador**. Apagar `~/.claude/state/` não degrada só a auditoria retroativa — faz o conformance reportar "nunca executou" para um hook que está funcionando.
- 🔴 **E agora são DOIS verificadores lendo os mesmos dois arquivos, com filtros diferentes** [confirmado, li os dois]. O `conformance.py` conta **execuções** (`julgou` vs `juiz sem resposta`, para saber se o guarda está vivo); o `ledger.py:furos_da_regua` conta **reprovações** (`motivo == "julgou" and veredito != "passa"`, para dizer ao dono quantas vezes a régua foi furada). Mesmo arquivo de 228 linhas, respostas de naturezas distintas — "o guarda está ativo" e "20 furos". Apagar `~/.claude/state/` hoje quebra as duas leituras de uma vez, e cada uma falha de um jeito: uma acusa hook morto, a outra some com o histórico de furos (§3.14-b).
- Coberto por teste [confirmado, rodado nesta sessão]: `plugins/bootstrap/lib/test_conformance.py` traz `teste_juiz_de_forma_mudo()`, que semeia `state/forma-relato/batidas.log` num `CLAUDE_DIR` de mentira e afirma os dois desvios ("nunca executou" e "mudo"). Saída: `59 ok · 0 FAIL`.

### 3.15b · Interruptor da missão e reserva de arquivos — `~/.claude/andamento/` (casa única desde o rename de 2026-08-09)

Nasceu em 2026-08-02 com o gate que mantém a missão autônoma no motor Workflow. Ver `data-stores.md §B11` para a anatomia.

- **O plugin que batizou a pasta não existe mais, e a pasta continua com o nome dele.** `sovai` virou a skill `sprint` dentro do `project-skills` em 2026-08-09 (§2.2); quem escreve aqui hoje é `plugins/project-skills/hooks/pretooluse-motor-arma.sh` e `plugins/project-skills/hooks/reserva-de-arquivos.sh`. **A reserva mudou de casa no CÓDIGO e não no DISCO** — `plugins/sovai/hooks/reserva-de-arquivos.sh` → `plugins/project-skills/hooks/`, escrevendo o mesmo `~/.claude/andamento/reservas/`. [confirmado — `grep -n andamento plugins/project-skills/hooks/reserva-de-arquivos.sh`]
- 🟡 **Desde o rename de 2026-08-09 a casa é UMA** — `~/.claude/andamento/` guarda interruptor, reserva e memória de andamento, e a pasta com o nome do plugin extinto saiu do disco e do código. A pegadinha de restaurar a cópia errada morreu junto. O que continua valendo: a pasta não tem cobertura de backup nenhuma.

- **Perder não perde trabalho, e isso é por desenho.** O conteúdo é interruptor (`ativo-<session_id>` é arquivo **vazio**; o que significa é existir) e contador (`bloqueios-<session_id>`). Sumindo o diretório, o gate volta a ser mudo e a próxima missão o recria.
- **O único conteúdo com valor de leitura é `desistencias.log`** — uma linha por vez que o cap de 3 estourou. É diagnóstico ("o gate desistiu N vezes, vá ver por quê"), não dado de trabalho. Sem cobertura, e a perda custa a série histórica dessas desistências. **Mesma classe do `bypass.log`** do teto de prosa (§3.14): log de desistência existe justamente para desistir não ser silencioso, então perdê-lo devolve o silêncio.
- ⚠️ **A exposição real aqui é a inversa da dos outros ativos: não é perder, é sobrar.** Missão interrompida antes da entrega (sessão morta, `/clear`, limite de sessão) deixa o `ativo-*` aceso, e **a sessão inteira segue sem despachar sub-agente** sem que nada explique. ✅ **A poda por idade EXISTE hoje**, e é o conserto da dívida que este bloco declarava: `SPRINT_TTL_MIN` (default **720 min**) apaga o sinal velho e o `bloqueios-<sid>` órfão junto, registrando a linha em `expirados.log` — *"sinal ignorado ressuscitaria a cada consulta"*. A janela é larga de propósito: a missão que o gate protege é longa por definição. `[confirmado — `plugins/project-skills/hooks/pretooluse-motor-arma.sh`, o antigo `pretooluse-sovai-motor.sh`]` Diagnóstico e conserto manual continuam valendo dentro da janela: `ls ~/.claude/andamento/` e `rm` do sinal órfão.
- 🔴 **O aviso acima deixou de ser hipótese em 2026-08-02** `[confirmado]`: dos **três** `ativo-*` no disco, dois eram de sessões de **outros projetos ainda vivas** (transcript mexido há 2 e 10 minutos). Elas seguiam sem despachar sub-agente sem que nada explicasse. O sinal é por sessão, então o estrago não se espalha — mas também nada o recolhe.
- ✅ **O que o cap cobria virou medição na mesma rodada** `[confirmado]`: com o sinal aceso, um Workflow de um agente completou e o `bloqueios-<sid>` não se moveu — o motor **não** passa pelo gate. O cap fica como rede contra mudança futura do runtime, não por dúvida sobre isto.
- 🔴 **A mesma classe de defeito reapareceu em 2026-08-08, por outro arquivo do diretório** `[confirmado]`: a `reservas/<sessão>__<motor>.files` de um motor morto ficou no disco, e o motor seguinte **recusou-se a executar qualquer passo** — os 54 caminhos que ele precisava tocar apareciam reservados por alguém que já não existia. Perder a pasta não custa nada; **sobrar custa a rodada inteira**. Diagnóstico: `ls ~/.claude/andamento/reservas/` — vazio é o normal.
- **As duas naturezas que este bloco descrevia MUDARAM DE CASA em 2026-08-09** `[confirmado — `ls ~/.claude/andamento/`]`: `sinal-*`/`placar-*` (efêmeros de barra) e `duracoes-<projeto>.json` (a memória de quanto cada comando demora) **nascem agora em `~/.claude/andamento/`**, e a cobertura deles é descrita no §3.20. O que ficou aqui é a **cópia velha**, ainda lida pela cascata de legado. **Nenhuma das duas cópias tem cobertura** — a mudança de casa não melhorou nem piorou a durabilidade, só duplicou o lugar onde procurar.

### 3.15c · Log do gate do anúncio — `~/.claude/state/anuncio-acao/`

Nasceu em 2026-08-02 com `plugins/visual/hooks/stop-anuncio-sem-acao.py`. Ver `data-stores.md §B11a` para a anatomia. **Ainda não existe no disco** — o hook só cria o diretório quando arma pela primeira vez.

- **Sem cobertura**, mesma classe do `batidas.log` do juiz de forma (§3.14): fora do repo, fora de qualquer backup, e a perda custa a série histórica.
- **O que a perda custa aqui é específico:** a detecção do gate é lexical e o teto disso é conhecido — promessa escrita fora dos padrões passa batido. O `batidas.log` é o **único** instrumento para medir se o léxico está largo ou estreito demais, e para auditar falso positivo depois do fato. Sem ele, ajustar o gate vira palpite.
- ⚠️ **Diferente do §3.14, nenhum verificador o lê.** O `conformance.py` cobra o `forma-relato` em duas checagens (`check_teto_rodou`, `check_bypass_teto`); este log nasce sem par, então **hook mudo não é acusado por ninguém**. `[confirmado — `grep -c anuncio-acao plugins/bootstrap/lib/conformance.py` devolve 0]`

### 3.16 · Kill-switches e flags de modo

- [confirmado, remedido em 2026-12-03] `~/.claude/intent-guard/mode` e `~/.claude/context-guard/mode` **não existem** hoje (`ls` falha nos dois) — os dois guardas estão no padrão, ligados. O `SKILL.md` do intent-guard descreve `off`/`on` no arquivo `mode` (vale para todas as sessões, sem reload) e, para desligar por projeto, o arquivo `off` **na pasta por usuário do §3.7** (`ledger.py resolve-dir --cwd $PWD` diz qual) — não mais em `.claude/intent/off`: um `off` versionado num clone não desliga nada.
- Nomes de env var, copiados literalmente dos arquivos lidos: `PROSE_CEILING` (`=0` derruba o hook inteiro), `PROSE_CEILING_MAX` (só ajusta o número — `TETO_PADRAO = 6`; valor 0 ou lixo cai no padrão), `FORMA_RELATO` (`=0` kill-switch, `=interno` é o desligamento silencioso do subprocesso do próprio juiz), `FORMA_RELATO_MODEL`, `FORMA_RELATO_STATE`, `CLAUDE_CONFIG_DIR`, `GREEN_SUITE_DIR`, `GREEN_SUITE_TTL_SECS`, `PEDRO_PLUGINS_REPO`, `PEDRO_PLUGINS_FORCE_SYNC`, `PEDRO_PLUGINS_THROTTLE_SECONDS`, `PEDRO_PLUGINS_VERBOSE`, `PEDRO_PLUGINS_HOOK_RUNNING`, `PROJECT_DOC_COFRE_DIR`.
- Sem cobertura, e o efeito da perda é inverter comportamento em silêncio — não perder dado. Mesma classe do §3.11.

### 3.16b · Config do servidor de visão — `~/.claude/vision.json`

Nasceu em 2026-08-03 com o plugin `vision` (commit `4a4b59d`, v0.1.0). Ver `data-stores.md §B12` para a anatomia.

`[TODO: sem cobertura declarada]` — fora do repo, sem cópia, sem backup. Detalhe abaixo.

- **Sem cobertura.** Fora do repo, sem cópia, e — diferente do `config.json` do `/visual` (§3.11) — **sem semente versionada**: `plugins/vision/vision_mcp.py` declara *"nunca um endpoint chutado"*. O arquivo é a única fonte do endpoint além das env vars `QWEN_BASE`/`QWEN_MODEL`/`QWEN_TIMEOUT`.
- **O que se perde se sumir:** o endereço do servidor VL privado de quem instala. A tool `see_image` para e devolve *"servidor de visão não configurado… crie ~/.claude/vision.json"* — até alguém redigitar a config. É perda de **comportamento**, não de dado: o valor não é derivável do repo, mas vive na cabeça de quem administra o servidor.
- **Mesma classe do §3.11 e do §3.16:** config de máquina cuja perda não apaga conhecimento acumulado — desliga uma capacidade até ser reconfigurada. A diferença para o §3.16: aqui a falha não é silenciosa — a tool acusa com instrução.

### 3.16c · Arsenal do gauntlet — `~/.claude/gauntlet/arsenal.md`

Nasceu em 2026-08-09 com o `gauntlet` v0.3.2. Ver `data-stores.md §B15` para a anatomia.

`[TODO: sem cobertura declarada]` — fora do repo, sem cópia, sem backup. Detalhe abaixo.

- **Sem cobertura, e sem semente versionada.** O repositório é público e a lista é gosto de quem instala — pôr o arsenal de alguém no marketplace seria distribuir o repertório de uma pessoa como se fosse padrão. Mesma classe do `vision.json` (§3.16b) nisso.
- **O que se perde se sumir:** a lista curada à mão de bibliotecas, efeitos e fontes de referência. Nenhum comando a regenera — não é derivável do repo nem de histórico. A missão seguinte não quebra: a abertura segue calada e a disputa roda sem os recursos. É perda de **repertório**, silenciosa.
- **Diferença para o §3.16b:** lá a falha acusa com instrução na tela; aqui nada avisa. Quem perder o arquivo só descobre quando notar que os construtores voltaram a escrever tudo do zero.

### 3.16d · Missão do gauntlet — `<projeto>/.claude/gauntlet/<data>-<slug>/`

Nasceu em 2026-08-09 com o `gauntlet`. Ver `data-stores.md §B16` para a anatomia.

`[TODO: sem cobertura declarada]` — dentro do projeto, fora do git, sem cópia. Detalhe abaixo.

- **Fora do git por decisão, não por esquecimento.** A seção 1 do `.gitignore` exclui `.claude/gauntlet/` pela regra do repositório público: registro de trabalho não é produto. É a mesma classe do `.claude/visual/` (§3.14) e dos planos em `.claude/plans/`.
- **O que se perde se sumir:** a disputa inteira — os vereditos com o par de observações que os prova, os registros do alvo colhidos pelo reconhecimento, o caderno de vetos do dono e as duas âncoras que congelam a régua. Nada disso é derivável: os registros são observações de um alvo externo num momento, e o alvo muda.
- **A perda é silenciosa e some sozinha.** Some a pasta, some o sinal por idade (`GAUNTLET_TTL_MIN`, 12h), e nada acusa — só o arranque, e só enquanto o sinal existir (`runtime.md §21`). Uma missão longa interrompida e esquecida evapora sem deixar rastro em lugar nenhum.
- **O que reduz o estrago hoje**, e é pouco: a obra em si mora no projeto (o campo `raiz` do rito) e essa parte está no git de quem construiu. O que não volta é o **julgamento** — a prova de que aquilo ganhou do alvo.

### 3.16e · Procedência e auditoria do lixeiro — `${CLAUDE_CONFIG_DIR:-$HOME/.claude}/lixeiro/`

Entrou no inventário em 2026-08-12. Ver `data-stores.md §B17` para a anatomia.

`[TODO: sem cobertura declarada]` — fora do repo, sem cópia, sem backup. Detalhe abaixo.

- **Duas perdas de naturezas diferentes, e só uma se refaz.** O **registro** (`sessao-*.json`) se reconstrói sozinho na primeira anotação da sessão seguinte — é estado operacional. O **log de auditoria** (`colhido.jsonl` — tamanho: `wc -l < ~/.claude/lixeiro/colhido.jsonl`) não volta: é o histórico de tudo que o mecanismo já encerrou, e foi exatamente ele que permitiu datar, em 2026-08-11, uma suíte encerrada seis segundos depois de nascer (`runtime.md §18`). Sem esse arquivo, "o lixeiro matou meu teste" fica sendo palavra contra palavra.
- **Apagar o registro tem custo assimétrico**, e é o oposto do que parece: não é o mecanismo que sofre, é o processo. Sem procedência, o que estava de pé deixa de ser reconhecido por qualquer colheita automática e só sai pela `/faxina` manual. Por isso a v1.4.0 passou a remover o arquivo só quando não sobrou processo vivo.
- **Sem semente versionada, e é correto assim** — o conteúdo é o que ESTA máquina abriu, com caminhos de projeto dela. Mesma classe do `arsenal.md` (§3.16c) nesse ponto, e pelo mesmo motivo de repositório público.
- **A perda é silenciosa.** Nada acusa a falta: a pasta é recriada por `state_dir()` com `makedirs(exist_ok=True)` na primeira chamada, e a sessão segue como se nunca tivesse havido histórico.

### 3.16f · A série de execuções da missão — `<projeto>/.claude/.sprint/corridas.jsonl`

Entrou no inventário em 2026-08-16. Ver `data-stores.md §A11` para a anatomia.

`[TODO: sem cobertura declarada]` — dentro do repo, mas gitignorado (`.claude/.sprint/`), sem cópia nenhuma.

- **Duas perdas de naturezas diferentes, e só uma se refaz.** O **progresso** de cada execução se remede lendo o plano; o **custo em tokens, o tempo e o desfecho** de cada execução passada não saem de lugar nenhum — são medição de um evento que já acabou.
- **É por isso que a perda importa mais do que parece:** a série é o que responde "a missão avança ou gira em falso", e é ela que o `relance` lê antes de autorizar a próxima execução. Sem histórico, a decisão de relançar volta a ser palpite — que foi o defeito que o registro existe para matar.
- ⚠️ **Já perdeu linhas uma vez, e ninguém sabe por quê** (2026-08-15, num arquivo append-only por desenho). As três foram restauradas do que o próprio programa tinha impresso e marcadas com `restaurado:` — a **causa segue desconhecida**, então a perda pode se repetir sem aviso.
- **Sem semente versionada, e é correto assim** — o conteúdo é o que ESTA máquina executou, com o caminho do plano dela. Mesma classe do `arsenal.md` (§3.16c) nesse ponto.
- **O vizinho `paradas.jsonl` (mesma pasta, mesmo gitignore, `data-stores.md §A11b`) tem a MESMA cobertura: nenhuma, POR DECISÃO — e perde mais.** [confirmado — `ledger_corridas.py:caminho_paradas` escreve, `le_paradas` lê, e nada além deles toca o arquivo; quantas linhas hoje: `wc -l < .claude/.sprint/paradas.jsonl`] Ali mora uma linha por parada do laço com `causa`, `conserto` e o `sha` do commit; o commit sobrevive no git, mas a associação *pedra → conserto → corrida* só existe neste arquivo, e é dela que a seção de problemas do relatório final é derivada. Apagado, a história das paradas some e o relatório volta a sair da memória da sessão — que é o defeito que o registro existe para matar; o plano em si não depende dele. Fica fora do índice pela mesma regra do resto da pasta: registro de trabalho não é produto (`.gitignore:34`).

### 3.16g · A prova das quatro passadas da largada — `<projeto>/.claude/.sprint/precheck.json`

Entrou no inventário em 2026-08-21. Escrito por `plugins/project-skills/lib/precheck_largada.py` (`--relatorio`), lido pelo `--confere` antes da largada do `/sprint`.

- **Cobertura: NENHUMA, por decisão — e aqui a ausência é a resposta certa, porque o depósito é efêmero por NATUREZA.** [confirmado — gitignorado com a pasta inteira (`.gitignore:34`), e nesta rodada o arquivo nem existe no disco] Ele é a prova de que as quatro passadas do pré-check rodaram sobre ESTE plano; perder custa exatamente um comando: rodar `--relatorio` de novo.
- **O próprio programa o descarta quando o mundo muda.** A `marca` gravada cobre os passos abertos do plano + o registro selado; plano reescrito, passo novo ou decisão nova vencem o relatório, e o `--confere` recusa a largada até um `--relatorio` fresco. Um artefato desenhado para vencer sozinho não é candidato a backup — cópia velha dele seria pior que ausência, porque provaria uma conferência que já não vale. [confirmado — `precheck_largada.py:marca` e `confere_largada`]
- **RPO: irrelevante. RTO: um comando** (`precheck_largada.py <plano> --relatorio`).
- **A marca de largada divide a mesma resposta.** `<projeto>/.claude/.sprint/em-curso/<run_id>.json` (escrita por `ledger_corridas.py:abre` antes da chamada do motor, solta pelo `registra-run`) também é efêmera e gitignorada: a órfã de mais de 12h vira linha `morta-por-fora` na próxima leitura do ledger — perder a marca perde só a autópsia daquela corrida, nunca o plano. Sem backup, por decisão. [confirmado — `ledger_corridas.py:abre` e `colhe_orfas`]

### 3.16h · A marca de consentimento das permissões — `~/.claude/pedro-plugins-permissions-ok`

Entrou no inventário em 2026-08-21 (commit `bfbe936`, o pente fino). Escrita **só** pelo `/bootstrap:setup` (`apply-config.sh --consentir`), depois do "sim" do usuário, com o hash da lista aprovada; lida por `plugins/bootstrap/hooks/lib/apply-config.sh` quando o `/bootstrap:setup` o roda (sob demanda — nenhum hook de SessionStart o chama).

- **Cobertura: NENHUMA — e a perda é declarada barata.** Um arquivo-texto pequeno fora de qualquer repositório, sem cópia, sem backup. [confirmado — `apply-config.sh:CONSENT`, e o caminho mora em `~/.claude/`, o bloco (B) inteiro sem cobertura]
- **O que se perde se sumir:** só o *de acordo gravado*. O próximo `/bootstrap:setup` segura o merge de permissões dos defaults (env, flags e barra seguem aplicados) e avisa em vez de aplicar — nenhum dado some, nenhum comportamento inverte em silêncio: a mensagem do apply diz o que falta e como resolver. **Não há anistia:** máquina com o allow já mesclado, mas sem a marca, também pede o "sim" de novo; o que ela tem no `settings.json` continua lá.
- **RPO: irrelevante. RTO: um comando** — o `/bootstrap:setup` mostra a lista do que o merge acrescenta (`apply-config.sh --listar`) e regrava a marca com o de acordo.
- **Por que ela existe fora do repo, e é correto assim:** a marca é o consentimento de *quem instala*, por máquina — versioná-la no marketplace seria distribuir o "sim" de uma pessoa como default de todas. Mesma lógica do `arsenal.md` (§3.16c).

### 3.16i · Dossiê do PR externo — `${CLAUDE_CONFIG_DIR:-~/.claude}/pr-externo/<repo>__<branch>.json`

Entrou com o plugin `pr-externo` em 2026-11-19. Ver `data-stores.md §B19` para a anatomia.

`[TODO: sem cobertura declarada]` — fora do repo, sem cópia, sem backup. Detalhe abaixo.

- **O que é:** um JSON por par repositório + branch, com as seis provas que o motor junta antes de um PR para repositório de terceiro. Escrito por `pr_externo.py:grava` (temporário `.tmp` + `os.replace`), casa em `casa_dos_dossies` com override por `PR_EXTERNO_DIR`. [confirmado — `plugins/pr-externo/lib/pr_externo.py`; o plugin está ligado nesta máquina e a pasta tem **1** dossiê (`ls ~/.claude/pr-externo | wc -l`, 2026-12-03)]
- **Perder falha FECHADO, nunca aberto.** Sem dossiê, o hook de PreToolUse barra a abertura do PR (*"não existe dossiê para a branch"*) — a direção do erro está escrita no cabeçalho do módulo: liberar o que devia barrar é o erro caro. Nada é publicado por engano; o custo é refazer as provas. [confirmado — `pr_externo.py`, o ramo `if not d: return BARRA`]
- **RPO: total. RTO: rerodar a skill** — as provas são coletadas de novo do GitHub e do repositório, exceto os julgamentos registrados à mão (ex.: o veredito de cada duplicata), que voltam a ser pedidos.

### 3.17 · Destino dos secrets — política do usuário

- [confirmado] Revisto em 2026-11: o cofre no iCloud saiu. O destino agora é política do usuário (`~/.claude/project-skills/segredos.json`, `journal.py segredos`): `descartar` (padrão), `gerenciador` (nada no disco; a doc aponta o item) ou `arquivo-local` (0600 em `~/.claude/project-skills/segredos/`, recusa pasta sincronizada e pasta do repo). O nome do arquivo (só `arquivo-local`) é `<basename>-<8 hex do sha1 do path absoluto>.env`, para dois projetos homônimos não colidirem.
- **Sem backup, de propósito.** O arquivo é cópia; a fonte do valor é o `.env`/servidor/gerenciador. Pasta sincronizada é recusada para o segredo não sair da máquina.
- 🟡 **Depósito novo ao lado, o sal da etiqueta — `${CLAUDE_CONFIG_DIR:-~/.claude}/project-skills/journal.salt` (2026-11-11).** A etiqueta `‹cofre:LABEL:xxxxxxxx›` que fica no journal passou a ser HMAC-SHA256 com um sal desta instalação (32 bytes aleatórios em hex, `0600`, pasta `0700`), criado na primeira necessidade por `journal.py:_sal`; override por `PROJECT_DOC_SALT_FILE`. Medido hoje: o arquivo existe, 64 bytes, `-rw-------`. [confirmado]
  - **Sem cópia, e é o certo** — o sal existe para nunca sair da máquina; quem tivesse o journal e o sal voltaria a poder testar palpites contra a etiqueta.
  - **O que a perda custa:** um sal novo nasce sozinho, sem erro. A partir daí o mesmo valor ganha etiqueta diferente, e as já gravadas no journal deixam de ser recalculáveis. No modo `arquivo-local` o efeito é concreto: `stash_secrets` deduplica pela chave (`LABEL:hash`), então o mesmo segredo volta a ser gravado em linha nova. [confirmado — leitura de `_sal` e `stash_secrets`; não exercitado]
- A política em si (`segredos.json`) tem override por `PROJECT_DOC_SEGREDOS_CFG`, e o destino do modo `arquivo-local` por `PROJECT_DOC_COFRE_DIR`.
- O símbolo `scrub()` é o que alimenta o destino: scorer em camadas (PEM → connection string → JWT → prefixos de provider → par JSON → `chave=valor` → prosa perto de token de alta entropia → token de alta entropia sem rótulo → cofre; `‹revisar?›` só para o de cara de código). Política declarada no código: *nomes e contexto SIM, valores NÃO*.
- Coberto por teste [confirmado, rodado nesta sessão]: `python3 plugins/project-skills/lib/test_journal.py` → `TODOS OS 123 CHECKS PASSARAM`.

### 3.18 · Estado por-sessão em `/tmp` e sentinelas de sync

- [confirmado] `plugins/context-guard/hooks/context-guard-reset.sh` remove `claude-context-pct-<session>`, `claude-context-tok-<session>` e `claude-context-warned-<session>` da própria sessão — no temporário **do sistema** (`lib-tmpdir.sh`, não `/tmp` cravado) — e faz prune de órfãos com `-mtime +1`. O comentário guarda o defeito anterior: o glob antigo apagava o sentinel de **todas** as sessões e rearmava o bloqueio das já abertas.
- 🟢 **O ramo `unknown` morreu em 2026-08-21** [confirmado — commit `bfbe936`]: os hooks com sentinela por sessão deixaram de gravar arquivo com `session_id` "unknown" quando o payload vem sem sessão — agora liberam sem gravar nada. Era a mesma classe do defeito do context-guard v1.1: sentinela "unknown" é estado **compartilhado entre sessões** disfarçado de por-sessão. Consequência de durabilidade: uma família de arquivos órfãos deixou de nascer; a que já existe no disco expira pelo prune normal.
- [confirmado] `session-sync.sh` usa `LAST_SYNC_FILE="$HOME/.claude/plugins/.pedro-plugins-last-sync"` (existe, vazio, mtime de hoje 18:56) e `LOCK_DIR="$HOME/.claude/plugins/.pedro-plugins-sync.lock"` (não existe agora — o lock é criado com `mkdir` e removido por `trap ... EXIT INT TERM`; lock com mais de 300s é quebrado).
- Perda: nula em conteúdo. O pior efeito de apagar o `last-sync` é um ciclo de sync extra.

### 3.19 · Saída do `/visual`, do qa-loop e da vistoria no repo — `.claude/visual/`, `.claude/qa-loop/`, `.claude/vistoria/`

- [confirmado] Ignorados por `.gitignore:58` e `.gitignore:57` (`git check-ignore -v`, 2026-12-03), na seção *retrato desta máquina*. `.claude/visual/` tem **100** arquivos (**5,2M**) nesta rodada, contra 84 na anterior; `.claude/qa-loop/` tem **4,0K**.
- **Cobertura: NENHUMA, e é a resposta certa.** `git check-ignore -v .claude/visual/` devolve `.gitignore:58` — o diretório mora na árvore de trabalho, parece protegido e está fora do índice. Não há push a dar, não há cópia em lugar nenhum, e nenhum backup o alcança. [confirmado]
- **A perda continua barata, e agora dá pra dizer por quê com número.** São HTML de apresentação, não fonte: quem os produz é o `/visual` a partir do plano (§3.5) e do estado do disco, que são os depósitos que de fato importam. Perder as 100 páginas custa reapresentação, não conhecimento.
- 🟡 **O que MUDOU nesta rodada não é a cobertura — é que a ausência dela passou a ter consequência mensurável.** Desde 2026-08-03 o diretório é auditável por `python3 plugins/visual/lib/regua_audit.py paginas`, que mede cada página contra a régua de texto. Saída desta sessão: **100 páginas · 83 com violação** (1283 duas-frases · 1042 teto-140 · 16 conectivo · 9 páginas sem perfil de gerador). [confirmado, rodado nesta sessão]
- **O vizinho `.claude/vistoria/` (108K, 5 arquivos, `.gitignore:20`) é o mesmo caso com UMA exceção.** As três páginas e o JSON de achados voltam rodando `medidor.py --json | pagina.py --dir .claude/vistoria`; o `piloto-leitor-2026-08-09.json`, não — ele é a rodada-piloto do leitor por agente, julgamento escrito à mão, e nenhum comando o refaz. Cobertura: nenhuma, para os dois. [confirmado — `git check-ignore -v .claude/vistoria/` → `.gitignore:20`, e o campo `_piloto` do JSON]
- **A auditoria não é depósito** — é derivada a cada execução sobre os arquivos do disco. Não há o que envelhecer nem o que restaurar: some com as páginas e volta com elas.
- ⚠️ **O que ENVELHECE é o número congelado no `.claude/limites-aceitos.md` (§2.6), e ele já envelheceu.** O registro guarda **99 páginas · 82 com violação** do dia da decisão; a medição de hoje dá 100 · 83, e a página nova (`2026-08-03-status-consolidado.html`, de hoje 16:22) está entre as reprovadas — contra a premissa escrita do próprio limite, *"a régua passa a valer para página nova"*. **Consequência de durabilidade específica:** o arquivo coberto pelo git guarda a saída de um comando cujo alvo **não** é coberto e muda sozinho. A cobertura protege o registro da decisão, nunca a validade dela. [confirmado — as duas medições comparadas nesta sessão]

---

## 4 · RPO / RTO

Números por classe, todos derivados dos mecanismos acima. [inferido] onde não houve exercício de restauração.

- **Código dos plugins + catálogo + docs** — RPO = *desde o último push manual*. [confirmado] Não há automação que empurre esses arquivos; o único push automático leva um arquivo só (§1.1). RTO = tempo de um `git clone` [inferido, não exercitado nesta sessão].
- **Manifest do bootstrap** — RPO ≤ 24h enquanto uma sessão for aberta dentro da janela do throttle (`THROTTLE_SECONDS` default `86400`) e o apply passar limpo. RPO = ∞ se o apply falhar em toda tentativa (o snapshot é pulado, por desenho).
- **Contrato de tier e registro de limites (§2.5, §2.6)** — mesma classe acima: RPO = *desde o último push manual*, RTO = um `git clone`. Nenhum dos dois tem push automático; o `r8-tiers.json` tem, em compensação, dois verificadores que acusam divergência entre as cópias antes do commit.
- **História anterior do repo (§3.1)** — RPO = ∞. Não há segunda cópia. RTO = irrecuperável se a máquina morrer.
- **Journal, ledger, atas, planos, grafo, `~/.claude/**`** — RPO = ∞ para todos. Nenhum tem cópia.
- **Destino dos secrets (§3.17)** — sem RPO: é cópia; a fonte do valor mora fora deste projeto.
- **Green-cache (§3.8)** — RPO irrelevante: a perda é um cache MISS e a suite roda.

## 5 · Restauração testada

[confirmado] **Nenhuma restauração de backup foi exercitada nesta sessão, e não há procedimento de restauração escrito no repo.** O que foi exercitado e passou:

```bash
$ bash plugins/bootstrap/hooks/test_bootstrap_hooks.sh      # 104 ok · 0 FAIL
$ python3 plugins/bootstrap/lib/test_conformance.py         # 57 ok · 0 FAIL
$ python3 plugins/intent-guard/lib/test_ledger.py           # test_ledger: OK
$ python3 plugins/intent-guard/lib/test_estado_fora_do_repo.py  # 19 ok, 0 falhas
$ python3 plugins/project-skills/lib/test_journal.py           # TODOS OS 123 CHECKS PASSARAM
$ python3 plugins/project-skills/lib/test_plan_state.py             # OK
$ python3 plugins/project-skills/lib/test_cobertura.py              # OK
$ python3 plugins/handoff/lib/test_handoff_skill.py                 # OK
```

(Rodados de novo em 2026-12-03.)

O `test_ledger.py` ganhou nesta rodada o caso que prova a regra de leitura da marca do §3.14-b — e ele é do tipo que protege contra o pior modo de falha: com o diretório de estado vazio, `furos_da_regua()` tem que devolver `(0, 0, 0)`, e o comentário nomeia o defeito histórico que a asserção fecha — *"foi assim que o `bypass.log` ausente virou o elogio 'nenhuma resposta furou o teto' com o teto furado"*. Com as duas fontes semeadas, `fontes == 2` e o total é 3 (2 furos do teto + 1 reprovação do juiz; `passa` e `nao e relato` não contam). [confirmado, li os três casos]

Esses testes provam **round-trip de estado** (o snapshot devolve o manifest inteiro e é idempotente; o fold do journal reconstrói o estado vivo; o ledger sobrevive a append concorrente) — não provam restauração a partir de cópia, porque cópia não existe.

O caso mais próximo de restauração exercitado é o round-trip do manifest: `plugins/bootstrap/hooks/test_bootstrap_hooks.sh` roda o snapshot duas vezes e afirma `pedro-plugins continua com N plugins`, `graphify-guard preserva enabled=false`, `intent-guard preserva enabled=true`, `2a rodada e idempotente` — **104 ok · 0 FAIL** no run de 2026-12-03. É a prova de que uma máquina nova reconstruída pelo manifest chega ao mesmo estado — para os **terceiros**, que é o que o manifest cobre.

⚠️ **O `N` não está cravado no teste, e essa é a única razão de a asserção não ter apodrecido.** A suíte deriva o número do próprio manifest na hora (`jq "[…] | .plugins[] | length"`), então o catálogo pôde ir de 19 para 24 sem quebrar nada. Um teste que carimbasse `19` teria ficado vermelho no primeiro plugin novo — ou, pior, teria sido "consertado" trocando o número, que é a forma de a asserção deixar de medir o que dizia medir.

---

## Resumo de exposição

Ordenado por custo da perda, do pior para o mais barato:

- 🔴 **A história anterior do repo** — 721 commits só alcançáveis pelas 30 tags locais (archive/rescue/resgate), nenhuma no remote (§0, §3.1, medido em 2026-12-03). Irrecuperável e sem substituto.
- 🔴 **Journal do project-doc** (4,8M, 1133 eventos) e **aprendizado cross-projeto do qa-loop** — conhecimento acumulado, não regenerável, zero cobertura (§3.2, §3.9).
- 🔴 **Atas, planos ticáveis e ledger do intent-guard** — registro de decisão com prova anexada; append-only protege contra corrupção, não contra sumiço (§3.4, §3.5, §3.7). ⚠️ **Os planos subiram de classe nesta rodada:** com o bloco `requisitos` no topo do arquivo, num projeto sem PRD o `.plan.json` passou a ser também o único lugar onde o *pedido* está escrito, não só a execução (§3.5).
- 🔴 **Os 20 vereditos de reprovação do juiz de forma** — texto livre descrevendo cada defeito, sem cópia e sem regenerador; era contagem na rodada anterior, virou corpus nesta (§3.13).
- 🔴 **Os dois acumulados de `~/.claude/` que NENHUM comando refaz** — as durações por comando (§3.20) e as regras de escrita das páginas (§3.11a). Os dois só existem porque algo rodou ou foi reprovado dezenas de vezes nesta máquina; os dois moram fora de qualquer repositório; e nenhum verificador acusa a perda. Fora do índice não por decisão sobre eles, mas porque `~/.claude/` inteiro está fora.
- 🟡 **Batidas do juiz de forma e do teto de prosa** — entrada de **dois** verificadores desde esta rodada (o conformance, que pergunta se o guarda está vivo, e o `furos_da_regua`, que conta furos pro dono); apagar faz um reportar "nunca executou" para hook que funciona e o outro perder o histórico de furos (§3.13, §3.14, §3.14-b, §3.15).
- 🟡 **Preferências e kill-switches** (`config.json` do `/visual`, arquivos `mode`, `vision.json`) — perder não custa dado, custa **inversão silenciosa de comportamento**; o `vision.json`, em vez de inverter, para a tool com mensagem pedindo reconfig (§3.11, §3.16, §3.16b). A marca de consentimento das permissões (§3.16h) é o caso mais barato da classe: a perda só segura o merge com aviso na tela, e um `/bootstrap:setup` a regrava.
- 🟢 **Grafo do graphify, saída do `/visual`, baseline de hooks** — regeneráveis por comando (§3.3, §3.6, §3.19).
  ⚠️ **Com uma ressalva desde 2026-08-03:** as 100 páginas de `.claude/visual/` seguem descartáveis, mas o que as isenta da régua (`.claude/limites-aceitos.md`, §2.6) é um arquivo **coberto** que guarda a medição de um alvo **não coberto** — e a medição já saiu do lugar (99·82 registrados contra 100·83 medidos hoje). Cobertura de git protege o registro da decisão, nunca a validade dela.
- 🟢 **Contrato de tier e registro de limites** (`_shared/r8-tiers.json`, `.claude/limites-aceitos.md`) — rastreados e cobertos pelo remote (§2.5, §2.6). O valor volta com um `git checkout`; o **julgamento escrito ao lado dele** (o `porque` de cada tier, o motivo de aceitar cada limite) não sai de comando nenhum.
- 🟢 **Green-cache e sentinelas de `/tmp`** — perda é não-evento; o próprio código já poda (§3.8, §3.18).
  ⚠️ **Com uma ressalva desde 2026-08-03:** a sentinela `claude-plan-sessao-*` guarda **conteúdo** (o id do plano daquela sessão), não um sim/não. Perdê-la não perde trabalho — o resumo de fim de turno apenas volta a **relatar** em vez de afirmar, e a marca renasce no próximo passo marcado. Degrada a precisão, nunca o dado. `[confirmado — `plan_state.py:_plano_da_sessao` devolve `None` em qualquer erro de leitura, e o `brief` trata `None` como "não sei"]`
- 🔵 **Destino dos secrets** — sem replicação, de propósito; o valor tem fonte própria (§3.17).
