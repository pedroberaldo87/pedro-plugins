#!/usr/bin/env python3
"""Teste novo só vale depois de ter falhado: cada um fica vermelho sob a mutação dele.

Defeito (AUD-K74): docs/constraints.md declara como restrição dura que "teste que nasce  (casa-ok: o caminho deste repositório é o assunto do teste)
verde não provou que mede; a mutação que o derruba entra junto com ele". Os testes
novos desta rodada (ALVOS) não traziam a prova: vários só conferem o arquivo real e,
se o detector estivesse quebrado, seguiriam verdes sem medir nada.

A medição não toca no doc aprovado nem na árvore do repositório. Ela copia o que os
testes leem para uma pasta temporária, roda cada teste lá (tem que dar verde), aplica a
mutação que a invariante dele declara, roda de novo (tem que dar vermelho) e desfaz.
A saída crua de cada par verde/vermelho vai para o stdout da suíte, como prova.

Git: a cópia é um repositório próprio cujo único vínculo com o real é
objects/info/alternates (só leitura), para o carimbo resolver commits de verdade e o
`git ls-files` do desacoplamento_check enxergar os docs, sem escrever no .git real.
"""

import os
import shutil
import subprocess
import sys
import tempfile
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# O que os testes de ALVOS leem. Copiado uma vez para a pasta temporária.
COPIA = (
    "docs", "scripts", "plugins", "assets", ".github", ".claude-plugin", "_shared",
    "README.md", "README.pt-BR.md",
    ".claude/CLAUDE.md", ".claude/limites-aceitos.md", ".claude/stop-budget.baseline.json",
)
# O que o desacoplamento_check precisa ver como rastreado na cópia.
RASTREADOS = ("docs", "README.md", "README.pt-BR.md", ".claude/CLAUDE.md")

APAGAR = object()  # mutação que tira o arquivo inteiro

# teste novo -> (arquivo mutado, trecho original, trecho mutante). A mutação é a que a
# invariante do teste declara; o trecho original tem que existir, senão a mutação seria
# um no-op e o vermelho não provaria nada.
MUTACOES = {
    # a receita antiga imprime <raiz>/.claude/docs/fluxos, não a casa da doc  # casa-ok: teste deste repositório; o caminho é o dado do caso
    "test_archify_doc_viva_nasce_na_casa_versionada": (
        "plugins/archify/skills/archify/SKILL.md",
        '`. "<pasta desta skill>/lib-casa-da-doc.sh" && casa_da_doc '
        '"$(git rev-parse --show-toplevel)" fluxos`',
        '`resolve-dir.sh "$PWD" docs/fluxos`'),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    # parágrafo corrido de 8 linhas numa seção re-projetada
    "test_architecture_secoes_reprojetadas_sem_paragrafo_corrido": (
        "docs/architecture.md", "## 1. Visão geral\n",  # casa-ok: teste deste repositório; o caminho é o dado do caso
        "## 1. Visão geral\n\n" + "frase corrida.\n" * 8 + "\n"),
    # carimbo de volta no commit apagado na reescrita do histórico
    "test_carimbo_de_revisao_aponta_commit_vivo": (
        "docs/constituicao.md", "generated-commit: abc1ef3e",  # casa-ok: teste deste repositório; o caminho é o dado do caso
        "generated-commit: 47e05c1718f1efec75015dbeb052b61175d91af4"),
    # número do retrato cravado de volta na A5a
    "test_data_stores_retrato_do_fim_de_turno": (
        "docs/data-stores.md",  # casa-ok: teste deste repositório; o caminho é o dado do caso
        "### A5a · `.claude/stop-budget.baseline.json` — o retrato do CUSTO do fim de turno\n",
        "### A5a · `.claude/stop-budget.baseline.json` — o retrato do CUSTO do fim de turno\n"
        "\nO retrato tem **908 bytes**.\n"),
    # capítulo 25 de runtime.md sem o fluxo-<slug>.html dele
    "test_diagramas_acompanham_a_doc": (
        "docs/fluxos/fluxo-trava-pr-externo.html", None, APAGAR),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    # a variável que a tabela B cita deixa de receber o campo no hook
    "test_doc_guard_linhas_da_tabela_b1": (
        "plugins/guardrails/hooks/scope-cop.sh",
        'SCOPE_SID="$(hj_campo "$INPUT" session_id)"',
        'OUTRO_SID="$(hj_campo "$INPUT" session_id)"'),
    # contagem sem o comando ao lado num doc re-projetado
    "test_docs_reprojetados_sem_contagem_cravada": (
        "docs/runtime.md", "## 12 · Guardrails: o que acontece a cada Edit/Write\n",  # casa-ok: teste deste repositório; o caminho é o dado do caso
        "## 12 · Guardrails: o que acontece a cada Edit/Write\n\nHoje são 14 plugins.\n"),
    # o bloco do _shared/ volta a ser linha corrida de mais de 700 caracteres
    "test_docs_reprojetados_sem_paragrafo_corrido": (
        "README.md", "Code that is truly common lives in `_shared/`",
        "Code that is truly common lives in `_shared/`" + " palavra" * 120),
    # o índice volta a cravar o número ao lado do comando
    "test_indice_sem_contagem_de_fluxos": (
        ".claude/CLAUDE.md", "## Diagramas (archify)\n",
        "## Diagramas (archify)\n\n`grep -c '^## ' docs/runtime.md` devolve 26.\n"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    # o registro da violação perde a seção
    "test_midia_violacao_da_restricao_registrada": (
        ".claude/limites-aceitos.md", "## Geração de mídia sem perguntar provedor e teto",
        "## Geração de mídia"),
    # o pedido de estrela some do topo
    "test_pagina_de_apresentacao": (
        "README.md", "a star on this repository", "a star"),
    # o laço de tokens deixa de trocar a barra invertida
    "test_patterns_pontos_da_barra_invertida": (
        "plugins/project-skills/hooks/pretooluse-doc-guard.sh",
        "cand=${tok//\\\\//}", "cand=$tok"),
    # actions/checkout volta para a versão de antes do PR #35
    "test_portability_actions_nas_versoes_mergeadas": (
        ".github/workflows/portability.yml", "# v7.0.1", "# v4.4.0"),
    # contagem antiga recolocada no README
    "test_readme_contagem_unica": (
        "README.md", "Code that is truly common lives in",
        "It ships 25 independent plugins.\n\nCode that is truly common lives in"),
    # o capítulo do guardrails volta a cravar quantos hooks registra
    "test_runtime_guardrails_contagem_de_hooks": (
        "docs/runtime.md", "## 12 · Guardrails: o que acontece a cada Edit/Write\n",  # casa-ok: teste deste repositório; o caminho é o dado do caso
        "## 12 · Guardrails: o que acontece a cada Edit/Write\n\nRegistra 5 hooks.\n"),
}

# Mutações a mais, para item cobrado pela invariante que a mutação principal do teste
# não exercita. AUD-C89: a vitrine (um <img> a menos, ou o alt tirado) não tinha mutação.
MUTACOES_EXTRAS = (
    # o card do branches perde o src: a vitrine fica com cinco prints
    ("test_pagina_de_apresentacao", (
        "README.md", '<img src="docs/screenshots/branches.png"', "<img")),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    # o print do slides perde o alt
    ("test_pagina_de_apresentacao", (
        "README.md", ' alt="A slide from a deck', ' data-x="A slide from a deck')),
    # o `vistoria` perde a glosa no README.md
    ("test_pagina_de_apresentacao", (
        "README.md", "`vistoria` (*inspection*)", "`vistoria`")),
    # a navegação perde o link #start-here (AUD-C91)
    ("test_pagina_de_apresentacao", (
        "README.md", "[Start here](#start-here) · ", "")),
    # uma entrada do Start here perde o 'claude plugin install' (AUD-C91)
    ("test_pagina_de_apresentacao", (
        "README.md", "$ claude plugin install visual@", "$ claude plugin enable visual@")),
    # o selo de estrelas do topo perde o estilo for-the-badge (AUD-C92)
    ("test_pagina_de_apresentacao", (
        "README.md", "?style=for-the-badge&logo=github", "?logo=github")),
)

# AUD-C96: os dois testes de re-projeção também mordem em durability.md e no índice.
_DUR = "## 1 · O mecanismo: git + o remote no GitHub. Só isso.\n"
_IDX = "## Diagramas (archify)\n"
MUTACOES_EXTRAS += (
    ("test_docs_reprojetados_sem_paragrafo_corrido", (
        "docs/durability.md", _DUR, _DUR + "\n" + "frase corrida." * 60 + "\n")),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("test_docs_reprojetados_sem_paragrafo_corrido", (
        ".claude/CLAUDE.md", _IDX, _IDX + "\n" + "frase corrida." * 60 + "\n")),
    ("test_docs_reprojetados_sem_contagem_cravada", (
        "docs/durability.md", _DUR, _DUR + "\nHoje são 14 plugins.\n")),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("test_docs_reprojetados_sem_contagem_cravada", (
        ".claude/CLAUDE.md", _IDX, _IDX + "\nHoje são 14 plugins.\n")),
)


# AUD-C97: o carimbo morde nos dois docs autorais (sha apagado no jq-pontos) e com
# sha que não resolve para commit nenhum (na constituição).
MUTACOES_EXTRAS += (
    ("test_carimbo_de_revisao_aponta_commit_vivo", (
        "docs/jq-pontos-de-decisao.md", "generated-commit: d73095a9",  # casa-ok: teste deste repositório; o caminho é o dado do caso
        "generated-commit: 47e05c1718f1efec75015dbeb052b61175d91af4")),
    ("test_carimbo_de_revisao_aponta_commit_vivo", (
        "docs/constituicao.md", "generated-commit: abc1ef3e",  # casa-ok: teste deste repositório; o caminho é o dado do caso
        "generated-commit: deadbeefdeadbeefdeadbeefdeadbeefdeadbeef")),
)

def _tabela_esvaziada(rel, cabecalho):
    """Mutação que tira todas as linhas da tabela faz / não faz e deixa só o cabeçalho
    (AUD-C94). As linhas são lidas do README, para a mutação não quebrar a cada edição
    de texto da tabela; tabela já vazia dá trecho == mutante, e o laço acusa o verde."""
    with open(os.path.join(RAIZ, rel), encoding="utf-8") as f:
        texto = f.read()
    inicio = texto.index(cabecalho + "\n|:---|:---|\n")
    fim = texto.index("\n\n", inicio)
    return rel, texto[inicio:fim + 1], cabecalho + "\n|:---|:---|\n"


MUTACOES_EXTRAS += (
    ("test_pagina_de_apresentacao", _tabela_esvaziada(
        "README.md", "| pedro-plugins does | pedro-plugins does not |")),
    ("test_pagina_de_apresentacao", _tabela_esvaziada(
        "README.pt-BR.md", "| O pedro-plugins faz | O pedro-plugins não faz |")),
)


def prepara(tmp):
    for rel in COPIA:
        orig, dest = os.path.join(RAIZ, rel), os.path.join(tmp, rel)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        if os.path.isdir(orig):
            shutil.copytree(orig, dest, symlinks=True)
        else:
            shutil.copy2(orig, dest)
    git = lambda *a: subprocess.run(["git", "-C", tmp] + list(a), check=True,  # noqa: E731
                                    capture_output=True, start_new_session=True,
                                    stdin=subprocess.DEVNULL)
    git("init", "-q")
    objetos = subprocess.run(["git", "-C", RAIZ, "rev-parse", "--git-path", "objects"],
                             capture_output=True, text=True, check=True,
                             start_new_session=True, stdin=subprocess.DEVNULL).stdout.strip()
    # newline="\n": no Windows o modo texto grava CRLF, e o git lê o "\r" como parte do
    # caminho — o alternates não resolve e todo carimbo vira "não resolve para commit".
    with open(os.path.join(tmp, ".git", "objects", "info", "alternates"), "w",
              newline="\n") as f:
        f.write(os.path.join(RAIZ, objetos) + "\n")
    git("add", "-f", "--", *RASTREADOS)


def roda(tmp, teste):
    r = subprocess.run([sys.executable, os.path.join(tmp, "scripts", teste + ".py")],
                       cwd=tmp, capture_output=True, text=True, timeout=300,
                       stdin=subprocess.DEVNULL, start_new_session=True)
    linhas = (r.stdout + r.stderr).strip().splitlines()
    # a prova crua do vermelho é a primeira asserção que caiu, não o "FAILED" genérico
    motivo = [ln for ln in linhas if ln.startswith(("AssertionError", "FALHA"))]
    return r.returncode, (motivo or linhas or [""])[0 if motivo else -1][:200]


def mede(tmp, teste, mutacao):
    """(rc_verde, ultima_verde, rc_mutado, ultima_mutado). Desfaz a mutação sempre."""
    rel, antes, depois = mutacao
    caminho = os.path.join(tmp, rel)
    rc_v, ult_v = roda(tmp, teste)
    with open(caminho, encoding="utf-8") as f:
        original = f.read()
    if depois is not APAGAR and antes not in original:
        raise AssertionError("%s: trecho da mutação sumiu de %s: %r" % (teste, rel, antes))
    try:
        if depois is APAGAR:
            os.remove(caminho)
        else:
            with open(caminho, "w", encoding="utf-8") as f:
                f.write(original.replace(antes, depois, 1))
        rc_m, ult_m = roda(tmp, teste)
    finally:
        with open(caminho, "w", encoding="utf-8") as f:
            f.write(original)
    return rc_v, ult_v, rc_m, ult_m


ALVOS = (
    "test_archify_doc_viva_nasce_na_casa_versionada",
    "test_architecture_secoes_reprojetadas_sem_paragrafo_corrido",
    "test_carimbo_de_revisao_aponta_commit_vivo",
    "test_data_stores_retrato_do_fim_de_turno",
    "test_diagramas_acompanham_a_doc",
    "test_doc_guard_linhas_da_tabela_b1",
    "test_docs_reprojetados_sem_contagem_cravada",
    "test_docs_reprojetados_sem_paragrafo_corrido",
    "test_indice_sem_contagem_de_fluxos",
    "test_midia_violacao_da_restricao_registrada",
    "test_pagina_de_apresentacao",
    "test_patterns_pontos_da_barra_invertida",
    "test_portability_actions_nas_versoes_mergeadas",
    "test_readme_contagem_unica",
    "test_runtime_guardrails_contagem_de_hooks",
)


class TesteNovoSoValeDepoisDeTerFalhado(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp()
        prepara(cls.tmp)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def test_todo_teste_novo_tem_a_mutacao_que_o_derruba(self):
        self.assertEqual([t for t in ALVOS if t not in MUTACOES], [],
                         "teste novo sem mutação declarada")

    def test_todo_teste_novo_e_verde_na_copia_e_vermelho_sob_a_mutacao(self):
        for teste in ALVOS:
            if teste not in MUTACOES:
                continue
            with self.subTest(teste=teste):
                rc_v, ult_v, rc_m, ult_m = mede(self.tmp, teste, MUTACOES[teste])
                print("%s\n  verde    rc=%d  %s\n  mutado   rc=%d  %s"
                      % (teste, rc_v, ult_v, rc_m, ult_m))
                self.assertEqual(rc_v, 0, "%s não é verde na cópia: %s" % (teste, ult_v))
                self.assertNotEqual(rc_m, 0, "%s nasceu verde: a mutação %r não o derruba"
                                    % (teste, MUTACOES[teste][:2]))

    def test_vitrine_da_pagina_de_apresentacao_fica_vermelha_sem_um_print_ou_sem_o_alt(self):
        trechos = [m[1] for t, m in MUTACOES_EXTRAS if t == "test_pagina_de_apresentacao"]
        self.assertTrue(any(x.startswith("<img src=") for x in trechos),
                        "sem mutação que tira um <img> da vitrine")
        self.assertTrue(any(x.lstrip().startswith("alt=") for x in trechos),
                        "sem mutação que tira o alt de um print da vitrine")
        self.assertIn("`vistoria` (*inspection*)", trechos,
                      "sem mutação que tira a glosa de `vistoria`")
        for teste, mutacao in MUTACOES_EXTRAS:
            with self.subTest(teste=teste, trecho=mutacao[1]):
                rc_v, ult_v, rc_m, ult_m = mede(self.tmp, teste, mutacao)
                print("%s [extra]\n  verde    rc=%d  %s\n  mutado   rc=%d  %s"
                      % (teste, rc_v, ult_v, rc_m, ult_m))
                self.assertEqual(rc_v, 0, "%s não é verde na cópia: %s" % (teste, ult_v))
                self.assertNotEqual(rc_m, 0, "%s nasceu verde: a mutação %r não o derruba"
                                    % (teste, mutacao[:2]))

    def test_start_here_fica_vermelho_sem_o_link_da_navegacao_ou_sem_o_install(self):
        # AUD-C91: o item P4-start-here (link #start-here na navegação e o
        # 'claude plugin install' de cada entrada) não tinha mutação declarada.
        trechos = [m[1] for t, m in MUTACOES_EXTRAS if t == "test_pagina_de_apresentacao"]
        self.assertTrue(any("(#start-here)" in x for x in trechos),
                        "sem mutação que tira o link #start-here da navegação")
        self.assertTrue(any("claude plugin install " in x for x in trechos),
                        "sem mutação que tira um 'claude plugin install' do Start here")

    def test_topo_fica_vermelho_sem_o_for_the_badge_ou_sem_o_pedido_de_estrela(self):
        # AUD-C92: o item P5-estrela-topo (selo no estilo for-the-badge e pedido de
        # estrela no topo) só tinha a mutação da estrela; o estilo do selo não tinha.
        trechos = [m[1] for t, m in MUTACOES_EXTRAS if t == "test_pagina_de_apresentacao"]
        trechos.append(MUTACOES["test_pagina_de_apresentacao"][1])
        self.assertTrue(any("style=for-the-badge" in x for x in trechos),
                        "sem mutação que tira o style=for-the-badge do selo do topo")
        self.assertIn("a star on this repository", trechos,
                      "sem mutação que tira o pedido de estrela do topo")

    def test_carimbo_fica_vermelho_com_sha_apagado_ou_inexistente_nos_dois_docs(self):
        # AUD-C97: o item P11-carimbo-lei só tinha a mutação do sha apagado na
        # constituição; o jq-pontos e o sha que não resolve não tinham.
        muts = [m for t, m in MUTACOES_EXTRAS if t == "test_carimbo_de_revisao_aponta_commit_vivo"]
        muts.append(MUTACOES["test_carimbo_de_revisao_aponta_commit_vivo"])
        apagado = "47e05c1718f1efec75015dbeb052b61175d91af4"
        for doc in ("docs/constituicao.md", "docs/jq-pontos-de-decisao.md"):  # casa-ok: teste deste repositório; o caminho é o dado do caso
            with self.subTest(doc=doc):
                self.assertTrue(any(m[0] == doc and apagado in m[2] for m in muts),
                                "sem mutação de sha apagado em %s" % doc)
        self.assertTrue(any(m[2].startswith("generated-commit: ") and apagado not in m[2]
                            for m in muts), "sem mutação de sha inexistente")

    def test_tabela_faz_nao_faz_esvaziada_fica_vermelha_nas_duas_linguas(self):
        # AUD-C94: o item P7-does-doesnot (a tabela faz / não faz com pelo menos uma
        # linha) não tinha mutação declarada. Uma por língua: o README perde todas as
        # linhas da tabela e fica só o cabeçalho.
        extras = {m[0]: m for t, m in MUTACOES_EXTRAS if t == "test_pagina_de_apresentacao"
                  and m[1].count("\n|") >= 2 and m[2].count("\n|") == 1}
        self.assertEqual(sorted(extras), ["README.md", "README.pt-BR.md"],
                         "sem mutação que esvazia a tabela faz / não faz em cada língua")
        for rel, mutacao in sorted(extras.items()):
            with self.subTest(arquivo=rel):
                rc_v, ult_v, rc_m, ult_m = mede(self.tmp, "test_pagina_de_apresentacao", mutacao)
                print("tabela esvaziada em %s\n  verde    rc=%d  %s\n  mutado   rc=%d  %s"
                      % (rel, rc_v, ult_v, rc_m, ult_m))
                self.assertEqual(rc_v, 0, ult_v)
                self.assertNotEqual(rc_m, 0, "tabela vazia em %s não derruba o teste" % rel)
                self.assertIn("tabela-faz-nao-faz@", ult_m)

    def test_reprojecao_fica_vermelha_em_durability_e_no_indice(self):
        # AUD-C96: as mutações dos testes de re-projeção só mexiam em runtime.md e no
        # README; durability.md e o índice .claude/CLAUDE.md não tinham mutação nenhuma,
        # e um parágrafo denso ou um número solto ali passava sem ninguém ver.
        for teste in ("test_docs_reprojetados_sem_paragrafo_corrido",
                      "test_docs_reprojetados_sem_contagem_cravada"):
            arquivos = {m[0] for t, m in MUTACOES_EXTRAS if t == teste}
            for rel in ("docs/durability.md", ".claude/CLAUDE.md"):  # casa-ok: teste deste repositório; o caminho é o dado do caso
                with self.subTest(teste=teste, arquivo=rel):
                    self.assertIn(rel, arquivos, "%s sem mutação em %s" % (teste, rel))
                    mutacao = [m for t, m in MUTACOES_EXTRAS if t == teste and m[0] == rel][0]
                    rc_v, ult_v, rc_m, ult_m = mede(self.tmp, teste, mutacao)
                    print("%s [%s]\n  verde    rc=%d  %s\n  mutado   rc=%d  %s"
                          % (teste, rel, rc_v, ult_v, rc_m, ult_m))
                    self.assertEqual(rc_v, 0, ult_v)
                    self.assertNotEqual(rc_m, 0, "%s não cai com a mutação em %s" % (teste, rel))

    def test_mutacao_que_nao_derruba_e_acusada(self):
        # Sanidade do medidor: trocar um trecho por ele mesmo deixa o teste verde, e a
        # medição tem que enxergar esse verde (senão aprovaria qualquer mutação).
        rc_v, _, rc_m, _ = mede(self.tmp, "test_indice_sem_contagem_de_fluxos",
                                (".claude/CLAUDE.md", "Diagramas", "Diagramas"))
        self.assertEqual((rc_v, rc_m), (0, 0))


if __name__ == "__main__":
    unittest.main()
