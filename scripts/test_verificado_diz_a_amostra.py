#!/usr/bin/env python3
"""Quem afirma "verificado" diz a amostra (Artigo 4 da constituição).

"conferi os 23" vale, "conferi" solto não. O achado AUD-K101 apontou uma
afirmação solta em .claude/limites-aceitos.md: "As duas páginas do único plano
aberto já passam limpas — verificado no mesmo dia". Não dizia o que foi rodado,
em quantas páginas, nem em qual sistema.

A lista é enumerada (ALVOS), não uma regra genérica para a palavra
"verificado": a doc tem dezenas de "verificado" que já trazem a saída ao lado.
Cada alvo é achado pelo começo literal da frase e o bloco (até a linha em
branco) tem que trazer cada pedaço da amostra.

Quando as páginas estão no disco (.claude/visual/ é gitignorado, então no CI
não estão), a amostra é remedida: o regua_audit tem que dar 0 violações nas
duas.
"""

import json
import os
import subprocess
import sys

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

PAGINAS = (
    "plano-2026-08-03-a-constituicao-se-cumpre-approve.html",
    "plano-2026-08-03-a-constituicao-se-cumpre-track.html",
)

ALVOS = [
    {
        "arquivo": ".claude/limites-aceitos.md",
        "abertura": "**A régua passa a valer para página nova**",
        "amostra": PAGINAS + ("regua_audit.py paginas", "0 violações", "macOS"),
        "solto": "verificado no\nmesmo dia, então",
    },
]


def bloco(texto, abertura):
    i = texto.find(abertura)
    if i < 0:
        return None
    fim = texto.find("\n\n", i)
    return texto[i:] if fim < 0 else texto[i:fim]


def defeitos(raiz=RAIZ):
    falta = []
    for alvo in ALVOS:
        with open(os.path.join(raiz, alvo["arquivo"]), encoding="utf-8") as f:
            texto = f.read()
        b = bloco(texto, alvo["abertura"])
        if b is None:
            falta.append(f"abertura-sumiu@{alvo['arquivo']}")
            continue
        if alvo["solto"] in texto:
            falta.append(f"verificado-solto@{alvo['arquivo']}")
        for peca in alvo["amostra"]:
            if peca not in b:
                falta.append(f"amostra-sem-{peca}@{alvo['arquivo']}")
    return falta


def test_verificado_do_limite_das_paginas_diz_a_amostra():
    assert defeitos() == [], defeitos()


def test_amostra_remedida_quando_as_paginas_estao_no_disco():
    visual = os.path.join(RAIZ, ".claude", "visual")
    if not all(os.path.isfile(os.path.join(visual, p)) for p in PAGINAS):
        return  # CI: .claude/visual/ é gitignorado
    r = subprocess.run(
        [sys.executable, os.path.join(RAIZ, "plugins/visual/lib/regua_audit.py"),
         "paginas", "--json", "--todos", "--dir", visual],
        capture_output=True, text=True, start_new_session=True,
        stdin=subprocess.DEVNULL)
    paginas = {os.path.basename(p["arquivo"]): p["violacoes"] for p in json.loads(r.stdout)}
    for p in PAGINAS:
        assert p in paginas, f"{p} não foi medida"
        assert paginas[p] == [], f"{p}: {len(paginas[p])} violação(ões)"


if __name__ == "__main__":
    for nome, fn in list(globals().items()):
        if nome.startswith("test_") and callable(fn):
            fn()
            print("ok", nome)
