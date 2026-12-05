#!/usr/bin/env python3
"""O índice (.claude/CLAUDE.md) aponta o COMANDO que conta os fluxos, nunca o número.

Defeito (AUD-K18): a seção Diagramas dizia "`grep -c '^## ' docs/runtime.md` devolve 25  (casa-ok: o caminho deste repositório é o assunto do teste)
(25 fluxos + Pendências)" enquanto o comando devolvia 26. Número ao lado do comando que o
produz envelhece calado no primeiro fluxo novo (Artigo 9): o comando fica, o número sai.
"""

import os
import re
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDICE = os.path.join(RAIZ, ".claude", "CLAUDE.md")


class IndiceSemContagemDeFluxos(unittest.TestCase):
    def test_indice_aponta_o_comando_dos_fluxos_sem_cravar_o_numero(self):
        with open(INDICE, encoding="utf-8") as f:
            texto = f.read()
        self.assertIn("grep -c '^## ' docs/runtime.md", texto,  # casa-ok: teste deste repositório; o caminho é o dado do caso
                      "o índice tem que apontar o comando que conta os fluxos")
        cravados = re.findall(r"devolve\s+\**\d+|\(\s*\d+\s+fluxos", texto)
        self.assertEqual(cravados, [],
                         "o índice crava a contagem de fluxos ao lado do comando: %r"
                         % cravados)


if __name__ == "__main__":
    unittest.main()
