#!/usr/bin/env python3
"""As seções de architecture.md re-projetadas em 32bcbfd1 não têm parágrafo corrido prolixo.

Defeito (AUD-K60): a re-projeção de 2026-12-03 escreveu blocos de 8 a 27 linhas de texto
corrido dentro das seções que tocou. `docs/quality-goals.md` (regime "constituição") pede  (casa-ok: o caminho deste repositório é o assunto do teste)
doc de arquitetura "enxuto e escaneável; não admite prolixidade", e "informação técnica
viaja em bullets". O fato continua inteiro, só muda de forma: frase de abertura curta e
lista.

Regra medida: dentro das seções enumeradas em SECOES, nenhum parágrafo fora de bloco de
código que não seja item de lista, título, tabela ou citação passa de TETO linhas.
"""

import os
import re
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOC = os.path.join(RAIZ, "docs", "architecture.md")

# As seções que 32bcbfd1 reescreveu (prefixo do título, sem o resto, que muda).
SECOES = (
    "## 1. ", "## 4. ", "## 6. ", "### 6.1 ", "## 7. ", "### 8.2 ", "### 8.3 ",
    "### 8.6 ", "### 8.9 ", "## 10. ", "## 13. ", "### 13.2 ",
)
TETO = 7  # 8 linhas ou mais de texto corrido (~700 caracteres) é parágrafo prolixo


def paragrafos_corridos(linhas):
    """[(secao, linha_inicial, n_linhas)] de cada parágrafo corrido do corpo."""
    i = 0
    if linhas and linhas[0] == "---":
        i = linhas.index("---", 1) + 1
    secao, cerca, atual, saida = None, False, [], []

    def fecha():
        if atual:
            saida.append((secao, atual[0], len(atual)))
        atual.clear()

    for n in range(i, len(linhas)):
        lin = linhas[n]
        s = lin.strip()
        if s.startswith("```"):
            fecha()
            cerca = not cerca
            continue
        if cerca:
            continue
        if re.match(r"^#{1,6} ", lin):
            fecha()
            secao = lin
            continue
        if (not s or lin.startswith("  ")
                or re.match(r"^([-*+] |\d+[.)] |\||>|<!--)", s)):
            fecha()
            continue
        atual.append(n + 1)
    fecha()
    return saida


class ArchitectureSemParagrafoCorrido(unittest.TestCase):
    def test_secoes_reprojetadas_nao_tem_paragrafo_corrido_prolixo(self):
        with open(DOC, encoding="utf-8") as f:
            linhas = f.read().split("\n")
        prolixos = ["linha %d (%d linhas) em %s" % (ini, n, sec[:40])
                    for sec, ini, n in paragrafos_corridos(linhas)
                    if sec and sec.startswith(SECOES) and n > TETO]
        self.assertEqual(prolixos, [],
                         "parágrafo corrido prolixo em seção re-projetada: %r" % prolixos)

    def test_o_detector_acusa_paragrafo_corrido_e_poupa_lista(self):
        corrido = ["## 1. x"] + ["frase corrida."] * (TETO + 1)
        lista = ["## 1. x", "abertura:"] + ["- item."] * (TETO + 1)
        self.assertEqual(len([p for p in paragrafos_corridos(corrido) if p[2] > TETO]), 1)
        self.assertEqual([p for p in paragrafos_corridos(lista) if p[2] > TETO], [])


if __name__ == "__main__":
    unittest.main()
