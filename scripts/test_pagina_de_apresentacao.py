#!/usr/bin/env python3
"""test_pagina_de_apresentacao.py — a vitrine do README não some calada.

Os dois README viraram página de apresentação (capa, selos, navegação, pedido de
estrela, "Start here" com três portas de entrada, vitrine de seis imagens, tabela do
que o marketplace faz e não faz) e a descrição do catálogo passou para o inglês. Nada
disso tinha cobrador: um corte de edição tirava a capa, uma imagem renomeada deixava
buraco na vitrine, e o gate seguia verde. Cada item abaixo é conferido nas duas
línguas, e cada um tem a sua mutação negativa — tirar o item deixa o teste vermelho.

A glosa (*the garbage collector* etc.) só vale no README.md: os nomes `lixeiro`,
`vistoria` e `pr-externo` já são português, quem lê o README.pt-BR.md não precisa dela.
No README.pt-BR.md a regra é a espelhada: o nome aparece, e a primeira menção NÃO
leva a glosa inglesa ' (*'.
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
README = {"en": os.path.join(ROOT, "README.md"), "pt": os.path.join(ROOT, "README.pt-BR.md")}

SECAO = {
    "start": {"en": "## Start here", "pt": "## Por onde começar"},
    "vitrine": {"en": "## Showcase", "pt": "## Vitrine"},
}
TABELA = {
    "en": "| pedro-plugins does | pedro-plugins does not |",
    "pt": "| O pedro-plugins faz | O pedro-plugins não faz |",
}
NAV = {"en": ("#start-here", "#showcase"), "pt": ("#por-onde-começar", "#vitrine")}
ESTRELA = {"en": "a star on this repository", "pt": "uma estrela no repositório"}
GLOSADOS = ("lixeiro", "vistoria", "pr-externo")
VITRINE = {"visual-plan", "archify", "slides", "andamento", "sec", "branches"}
PRINT_DE = {"visual": "visual-plan", "archify": "archify", "slides": "slides"}
PALAVRAS_PT = (" de ", " para ", " com ", " e ", " do ", " da ")


# 'Sem número na arte' não se mede por script: conferido a olho em 2026-12-05, abrindo
# assets/cover.jpg (1600x800). Amostra: todo texto visível na arte, transcrito.
CONFERIDO_A_OLHO = {
    "item": "P6-capa: sem número na arte",
    "como": "a olho",
    "amostra": ("pedro-plugins", "Plugins for Claude Code", "plan", "review",
                "ship", "inspect", "APPROVED"),
}


def defeitos_da_capa(caminho):
    """O que se mede da capa sem gerar mídia: existe e é JPEG inteiro com dimensão."""
    if not os.path.isfile(caminho):
        return ["capa-ausente"]
    with open(caminho, "rb") as f:
        bruto = f.read()
    falta = []
    if not bruto.startswith(b"\xff\xd8\xff"):
        falta.append("capa-nao-e-jpeg")
    if not bruto.rstrip(b"\x00").endswith(b"\xff\xd9"):
        falta.append("capa-jpeg-sem-fim")
    sof = re.search(rb"\xff[\xc0-\xc3\xc5-\xc7\xc9-\xcb\xcd-\xcf]..\x08(..)(..)", bruto, re.S)
    if not sof or 0 in (int.from_bytes(sof.group(1), "big"), int.from_bytes(sof.group(2), "big")):
        falta.append("capa-jpeg-sem-dimensao")
    return falta


def _secao(texto, titulo):
    i = texto.find("\n" + titulo + "\n")
    if i < 0:
        return None
    resto = texto[i + len(titulo) + 2:]
    fim = resto.find("\n## ")
    return resto if fim < 0 else resto[:fim]


def _catalogo():
    with open(os.path.join(ROOT, ".claude-plugin", "marketplace.json"), encoding="utf-8") as f:
        return {p["name"] for p in json.load(f)["plugins"]}


def defeitos(textos, descricao):
    """Ids dos itens da página de apresentação que faltam. Vazio = página inteira."""
    falta = []
    if re.search(r"\d", descricao) or not descricao.isascii() \
            or any(p in " %s " % descricao for p in PALAVRAS_PT):
        falta.append("descricao-catalogo-em-ingles-sem-digito")
    for lang, texto in textos.items():
        topo = texto.split("\n## ", 1)[0]
        if "](assets/cover.jpg)" not in topo or not os.path.isfile(os.path.join(ROOT, "assets", "cover.jpg")):
            falta.append("capa@" + lang)
        if "img.shields.io/github/actions/workflow/status/" not in topo:
            falta.append("selos@" + lang)
        nav = re.search(r"^\[[^\]]+\]\(#[^)]+\)( · \[[^\]]+\]\(#[^)]+\)){2,}\s*$", topo, re.M)
        if not nav or not all("](%s)" % a in nav.group(0) for a in NAV[lang]):
            falta.append("navegacao@" + lang)
        if ESTRELA[lang] not in topo:
            falta.append("pedido-de-estrela@" + lang)
        bloco = topo.lstrip().split("</div>", 1)[0] if topo.lstrip().startswith('<div align="center">') else ""
        if not all(x in bloco for x in ("# pedro-plugins", "img.shields.io/github/actions/workflow/status/", "](%s)" % NAV[lang][0], ESTRELA[lang])):
            falta.append("topo-centralizado@" + lang)
        if not re.search(r"^### \S", bloco, re.M):
            falta.append("frase-de-impacto@" + lang)
        selos = re.findall(r"https://img\.shields\.io/[^)\s]+", topo)
        if not selos or not all("style=for-the-badge" in u for u in selos):
            falta.append("selos-for-the-badge@" + lang)

        vit = _secao(texto, SECAO["vitrine"][lang]) or ""
        imgs = re.findall(r'<img src="([^"]+)"', vit)
        if len(imgs) != 6 or not all(os.path.isfile(os.path.join(ROOT, s)) for s in imgs):
            falta.append("vitrine-6-imagens@" + lang)
        if {os.path.splitext(os.path.basename(x))[0] for x in imgs} != VITRINE or len(imgs) != len(VITRINE):
            falta.append("vitrine-conjunto@" + lang)
        nomes_vit = {os.path.splitext(os.path.basename(x))[0] for x in imgs}
        for plugin, print_ in sorted(PRINT_DE.items()):
            if print_ not in nomes_vit:
                falta.append("vitrine-sem-print-de-%s@%s" % (plugin, lang))
        tags = re.findall(r"<img\b[^>]*>", vit)
        if not all(re.search(r'\balt="[^"]*[^"\s][^"]*"', t) for t in tags):
            falta.append("vitrine-alt@" + lang)

        start = _secao(texto, SECAO["start"][lang]) or ""
        portas = re.split(r"^\*\*[^*\n]+\*\*\s*$", start, flags=re.M)[1:]
        if len(portas) != 3 or not all("claude plugin install " in p for p in portas):
            falta.append("start-here-3-entradas@" + lang)
        nomes = re.findall(r"claude plugin install ([\w.-]+)@", start)
        if not nomes or not set(nomes) <= _catalogo():
            falta.append("start-here-fora-do-catalogo@" + lang)

        if not re.search(re.escape(TABELA[lang]) + r"\n\|[:\-| ]+\|\n\|", texto):
            falta.append("tabela-faz-nao-faz@" + lang)

        for nome in GLOSADOS:
            m = re.search(r"`%s`" % re.escape(nome), texto)
            glosado = bool(m) and texto[m.end():].startswith(" (*")
            if not m or glosado != (lang == "en"):
                falta.append("glosa-%s@%s" % (nome, lang))
    return falta


def _reais():
    textos = {}
    for lang, caminho in README.items():
        with open(caminho, encoding="utf-8") as f:
            textos[lang] = f.read()
    with open(os.path.join(ROOT, ".claude-plugin", "marketplace.json"), encoding="utf-8") as f:
        descricao = json.load(f)["metadata"]["description"]
    return textos, descricao


def test_a_pagina_de_apresentacao_esta_inteira_nas_duas_linguas():
    textos, descricao = _reais()
    assert defeitos(textos, descricao) == [], defeitos(textos, descricao)


def _mutado(lang, de, para, contagem=1):
    textos, descricao = _reais()
    assert de in textos[lang], (lang, de)  # a mutação acha o que tira
    textos[lang] = textos[lang].replace(de, para, contagem)
    return defeitos(textos, descricao)


def test_tirar_cada_item_deixa_vermelho():
    casos = [
        ("en", "](assets/cover.jpg)", "](assets/nada.jpg)", "capa@en"),
        ("pt", "](assets/cover.jpg)", "](assets/nada.jpg)", "capa@pt"),
        ("en", "img.shields.io/github/actions/workflow/status/", "img.shields.io/x/", "selos@en"),
        ("pt", "img.shields.io/github/actions/workflow/status/", "img.shields.io/x/", "selos@pt"),
        ("en", "[Start here](#start-here) · ", "", "navegacao@en"),
        ("en", "[Showcase](#showcase) · ", "", "navegacao@en"),
        ("pt", "[Vitrine](#vitrine) · ", "", "navegacao@pt"),
        ("en", ESTRELA["en"], "a fork", "pedido-de-estrela@en"),
        ("pt", ESTRELA["pt"], "um fork", "pedido-de-estrela@pt"),
        ("en", "docs/screenshots/sec.png", "docs/screenshots/sumiu.png", "vitrine-6-imagens@en"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
        ("pt", "docs/screenshots/sec.png", "docs/screenshots/sumiu.png", "vitrine-6-imagens@pt"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
        ("en", '<img src="docs/screenshots/branches.png"', "<img", "vitrine-6-imagens@en"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
        ("pt", '<img src="docs/screenshots/branches.png"', "<img", "vitrine-6-imagens@pt"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
        ("en", "$ claude plugin install visual@", "$ claude plugin enable visual@", "start-here-3-entradas@en"),
        ("pt", "$ claude plugin install visual@", "$ claude plugin enable visual@", "start-here-3-entradas@pt"),
        ("en", "**Read plans and diagnoses", "Read plans and diagnoses", "start-here-3-entradas@en"),
        ("pt", "**Ler plano e diagnóstico", "Ler plano e diagnóstico", "start-here-3-entradas@pt"),
        ("en", TABELA["en"], "| pedro-plugins |", "tabela-faz-nao-faz@en"),
        ("pt", TABELA["pt"], "| O pedro-plugins |", "tabela-faz-nao-faz@pt"),
        ("en", "`lixeiro` (*the garbage collector*)", "`lixeiro`", "glosa-lixeiro@en"),
        ("en", "`vistoria` (*inspection*)", "`vistoria`", "glosa-vistoria@en"),
        ("en", "`pr-externo` (*external PR*)", "`pr-externo`", "glosa-pr-externo@en"),
        ("pt", "`vistoria`.", "`vistoria` (*inspection*).", "glosa-vistoria@pt"),
        ("pt", "`lixeiro`, `fallow`", "`lixeiro` (*the garbage collector*), `fallow`", "glosa-lixeiro@pt"),
        ("pt", "`pr-externo`, `branches`", "`pr-externo` (*external PR*), `branches`", "glosa-pr-externo@pt"),
    ]
    for lang, de, para, esperado in casos:
        achados = _mutado(lang, de, para)
        assert esperado in achados, (esperado, de, achados)


def test_toda_imagem_da_vitrine_tem_texto_alternativo_nas_duas_linguas():
    """Print sem alt vira buraco mudo para leitor de tela e para quem a imagem não carrega."""
    casos = [
        ("en", 'alt="The sec report', 'alt="', "vitrine-alt@en"),
        ("pt", 'alt="O relatório do sec', 'alt="', "vitrine-alt@pt"),
        ("en", ' alt="A slide from a deck', ' data-x="A slide from a deck', "vitrine-alt@en"),
        ("pt", ' alt="Um slide de um deck', ' data-x="Um slide de um deck', "vitrine-alt@pt"),
    ]
    for lang, de, para, esperado in casos:
        textos, descricao = _reais()
        assert de in textos[lang], (lang, de)
        if para == 'alt="':  # esvazia o alt inteiro, não só o começo
            i = textos[lang].index(de)
            j = textos[lang].index('"', i + len('alt="'))
            textos[lang] = textos[lang][:i] + 'alt=""' + textos[lang][j + 1:]
        else:
            textos[lang] = textos[lang].replace(de, para, 1)
        achados = defeitos(textos, descricao)
        assert esperado in achados, (esperado, de, achados)


def test_a_vitrine_mostra_exatamente_os_seis_prints_nomeados_nas_duas_linguas():
    """Seis imagens existentes não bastam: um print repetido ou trocado por outro que
    também existe em disco passava calado. O conjunto é fechado e nomeado."""
    casos = [
        ("en", "docs/screenshots/branches.png", "docs/screenshots/sec.png", "vitrine-conjunto@en"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
        ("pt", "docs/screenshots/branches.png", "docs/screenshots/sec.png", "vitrine-conjunto@pt"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
        ("en", "docs/screenshots/archify.png", "docs/screenshots/slides.png", "vitrine-conjunto@en"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
        ("pt", "docs/screenshots/andamento.png", "docs/screenshots/visual-plan.png", "vitrine-conjunto@pt"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ]
    for lang, de, para, esperado in casos:
        achados = _mutado(lang, de, para)
        assert esperado in achados, (esperado, de, achados)


def _sem_card(texto, arquivo):
    """Tira da vitrine o <td> inteiro que mostra o print `arquivo`."""
    i = texto.index('<img src="docs/screenshots/%s"' % arquivo)  # casa-ok: teste deste repositório; o caminho é o dado do caso
    a = texto.rindex("<td ", 0, i)
    b = texto.index("</td>", i) + len("</td>")
    return texto[:a] + texto[b:]


def test_vitrine_sem_o_print_de_visual_archify_ou_slides_acusa_o_plugin_nas_duas_linguas():
    """Os prints de visual, archify e slides são a prova de que o marketplace desenha;
    sumir com o card de um deles tem que nomear o plugin que perdeu a vitrine, não só
    acusar que a conta de imagens não fecha."""
    for lang in ("en", "pt"):
        for plugin, arquivo in (("visual", "visual-plan.png"), ("archify", "archify.png"),
                                ("slides", "slides.png")):
            textos, descricao = _reais()
            textos[lang] = _sem_card(textos[lang], arquivo)
            achados = defeitos(textos, descricao)
            esperado = "vitrine-sem-print-de-%s@%s" % (plugin, lang)
            assert esperado in achados, (esperado, achados)
            outros = [x for x in achados if x.startswith("vitrine-sem-print-de-") and x != esperado]
            assert not outros, (plugin, lang, outros)


def test_todo_plugin_do_start_here_existe_no_catalogo_nas_duas_linguas():
    """Nome renomeado ou fora do marketplace.json no Start here faz o primeiro comando
    de quem chega falhar; a seção tem que citar só plugin que o catálogo distribui."""
    casos = [
        ("en", "install visual@pedro-plugins", "install visuals@pedro-plugins", "start-here-fora-do-catalogo@en"),
        ("pt", "install visual@pedro-plugins", "install visuals@pedro-plugins", "start-here-fora-do-catalogo@pt"),
        ("en", "install context-guard@pedro-plugins", "install contextguard@pedro-plugins", "start-here-fora-do-catalogo@en"),
        ("pt", "install handoff@pedro-plugins", "install hand-off@pedro-plugins", "start-here-fora-do-catalogo@pt"),
    ]
    for lang, de, para, esperado in casos:
        achados = _mutado(lang, de, para)
        assert esperado in achados, (esperado, de, achados)


def test_descricao_do_catalogo_em_portugues_ou_com_digito_reprova():
    textos, descricao = _reais()
    for ruim in (descricao + " 26 plugins.", "Plugins do Claude Code para sessão e revisão.",
                 "Plugins for review e sessions."):
        assert "descricao-catalogo-em-ingles-sem-digito" in defeitos(textos, ruim), ruim


def test_glosa_vale_na_primeira_mencao_nao_numa_posterior():
    textos, descricao = _reais()
    m = re.search(r"`lixeiro` \(\*the garbage collector\*\)", textos["en"])
    textos["en"] = textos["en"][:m.start()] + "`lixeiro` antes da glosa. " + textos["en"][m.start():]
    assert "glosa-lixeiro@en" in defeitos(textos, descricao)


def test_topo_centralizado_com_frase_de_impacto_e_selos_for_the_badge():
    """Item do plano passos 1-2: o topo é um bloco centralizado (frase de impacto, selos
    no estilo for-the-badge, navegação e pedido de estrela dentro dele)."""
    casos = [
        ("en", '<div align="center">', "<div>", "topo-centralizado@en"),
        ("pt", '<div align="center">', "<div>", "topo-centralizado@pt"),
        ("en", "### Claude Code that remembers", "Claude Code that remembers", "frase-de-impacto@en"),
        ("pt", "### Claude Code que lembra", "Claude Code que lembra", "frase-de-impacto@pt"),
        ("en", "badge/license-MIT-yellow.svg?style=for-the-badge", "badge/license-MIT-yellow.svg", "selos-for-the-badge@en"),
        ("pt", "-blueviolet?style=for-the-badge", "-blueviolet", "selos-for-the-badge@pt"),
    ]
    for lang, de, para, esperado in casos:
        achados = _mutado(lang, de, para)
        assert esperado in achados, (esperado, de, achados)
    # pedido de estrela empurrado para fora do bloco centralizado também reprova
    textos, descricao = _reais()
    assert textos["en"].index("</div>") > textos["en"].index(ESTRELA["en"])
    textos["en"] = textos["en"].replace("</div>\n", "", 1).replace(
        "**If a plugin here saves you time", "</div>\n\n**If a plugin here saves you time", 1)
    assert "topo-centralizado@en" in defeitos(textos, descricao)


def test_capa_e_jpeg_valido_referenciado_nos_dois_readme_e_o_sem_numero_e_conferido_a_olho():
    """Item P6-capa. O que se mede por script: assets/cover.jpg existe, é JPEG inteiro
    (abre em FFD8FF, fecha em FFD9, tem quadro SOF com largura e altura) e os dois README
    apontam para ele no topo. 'Sem número na arte' NÃO se mede por script: fica rotulado
    em CONFERIDO_A_OLHO, com a amostra do que está escrito na arte. Este teste nunca
    gera nem regera a capa (nenhuma mídia sem provedor e teto perguntados ao dono)."""
    capa = os.path.join(ROOT, "assets", "cover.jpg")
    assert defeitos_da_capa(capa) == [], defeitos_da_capa(capa)
    textos, descricao = _reais()
    assert not [d for d in defeitos(textos, descricao) if d.startswith("capa@")]
    # mutações negativas, em cópia temporária: a capa real nunca é tocada
    import tempfile
    with open(capa, "rb") as f:
        bruto = f.read()
    with tempfile.TemporaryDirectory() as tmp:
        casos = {
            "cortada.jpg": (bruto[:-2], "capa-jpeg-sem-fim"),
            "png.jpg": (b"\x89PNG\r\n\x1a\n" + bruto[8:], "capa-nao-e-jpeg"),
            "sem-sof.jpg": (bruto[:2] + b"\xff\xd9", "capa-jpeg-sem-dimensao"),
        }
        for nome, (conteudo, esperado) in casos.items():
            caminho = os.path.join(tmp, nome)
            with open(caminho, "wb") as f:
                f.write(conteudo)
            assert esperado in defeitos_da_capa(caminho), (nome, defeitos_da_capa(caminho))
        assert defeitos_da_capa(os.path.join(tmp, "nada.jpg")) == ["capa-ausente"]
    # o rótulo existe, diz que é conferência a olho e a amostra transcrita não tem dígito
    assert CONFERIDO_A_OLHO["como"] == "a olho"
    assert CONFERIDO_A_OLHO["amostra"] and not any(
        re.search(r"\d", t) for t in CONFERIDO_A_OLHO["amostra"]), CONFERIDO_A_OLHO


if __name__ == "__main__":
    for nome, fn in sorted(globals().items()):
        if nome.startswith("test_"):
            fn()
            print("ok %s" % nome)
    print("todos verdes")
