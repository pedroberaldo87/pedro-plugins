#!/usr/bin/env python3
"""Contagem de estado atual escrita POR EXTENSO em docs/architecture.md sai ou ganha o comando.  (casa-ok: o caminho deste repositório é o assunto do teste)

Defeito (AUD-K102): o detector do Artigo 9 (`desacoplamento_check.CONTAGEM`) só casa
dígito, então "nove plugins", "doze cópias", "**dez** cópias" passavam calados. E um
deles já tinha envelhecido: "uma frase da régua de pergunta hoje exige bump em nove
plugins" — o mapa SPECS de scripts/sync-shared.sh vendora a régua em 7 plugins distintos.

A lista é ENUMERADA (os trechos que descrevem o estado de hoje), não uma regra genérica
sobre número por extenso: a doc também narra rodadas passadas ("três plugins deixaram de
existir nesta rodada"), e narrativa não envelhece.
"""

import os
import re
import subprocess
import sys
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "_shared"))
from bash_posix import bash_posix  # noqa: E402
DOC = os.path.join(RAIZ, "docs", "architecture.md")

# Trechos de estado atual que cravavam a contagem por extenso, sem procedência.
CRAVADAS = (
    "os outros onze plugins",
    "dependência SILENCIOSA de doze plugins",
    "vendorar doze cópias",
    "Três plugins ainda disputam",
    "Três plugins gateiam",
    "bump em nove plugins",
    "**dez** cópias",
)

# O que entra no lugar: o comando que produz o número, escrito na doc e executável.
COMANDOS = (
    "grep -l sessionstart-deps plugins/*/hooks/hooks.json | wc -l",
    "grep -l '\"Agent' plugins/*/hooks/hooks.json",
    "sed -n '/^SPECS=(/,/^)/p' scripts/sync-shared.sh | grep -v '^ *#' "
    "| grep '::regua-de-pergunta.md' | cut -d/ -f2 | sort -u | wc -l",
    "sed -n '/^SPECS=(/,/^)/p' scripts/sync-shared.sh | grep -v '^ *#' "
    "| grep -c 'lar.fingido\\.'",
)


def texto():
    with open(DOC, encoding="utf-8") as f:
        return re.sub(r"\s+", " ", f.read())


class ContagemPorExtensoSaiOuGanhaComando(unittest.TestCase):
    def test_contagem_por_extenso_de_estado_atual_nao_fica_cravada(self):
        t = texto()
        presentes = [c for c in CRAVADAS if c in t]
        self.assertEqual(presentes, [], "contagem por extenso sem comando: %r" % presentes)

    def test_o_comando_que_produz_o_numero_esta_na_doc_e_roda(self):
        bash = bash_posix()  # no Windows o `bash` do PATH é o lançador do WSL
        if bash is None:
            self.skipTest("nenhum bash funcional nesta máquina: os comandos da doc são de shell")
        t = texto()
        for cmd in COMANDOS:
            with self.subTest(cmd=cmd):
                self.assertTrue("`%s`" % cmd in t, "comando ausente da doc")
                r = subprocess.run([bash, "-c", cmd], cwd=RAIZ, capture_output=True,
                                   text=True, timeout=30, stdin=subprocess.DEVNULL, start_new_session=True)
                self.assertEqual(r.returncode, 0, r.stderr)
                self.assertTrue(r.stdout.strip(), "comando não devolveu nada")


if __name__ == "__main__":
    unittest.main()
