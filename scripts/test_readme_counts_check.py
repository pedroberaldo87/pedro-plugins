#!/usr/bin/env python3
"""test_readme_counts_check.py — o cobrador tem que pegar NOME errado, não só número.

O README já dizia "3 desligados" (número certo) listando dois nomes errados: quem
instala liga o plugin errado e o gate passava, porque só conferia contagem.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import readme_counts_check as rcc  # noqa: E402

REAIS = rcc._manifest_desligados_nomes()
NOMES = ", ".join("`%s`" % n for n in REAIS)

MOLDE = """Resultado esperado numa máquina zerada: **9 plugins ligados + 9 desligados de fábrica**
(%s), mais os marketplaces de terceiros do manifest.

Nove vêm **desligados de fábrica** na receita do `bootstrap` e você liga se quiser:
%s.
Ligar: `claude plugin enable <nome>@pedro-plugins`.
"""


def _achados_de(texto):
    achados, nao_medidas = [], []
    rcc._confere_nomes(texto, achados, nao_medidas)
    assert not nao_medidas, nao_medidas
    return achados


def test_nome_desligado_errado_reprova():
    errado = MOLDE % ("`intent-guard`", "`intent-guard`")
    ids = {a["id"] for a in _achados_de(errado)}
    assert ids == {"desligados-nomes-setup", "desligados-nomes-plugins"}, ids


def test_nome_desligado_certo_passa():
    assert _achados_de(MOLDE % (NOMES, NOMES)) == []


def test_passagem_sumida_reprova():
    assert len(_achados_de("README sem a passagem nenhuma.")) == 2


def test_readme_do_repo_esta_em_dia():
    with open(rcc.README, encoding="utf-8") as f:
        assert _achados_de(f.read()) == []


# ── a frase das skills: quantas skills, e quantos plugins trazem uma só ───────
#
# Entrou porque o README passou verde afirmando "20 trazem uma só" com 18 plugins
# de uma skill — a frase se contradizia sozinha (20+2+3+11 dá 36, não as 34 que
# ela mesma afirma) e nenhuma afirmação do gate media skill.

def _numeros_de(texto):
    achados, nao_medidas = [], []
    rcc._confere_numeros(texto, achados, nao_medidas)
    assert not nao_medidas, nao_medidas
    return achados


def _readme():
    with open(rcc.README, encoding="utf-8") as f:
        return f.read()


def test_quantidade_de_skills_errada_reprova():
    reais = rcc._skills()
    certo = "Os %d plugins somam **%d skills** — %d trazem uma só" % reais
    errado = certo.replace("— %d " % reais[2], "— %d " % (reais[2] + 2))
    ids = {a["id"] for a in _numeros_de(_readme().replace(certo, errado))}
    assert "skills" in ids, ids


def test_frase_das_skills_sumida_reprova():
    ids = {a["id"] for a in _numeros_de("README sem a frase nenhuma.")}
    assert "skills" in ids, ids


def test_numeros_do_readme_do_repo_batem():
    assert _numeros_de(_readme()) == []


# ── o README em inglês: os mesmos números e nomes, com as frases no idioma dele ──
#
# O README.md é o principal (inglês) e o README.pt-BR.md a tradução. O cobrador confere
# os dois; este bloco trava que o inglês não vire a ponta solta que ninguém mede.

def _readme_en():
    with open(rcc.README_EN, encoding="utf-8") as f:
        return f.read()


def _numeros_en(texto):
    achados, nao_medidas = [], []
    rcc._confere_numeros(texto, achados, nao_medidas, "en")
    assert not nao_medidas, nao_medidas
    return achados


def _nomes_en(texto):
    achados, nao_medidas = [], []
    rcc._confere_nomes(texto, achados, nao_medidas, "en")
    assert not nao_medidas, nao_medidas
    return achados


def test_numeros_do_readme_em_ingles_batem():
    assert _numeros_en(_readme_en()) == []


def test_nomes_desligados_do_readme_em_ingles_batem():
    assert _nomes_en(_readme_en()) == []


def test_quantidade_de_skills_errada_no_ingles_reprova():
    reais = rcc._skills()
    certo = "The %d plugins add up to **%d skills** — %d ship exactly one" % reais
    errado = certo.replace("— %d " % reais[2], "— %d " % (reais[2] + 2))
    texto = _readme_en()
    assert certo in texto, "a frase das skills mudou no README.md"
    ids = {a["id"] for a in _numeros_en(texto.replace(certo, errado))}
    assert "skills" in ids, ids


def test_frase_sumida_no_ingles_reprova():
    ids = {a["id"] for a in _numeros_en("README with no claims at all.")}
    assert ids == {af["id"] for af in rcc.AFIRMACOES}, ids


def test_nome_desligado_errado_no_ingles_reprova():
    molde = ("Expected result: **9 plugins enabled + 9 disabled by default**\n(%s), plus the rest.\n\n"
             "Nine ship **disabled by default** in the `bootstrap` recipe and you enable them:\n%s.\n"
             "Enable: `claude plugin enable <name>@pedro-plugins`.\n")
    ids = {a["id"] for a in _nomes_en(molde % ("`intent-guard`", "`intent-guard`"))}
    assert ids == {"desligados-nomes-setup", "desligados-nomes-plugins"}, ids
    assert _nomes_en(molde % (NOMES, NOMES)) == []


def test_plugin_inexistente_no_ingles_reprova():
    achados = []
    rcc._confere_plugins_citados("Run `claude plugin install qa-loop@pedro-plugins`.", achados)
    assert [a["afirmado"] for a in achados] == ["qa-loop"], achados


def test_os_dois_readme_existem_e_o_cobrador_os_le():
    assert os.path.basename(rcc.README_EN) == "README.md"
    assert os.path.basename(rcc.README) == "README.pt-BR.md"
    achados, nao_medidas = rcc.confere()
    assert achados == [] and nao_medidas == [], (achados, nao_medidas)


# ── a linha de rede do "não faz" tem que nomear quem fala com a rede no arranque ──
#
# O README dizia que nada sai da máquina por conta própria além de `sec` e `vision`,
# enquanto o hook de SessionStart do `bootstrap` roda `git fetch` (e `pull`/`push`
# no clone-fonte) sozinho. Quem instala lia uma promessa falsa na página pública.
# A régua deriva do repositório: todo plugin cujo script de SessionStart chama
# `git fetch|pull|push` tem que aparecer, entre crases, na linha de rede dos dois README.

import json as _json  # noqa: E402
import re as _re  # noqa: E402

_GIT_REDE = _re.compile(r"^[^#]*\bgit\b[^#\n]*\b(fetch|pull|push)\b", _re.M)
_LINHA_REDE = {
    rcc.README_EN: "anywhere on its own",
    rcc.README: "para lugar nenhum por conta própria",
}


def _plugins_que_falam_com_a_rede_no_arranque():
    raiz = os.path.join(rcc.ROOT, "plugins")
    achados = set()
    for nome in sorted(os.listdir(raiz)):
        hj = os.path.join(raiz, nome, "hooks", "hooks.json")
        if not os.path.isfile(hj):
            continue
        with open(hj, encoding="utf-8") as f:
            grupos = _json.load(f).get("hooks", {}).get("SessionStart", [])
        for g in grupos:
            for h in g.get("hooks", []):
                for script in _re.findall(r"hooks/([\w.-]+\.sh)", h.get("command", "")):
                    caminho = os.path.join(raiz, nome, "hooks", script)
                    if not os.path.isfile(caminho):
                        continue
                    with open(caminho, encoding="utf-8") as f:
                        if _GIT_REDE.search(f.read()):
                            achados.add(nome)
    return achados


def test_linha_de_rede_do_readme_nomeia_quem_fala_com_a_rede_sozinho():
    quem = _plugins_que_falam_com_a_rede_no_arranque()
    assert "bootstrap" in quem, quem  # o detector enxerga o caso que motivou o teste
    for readme, ancora in _LINHA_REDE.items():
        with open(readme, encoding="utf-8") as f:
            linhas = [l for l in f if ancora in l]
        assert len(linhas) == 1, (readme, ancora, linhas)
        faltam = sorted(n for n in quem if "`%s`" % n not in linhas[0])
        assert not faltam, (os.path.basename(readme), faltam)


# ── o resultado do /bootstrap:setup não crava o par ligados + desligados ──
#
# O README dizia "**25 plugins enabled + 1 disabled by default**": número solto que
# envelhece a cada plugin novo. A frase fica sem dígito e traz ao lado o comando que
# produz o par a partir do manifest do bootstrap; o comando publicado tem que rodar e
# imprimir o par real.

import subprocess as _sp  # noqa: E402

_ANCORA_SETUP = {
    rcc.README_EN: "Expected result on a blank machine:",
    rcc.README: "Resultado esperado numa máquina zerada:",
}


def test_resultado_do_setup_sem_contagem_cravada_e_com_o_comando_que_a_produz():
    ligados, desligados = rcc._manifest_liga_desliga()
    for readme, ancora in _ANCORA_SETUP.items():
        with open(readme, encoding="utf-8") as f:
            texto = f.read()
        i = texto.find(ancora)
        assert i >= 0, (readme, ancora)
        frase = texto[i:texto.find("**", texto.find("**", i) + 2) + 2]
        assert not _re.search(r"\d", frase), (os.path.basename(readme), frase)
        bloco = texto[i:texto.find("\n\n", i)]
        cmd = _re.search(r'`(python3 -c "[^`]*manifest\.json[^`]*")`', bloco)
        assert cmd, (os.path.basename(readme), bloco)
        saida = _sp.run(cmd.group(1), shell=True, cwd=rcc.ROOT, capture_output=True,
                        text=True, start_new_session=True)
        assert saida.returncode == 0, saida.stderr
        assert saida.stdout.split() == [str(ligados), "+", str(desligados)], saida.stdout


# ── a linha de rede também nomeia quem baixa ou carrega da rede ao ser usado ──
#
# Além do arranque, dois plugins falam com a rede quando você os usa: o `fallow`
# roda `npx --yes fallow@<versão>` (baixa do registro do npm) e o deck do `slides`
# carrega ícone e fonte de CDN ao abrir. A lista é enumerada, cada entrada com a
# prova no código: se a prova sumir do código, o plugin deixa de ser exigido.

_REDE_NO_USO = {
    "fallow": ("plugins/fallow/lib/fallow_cmd.py", r'\["npx"'),
    "slides": ("plugins/slides/skills/slides/assets/template.html", r'href="https://'),
}


def _plugins_que_falam_com_a_rede_no_uso():
    achados = set()
    for nome, (rel, padrao) in _REDE_NO_USO.items():
        caminho = os.path.join(rcc.ROOT, rel)
        if os.path.isfile(caminho):
            with open(caminho, encoding="utf-8") as f:
                if _re.search(padrao, f.read()):
                    achados.add(nome)
    return achados


def test_linha_de_rede_do_readme_nomeia_quem_baixa_ou_carrega_da_rede_ao_ser_usado():
    quem = _plugins_que_falam_com_a_rede_no_uso()
    assert quem == {"fallow", "slides"}, quem  # a prova ainda está no código
    for readme, ancora in _LINHA_REDE.items():
        with open(readme, encoding="utf-8") as f:
            linhas = [l for l in f if ancora in l]
        assert len(linhas) == 1, (readme, ancora, linhas)
        faltam = sorted(n for n in quem if "`%s`" % n not in linhas[0])
        assert not faltam, (os.path.basename(readme), faltam)


# ── a frase do vendoring: quantas cópias e em quantas pastas ──────────────────
#
# Entrou porque o README afirmava "116 cópias em 46 pastas" com o mapa do
# sync-shared.sh em 118 cópias e 47 pastas: o archify ganhou uma cópia vendorada
# e nenhuma afirmação do gate media vendoring.

def test_copias_do_vendoring_no_readme_batem_com_o_mapa_do_sync_shared():
    copias, pastas = rcc._vendoring()
    for lang, readme in rcc.READMES:
        with open(readme, encoding="utf-8") as f:
            texto = f.read()
        achados, nao = [], []
        rcc._confere_numeros(texto, achados, nao, lang)
        assert not nao, nao
        assert "vendoring" not in {a["id"] for a in achados}, (lang, achados)
        frase = ("%d copies in %d destination folders" if lang == "en"
                 else "%d cópias em %d pastas de destino") % (copias, pastas)
        errada = frase.replace(str(copias), str(copias - 2), 1)
        assert frase in texto, (lang, frase)
        achados = []
        rcc._confere_numeros(texto.replace(frase, errada), achados, nao, lang)
        assert "vendoring" in {a["id"] for a in achados}, (lang, achados)


if __name__ == "__main__":
    for nome, fn in sorted(globals().items()):
        if nome.startswith("test_"):
            fn()
            print("ok %s" % nome)
    print("todos verdes")
