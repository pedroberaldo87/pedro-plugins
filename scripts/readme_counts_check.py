#!/usr/bin/env python3
"""readme_counts_check.py — reprova número de contagem defasado no README.

São dois: `README.md` (inglês, o principal) e `README.pt-BR.md` (português). Cada um é
conferido com os padrões do seu idioma (`padrao_en` / `padrao`), contra os mesmos números.

O README é a vitrine do marketplace e afirma quantidade: quantos plugins o catálogo
tem, quantos o `bootstrap` liga de fábrica, quantos hooks precisam de `jq`, quantos
plugins registram hook e quantos registros isso dá. Todo esse número é DERIVÁVEL do
repositório — e nenhum deles era conferido, então o README envelhecia calado enquanto
plugin novo entrava. Este script é o cobrador: extrai cada número afirmado, recalcula
do repositório e reprova quando divergem.

Uso:
    python3 scripts/readme_counts_check.py            # confere, exit 1 se divergir
    python3 scripts/readme_counts_check.py --json

Afirmação que o padrão não acha também reprova: gate que não consegue medir tem que
dizer que não mediu (Artigo 4 da constituição), nunca ficar verde por omissão.

Fail-open só para falha de infraestrutura (README ausente, `hook_contract.py` que não
roda): a afirmação vira "não medida" no relatório e não derruba o commit.
"""
import argparse
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Dois README com o mesmo conteúdo: o inglês é o principal, o português é a tradução.
# Os números e os nomes têm que bater nos DOIS — cada idioma com o seu padrão de texto
# (a âncora é a frase, que muda de idioma; o número que ela carrega, não).
README = os.path.join(ROOT, "README.pt-BR.md")      # padrões em português (padrao)
README_EN = os.path.join(ROOT, "README.md")         # padrões em inglês (padrao_en)
READMES = (("pt", README), ("en", README_EN))


# ── os números reais, cada um derivado da sua fonte ───────────────────────────

def _catalogo():
    """Quantos plugins o marketplace distribui (a fonte da verdade é o catálogo)."""
    with open(os.path.join(ROOT, ".claude-plugin", "marketplace.json"), encoding="utf-8") as f:
        return len(json.load(f)["plugins"])


def _manifest_liga_desliga():
    """(ligados, desligados) na receita do bootstrap para o próprio marketplace."""
    caminho = os.path.join(ROOT, "plugins", "bootstrap", "config", "manifest.json")
    with open(caminho, encoding="utf-8") as f:
        dados = json.load(f)
    for mk in dados.get("marketplaces", []):
        if mk.get("name") == "pedro-plugins":
            ps = mk.get("plugins", [])
            ligados = sum(1 for p in ps if p.get("enabled"))
            return ligados, len(ps) - ligados
    raise LookupError("manifest.json não declara o marketplace pedro-plugins")


def _manifest_desligados_nomes():
    """Os NOMES desligados na receita do bootstrap — a contagem certa com nome errado
    manda o instalador ligar o plugin errado, e o número sozinho não pega isso."""
    caminho = os.path.join(ROOT, "plugins", "bootstrap", "config", "manifest.json")
    with open(caminho, encoding="utf-8") as f:
        dados = json.load(f)
    for mk in dados.get("marketplaces", []):
        if mk.get("name") == "pedro-plugins":
            return sorted(p["name"] for p in mk.get("plugins", []) if not p.get("enabled"))
    raise LookupError("manifest.json não declara o marketplace pedro-plugins")


def _hooks_com_jq():
    """Mesma conta do comando publicado no README: hooks .sh que citam jq.

    Fora da conta, como em `scripts/test_sem_jq.sh`: `test_*` (suíte, não hook) e
    TODA biblioteca de `_shared/` — a cópia em `plugins/*/hooks/` é vendoring do
    mesmo arquivo, não um hook a mais. A lista de nomes é derivada de `_shared/`
    para que vendorar uma biblioteca nova não mude o número.
    """
    jq = re.compile(r"\bjq\b")
    vendorados = {a for a in os.listdir(os.path.join(ROOT, "_shared"))
                  if a.endswith(".sh")}
    n = 0
    base = os.path.join(ROOT, "plugins")
    for plugin in sorted(os.listdir(base)):
        pasta = os.path.join(base, plugin, "hooks")
        if not os.path.isdir(pasta):
            continue
        for arq in sorted(os.listdir(pasta)):
            if not arq.endswith(".sh"):
                continue
            if arq.startswith("test_") or arq in vendorados:
                continue
            with open(os.path.join(pasta, arq), encoding="utf-8", errors="replace") as f:
                if jq.search(f.read()):
                    n += 1
    return n


def _hooks_que_decidem():
    """Hooks da classe B — os que leem pelo payload o campo que DECIDE.

    Mesma regra de `scripts/test_sem_jq.sh` (LISTA_B): linha fora de comentário
    que cita o leitor (`jq`, `hj_campo`, `hj_eh_falso`) e, na mesma linha, um dos
    três campos de decisão. Fora da conta, como lá: `test_*` e as bibliotecas
    vendoradas de `_shared/`.
    """
    decide = re.compile(r"(jq|JQ|hj_campo|hj_campo_ou|hj_eh_falso)"
                        r"[^#]*(tool_input\.command|session_id|stop_hook_active)")
    vendorados = {a for a in os.listdir(os.path.join(ROOT, "_shared"))
                  if a.endswith(".sh")}
    n = 0
    base = os.path.join(ROOT, "plugins")
    for plugin in sorted(os.listdir(base)):
        pasta = os.path.join(base, plugin, "hooks")
        if not os.path.isdir(pasta):
            continue
        for arq in sorted(os.listdir(pasta)):
            if not arq.endswith(".sh"):
                continue
            if arq.startswith("test_") or arq in vendorados:
                continue
            with open(os.path.join(pasta, arq), encoding="utf-8", errors="replace") as f:
                if any(decide.search(ln) for ln in f if not ln.lstrip().startswith("#")):
                    n += 1
    return n


def _skills():
    """(plugins, skills no total, plugins que trazem uma só) — um SKILL.md, uma skill."""
    base = os.path.join(ROOT, "plugins")
    por_plugin = [len([s for s in os.listdir(os.path.join(base, p, "skills"))
                       if os.path.isfile(os.path.join(base, p, "skills", s, "SKILL.md"))])
                  if os.path.isdir(os.path.join(base, p, "skills")) else 0
                  for p in sorted(os.listdir(base))
                  if os.path.isdir(os.path.join(base, p))]
    return len(por_plugin), sum(por_plugin), por_plugin.count(1)


def _plugins_com_hooks():
    """Plugins que registram hook = os que têm hooks/hooks.json (nunca na raiz)."""
    base = os.path.join(ROOT, "plugins")
    return sum(1 for p in os.listdir(base)
               if os.path.isfile(os.path.join(base, p, "hooks", "hooks.json")))


def _registros_de_hook():
    """Total de registros, medido pelo mesmo script que o README cita."""
    hc = os.path.join(ROOT, "scripts", "hook_contract.py")
    saida = subprocess.run([sys.executable, hc, "--json"], cwd=ROOT,
                           capture_output=True, text=True, encoding="utf-8", errors="replace", check=True, stdin=subprocess.DEVNULL, start_new_session=True).stdout
    return json.loads(saida)["entries"]


def _vendoring():
    """(cópias, pastas de destino) no mapa SPECS de scripts/sync-shared.sh."""
    with open(os.path.join(ROOT, "scripts", "sync-shared.sh"), encoding="utf-8") as f:
        texto = f.read()
    bloco = texto[texto.index("\nSPECS=(") + 1:]
    bloco = bloco[:bloco.index("\n)")]
    pares = [linha.strip().strip('"').split("::") for linha in bloco.splitlines()
             if "::" in linha and not linha.strip().startswith("#")]
    return len(pares), len({destino for destino, _ in pares})


# ── as afirmações do README, cada uma ancorada no seu padrão ──────────────────
#
# A âncora é o TEXTO ao redor, nunca o número da linha: linha se desloca a cada
# parágrafo novo e o gate passaria a medir outra frase.

AFIRMACOES = [
    {
        "id": "catalogo",
        "onde": "subtítulo do topo",
        "padrao": r"\*\*(\d+) plugins · Markdown",
        "padrao_en": r"\*\*(\d+) plugins · Markdown",
        "real": lambda: (_catalogo(),),
        "conserto": "conte com: python3 -c \"import json;print(len(json.load(open('.claude-plugin/marketplace.json'))['plugins']))\"",
    },
    {
        "id": "skills",
        "onde": "frase das skills, logo abaixo do subtítulo",
        "padrao": r"Os (\d+) plugins somam \*\*(\d+) skills\*\* — (\d+) trazem uma só",
        "padrao_en": r"The (\d+) plugins add up to \*\*(\d+) skills\*\* — (\d+) ship exactly one",
        "real": _skills,
        "conserto": "conte com: ls -d plugins/*/skills/*/SKILL.md | wc -l"
                    " (e o rateio por plugin com: for p in plugins/*/;"
                    " do echo $(ls -d $p/skills/*/SKILL.md 2>/dev/null | wc -l); done)",
    },
    {
        "id": "liga-desliga",
        "onde": "resultado do /bootstrap:setup",
        # Sem número na frase: o par sai do comando publicado ao lado dela (quem
        # confere que ele imprime o par real é test_readme_counts_check.py). Aqui só
        # se exige a frase e que o manifest seja legível.
        "padrao": r"\*\*todos os plugins do manifest ligados, menos os desligados de fábrica\*\*",
        "padrao_en": r"\*\*every plugin in the manifest enabled, except the ones disabled by default\*\*",
        "real": lambda: _manifest_liga_desliga() and (),
        "conserto": "a receita é plugins/bootstrap/config/manifest.json (campo enabled)",
    },
    {
        "id": "hooks-jq",
        "onde": "tabela de dependência externa",
        "padrao": r"\|\s*(\d+) hooks — `grep -rl",
        "padrao_en": r"\|\s*(\d+) hooks — `grep -rl",
        "real": lambda: (_hooks_com_jq(),),
        "conserto": "conte com: grep -rl '\\bjq\\b' plugins/*/hooks/*.sh"
                    " | grep -v -e /test_ $(ls _shared/*.sh | sed -E 's#.*/#-e /#')"
                    " | wc -l",
    },
    {
        "id": "hooks-decisao",
        "onde": "tabela de dependência externa (a célula do jq)",
        "padrao": r"os (\d+) hooks que decidem",
        "padrao_en": r"the (\d+) hooks that make a decision",
        "real": lambda: (_hooks_que_decidem(),),
        "conserto": "conte com: bash scripts/test_sem_jq.sh (linha 'classe B')",
    },
    {
        "id": "hooks-plugins",
        "onde": "abertura de 'Hooks automáticos'",
        "padrao": r"(\d+) plugins registram hooks que disparam sem slash command",
        "padrao_en": r"(\d+) plugins register hooks that fire without a slash command",
        "real": lambda: (_plugins_com_hooks(),),
        "conserto": "conte com: ls -d plugins/*/hooks/hooks.json | wc -l",
    },
    {
        "id": "hooks-registros",
        "onde": "abertura de 'Hooks automáticos'",
        "padrao": r"(\d+) registros no total",
        "padrao_en": r"(\d+) registrations in total",
        "real": lambda: (_registros_de_hook(),),
        "conserto": "conte com: python3 scripts/hook_contract.py",
    },
    {
        "id": "vendoring",
        "onde": "seção do código compartilhado (_shared/)",
        "padrao": r"(\d+) cópias em (\d+) pastas de destino",
        "padrao_en": r"(\d+) copies in (\d+) destination folders",
        "real": _vendoring,
        "conserto": "conte com: sed -n '/^SPECS=(/,/^)/p' scripts/sync-shared.sh"
                    " | grep -v '^ *#' | grep '::' | sed 's/::.*//' | sort | uniq -c | wc -l"
                    " (pastas) e o mesmo sem o sort/uniq (cópias)",
    },
]


# As duas passagens que LISTAM os desligados pelo nome. O grupo 1 é o trecho onde
# os nomes aparecem; dele saem os identificadores entre crases que existem no catálogo.
NOMES_DESLIGADOS = [
    {
        "id": "desligados-nomes-setup",
        "onde": "resultado do /bootstrap:setup",
        "padrao": r"desligados? de fábrica\*\*\s*\n\(([^)]*)\)",
        "padrao_en": r"disabled by default\*\*\s*\n\(([^)]*)\)",
    },
    {
        "id": "desligados-nomes-plugins",
        "onde": "abertura de 'Plugins'",
        "padrao": r"desligados? de fábrica\*\* na receita do `bootstrap`[^:]*:(.*?)Ligar:",
        "padrao_en": r"disabled by default\*\* in the `bootstrap` recipe[^:]*:(.*?)Enable:",
    },
]


# A tabela de 'Hooks automáticos': cada linha é `plugin` | Eventos | Papel. O grupo 2 é a
# célula Eventos ('SessionStart · PreToolUse×5 · ...'); sem '×N' o evento conta 1.
TABELA_HOOKS = r"^\| `([a-z0-9-]+)` \| ([A-Z][A-Za-z]+(?:×\d+)?(?: · [A-Z][A-Za-z]+(?:×\d+)?)*) \|"


def _eventos_de_hook(plugin):
    """{evento: nº de comandos} no hooks/hooks.json do plugin."""
    with open(os.path.join(ROOT, "plugins", plugin, "hooks", "hooks.json"),
              encoding="utf-8") as f:
        d = json.load(f)
    return {ev: sum(len(x.get("hooks", [])) for x in lst)
            for ev, lst in d.get("hooks", d).items()}


def _confere_tabela_de_hooks(texto, achados, nao_medidas, arquivo=None):
    """AUD-K99: o '×N' de cada linha da tabela de hooks bate com o hooks.json do plugin."""
    for m in re.finditer(TABELA_HOOKS, texto, re.MULTILINE):
        try:
            reais = _eventos_de_hook(m.group(1))
        except Exception as e:                      # infra quebrada não derruba commit
            nao_medidas.append("hooks-tabela %s — não medido (%s)" % (m.group(1), e))
            continue
        afirmados = {}
        for ev in m.group(2).split(" · "):
            nome, _, n = ev.partition("×")
            afirmados[nome] = int(n or 1)
        if afirmados != reais:
            achados.append({
                "id": _id({"id": "hooks-tabela"}, arquivo),
                "onde": "tabela de 'Hooks automáticos'",
                "linha": texto[:m.start()].count("\n") + 1,
                "afirmado": m.group(2),
                "real": " · ".join(ev if n == 1 else "%s×%d" % (ev, n)
                                   for ev, n in reais.items()),
                "msg": "a linha de `%s` diz %s, o hooks.json registra %s"
                       % (m.group(1), afirmados, reais),
                "conserto": "conte em plugins/%s/hooks/hooks.json" % m.group(1),
            })


def _padrao(af, lang):
    """O padrão da afirmação no idioma do README (o português é o padrão antigo)."""
    return af["padrao_en"] if lang == "en" else af["padrao"]


def _id(af, arquivo):
    """Com mais de um README, o id diz qual deles falhou; sem arquivo, fica o id puro
    (é o que as suítes de `test_readme_counts_check.py` comparam)."""
    return af["id"] if not arquivo else "%s@%s" % (af["id"], os.path.basename(arquivo))


def _confere_nomes(texto, achados, nao_medidas, lang="pt", arquivo=None):
    try:
        reais = _manifest_desligados_nomes()
        with open(os.path.join(ROOT, ".claude-plugin", "marketplace.json"),
                  encoding="utf-8") as f:
            catalogo = {p["name"] for p in json.load(f)["plugins"]}
    except Exception as e:                          # infra quebrada não derruba commit
        nao_medidas.append("desligados-nomes — não medido (%s)" % e)
        return

    for af in NOMES_DESLIGADOS:
        m = re.search(_padrao(af, lang), texto, re.DOTALL)
        if not m:
            achados.append({
                "id": _id(af, arquivo), "onde": af["onde"], "linha": 0,
                "afirmado": None, "real": reais,
                "msg": "a passagem que lista os plugins desligados sumiu do README (ou "
                       "foi reescrita): o padrão não casa mais.",
                "conserto": "os nomes reais são: %s" % ", ".join(reais),
            })
            continue
        afirmados = sorted(n for n in re.findall(r"`([a-z0-9-]+)`", m.group(1))
                           if n in catalogo)
        if afirmados != reais:
            linha = texto[:m.start()].count("\n") + 1
            achados.append({
                "id": _id(af, arquivo), "onde": af["onde"], "linha": linha,
                "afirmado": afirmados, "real": reais,
                "msg": "README lista %s como desligados, o manifest desliga %s"
                       % (", ".join(afirmados) or "(nenhum)", ", ".join(reais)),
                "conserto": "a receita é plugins/bootstrap/config/manifest.json"
                            " (campo enabled)",
            })


def _confere_plugins_citados(texto, achados, arquivo=None):
    """Todo plugin que o README manda instalar, ou lista em tabela, EXISTE?

    POR QUE EXISTE (2026-08-10). O cobrador media CONTAGEM — "22 plugins", "54
    registros" — e por isso não viu o defeito mais caro que o README pode ter:
    mandar instalar um plugin que não existe. `qa-loop`, `project-doc` e `sovai`
    viraram skills do `project-skills` na fusão de 2026-08-09, e o README seguiu
    dizendo `claude plugin install qa-loop@pedro-plugins` — quem seguisse a
    instrução recebia erro. O número continuou certo o tempo todo: eram 22
    plugins mesmo. Contagem certa com nome morto é o pior dos dois mundos.

    Duas fontes no README, as duas conferidas contra o catálogo:
      - `<nome>@pedro-plugins` — o que ele manda INSTALAR;
      - a primeira célula de linha de tabela — o que ele LISTA.
    O sufixo `:<skill>` é recortado: `project-skills:design-md` é skill, e o que
    tem que existir é o plugin antes dos dois-pontos.
    """
    with open(os.path.join(ROOT, ".claude-plugin", "marketplace.json"),
              encoding="utf-8") as f:
        catalogo = {p["name"] for p in json.load(f)["plugins"]}
    vistos = {}
    for m in re.finditer(r"`?([a-z0-9:_-]+)@pedro-plugins`?", texto):
        vistos.setdefault(m.group(1).split(":")[0], texto[:m.start()].count("\n") + 1)
    for m in re.finditer(r"^\| `([a-z0-9:_-]+)`[^|]*\|", texto, re.M):
        vistos.setdefault(m.group(1).split(":")[0], texto[:m.start()].count("\n") + 1)

    for nome, linha in sorted(vistos.items()):
        if nome in catalogo:
            continue
        achados.append({
            "id": _id({"id": "plugin-inexistente"}, arquivo),
            "onde": ".claude-plugin/marketplace.json",
            "linha": linha, "afirmado": nome, "real": sorted(catalogo),
            "msg": "o README cita o plugin `%s`, que NÃO está no catálogo. Quem "
                   "seguir a instrução recebe erro no install." % nome,
            "conserto": "aponte o plugin que absorveu esse nome (a fusão de "
                        "2026-08-09 levou qa-loop, project-doc e sovai para "
                        "project-skills), ou tire a linha.",
        })


def confere():
    """Devolve (achados, nao_medidas). Achado = afirmação divergente ou sumida.

    Confere os DOIS README (inglês e português): o que muda de um para o outro é a
    frase-âncora, nunca o número nem o nome do plugin.
    """
    achados, nao_medidas = [], []
    for lang, caminho in READMES:
        nome = os.path.basename(caminho)
        try:
            with open(caminho, encoding="utf-8") as f:
                texto = f.read()
        except OSError as e:
            nao_medidas.append("%s ilegível (%s)" % (nome, e))
            continue

        _confere_plugins_citados(texto, achados, caminho)
        _confere_numeros(texto, achados, nao_medidas, lang, caminho)
        _confere_nomes(texto, achados, nao_medidas, lang, caminho)
        _confere_tabela_de_hooks(texto, achados, nao_medidas, caminho)

    return achados, nao_medidas


def _confere_numeros(texto, achados, nao_medidas, lang="pt", arquivo=None):
    linhas = texto.splitlines()
    for af in AFIRMACOES:
        try:
            reais = af["real"]()
        except Exception as e:                      # infra quebrada não derruba commit
            nao_medidas.append("%s — não medido (%s)" % (af["id"], e))
            continue

        m = re.search(_padrao(af, lang), texto)
        if not m:
            achados.append({
                "id": _id(af, arquivo), "onde": af["onde"], "linha": 0,
                "afirmado": None, "real": list(reais),
                "msg": "afirmação sumiu do README (ou foi reescrita): o padrão não casa "
                       "mais. Reescreva o padrão em scripts/readme_counts_check.py ou "
                       "devolva o número ao texto.",
                "conserto": af["conserto"],
            })
            continue

        afirmados = tuple(int(g) for g in m.groups())
        if afirmados != tuple(reais):
            linha = texto[:m.start()].count("\n") + 1
            achados.append({
                "id": _id(af, arquivo), "onde": af["onde"], "linha": linha,
                "afirmado": list(afirmados), "real": list(reais),
                "msg": "README afirma %s, o repositório tem %s"
                       % (" + ".join(map(str, afirmados)), " + ".join(map(str, reais))),
                "conserto": af["conserto"],
                "trecho": linhas[linha - 1].strip()[:100],
            })


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)

    achados, nao_medidas = confere()

    if args.json:
        print(json.dumps({"achados": achados, "nao_medidas": nao_medidas},
                         ensure_ascii=False, indent=2))
        return 1 if achados else 0

    for nm in nao_medidas:
        print("⚪ %s" % nm)

    if not achados:
        print("README em dia (%s) — %d afirmação(ões) de contagem conferida(s)."
              % (" + ".join(os.path.basename(c) for _, c in READMES),
                 (len(AFIRMACOES) + len(NOMES_DESLIGADOS)) * len(READMES)
                 - len(nao_medidas)))
        return 0

    print("README DEFASADO — %d afirmação(ões) de contagem divergem do repositório:"
          % len(achados))
    for a in achados:
        arq = a["id"].split("@")[1] if "@" in a["id"] else "README.md"
        alvo = "%s:%d" % (arq, a["linha"]) if a["linha"] else arq
        print("\n  %s (%s)\n    %s" % (alvo, a["onde"], a["msg"]))
        if a.get("trecho"):
            print("    │ %s" % a["trecho"])
        print("    → %s" % a["conserto"])
    return 1


if __name__ == "__main__":
    sys.exit(main())
