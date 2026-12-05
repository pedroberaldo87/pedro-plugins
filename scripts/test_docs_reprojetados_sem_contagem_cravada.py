#!/usr/bin/env python3
"""Os docs re-projetados não cravam contagem sem o comando que a produz.

Defeito (AUD-K38): `desacoplamento_check.py` relatava 13 "contagem-cravada" nos arquivos
que a re-projeção da doc tocou (architecture, data-stores, patterns, runtime) — "3 checks",
"57 checks", "14 plugins" soltos, sem a procedência ao lado. Número sem comando envelhece
calado (Artigo 9): ou o comando entra na linha, ou o número sai.
"""

import os
import sys
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "scripts"))

import desacoplamento_check  # noqa: E402

REPROJETADOS = (
    ".claude/CLAUDE.md",
    "docs/architecture.md",  # casa-ok: teste deste repositório; o caminho é o dado do caso
    "docs/patterns.md",  # casa-ok: teste deste repositório; o caminho é o dado do caso
    "docs/runtime.md",  # casa-ok: teste deste repositório; o caminho é o dado do caso
    "docs/data-stores.md",  # casa-ok: teste deste repositório; o caminho é o dado do caso
    "docs/durability.md",  # casa-ok: teste deste repositório; o caminho é o dado do caso
    "README.md",
    "README.pt-BR.md",
)

# AUD-C96: o varre() isenta `.claude/` inteiro da contagem cravada (DIRS_ISENTOS), então o
# índice estava em REPROJETADOS sem ser medido. Aqui ele passa pela mesma regra da linha
# (CONTAGEM, salvo acopla-ok, comando ao lado ou narrativa), sem mexer na isenção do gate.
# Os README ficam com scripts/readme_counts_check.py, que tem as âncoras deles.
MEDIDOS_A_PARTE = (".claude/CLAUDE.md",)


def cravadas_a_parte(raiz):
    saida = []
    for rel in MEDIDOS_A_PARTE:
        with open(os.path.join(raiz, rel), encoding="utf-8") as f:
            for n, linha in enumerate(f.read().splitlines(), 1):
                if (desacoplamento_check.ISENCAO.search(linha)
                        or desacoplamento_check.COM_COMANDO.search(linha)
                        or desacoplamento_check.eh_narrativa(rel, linha)):
                    continue
                for c in desacoplamento_check.CONTAGEM.finditer(linha):
                    saida.append("%s:%d %s %s" % (rel, n, c.group(1), c.group(2)))
    return saida


class DocsReprojetadosSemContagemCravada(unittest.TestCase):
    def test_docs_reprojetados_nao_cravam_contagem_sem_o_comando(self):
        cravadas = ["%s:%d %s" % (a["arquivo"], a["linha"], a["alvo"])
                    for a in desacoplamento_check.varre(RAIZ)
                    if a["forma"] == "contagem-cravada" and a["arquivo"] in REPROJETADOS]
        self.assertEqual(cravadas, [],
                         "contagem cravada sem comando ao lado: %r" % cravadas)

    def test_indice_nao_crava_contagem_sem_o_comando(self):
        cravadas = cravadas_a_parte(RAIZ)
        self.assertEqual(cravadas, [],
                         "contagem cravada sem comando ao lado: %r" % cravadas)


if __name__ == "__main__":
    unittest.main()
