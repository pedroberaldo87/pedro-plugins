#!/usr/bin/env python3
"""A seção A5a de data-stores.md não crava os números do retrato do fim de turno.

Defeito (AUD-K31): a A5a dizia "908 bytes", "Três chaves", `total_linhas` 6, `teto` 6,
`emissores` 7 e "6 de um teto de 6". O arquivo real (.claude/stop-budget.baseline.json)
tem outro tamanho, cinco chaves de topo, total 2 e seis emissores. O retrato é recongelado
a cada piora aceita, então número cravado envelhece calado: a seção aponta o comando que lê
o arquivo e nomeia toda chave de topo que ele tem.
"""

import json
import os
import re
import subprocess
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOC = os.path.join(RAIZ, "docs", "data-stores.md")
BASELINE = os.path.join(RAIZ, ".claude", "stop-budget.baseline.json")

CRAVADOS = (
    r"\*\*\d+ bytes\*\*",
    r"`total_linhas` \*\*\d+",
    r"`teto` \*\*\d+",
    r"`emissores` \*\*\d+",
    r"\d+ de um teto de \d+",
    r"\b(Duas|Três|Quatro|Cinco|Seis) chaves\b",
)


def secao_a5a():
    texto = open(DOC, encoding="utf-8").read()
    ini = texto.index("### A5a ")
    fim = texto.index("\n### ", ini + 1)
    return texto[ini:fim]


class RetratoDoFimDeTurno(unittest.TestCase):
    def test_a5a_nao_crava_numero_do_retrato(self):
        sec = secao_a5a()
        achados = [p for p in CRAVADOS if re.search(p, sec)]
        self.assertEqual(achados, [], "A5a crava número do retrato: %r" % achados)

    def test_a5a_nomeia_toda_chave_de_topo_do_retrato(self):
        sec = secao_a5a()
        chaves = sorted(json.load(open(BASELINE, encoding="utf-8")))
        faltam = [c for c in chaves if "`%s`" % c not in sec]
        self.assertEqual(faltam, [], "chaves do retrato que a A5a não nomeia: %r" % faltam)

    def test_a5a_traz_comando_que_le_o_retrato_e_ele_roda(self):
        sec = secao_a5a()
        cmds = [c for c in re.findall(r"`(python3 -c [^`]+)`", sec)
                if "stop-budget.baseline.json" in c]
        self.assertTrue(cmds, "A5a sem comando que leia o retrato")
        r = subprocess.run(cmds[0], shell=True, cwd=RAIZ, capture_output=True, text=True,
                           timeout=30, start_new_session=True, stdin=subprocess.DEVNULL)
        self.assertEqual(r.returncode, 0, r.stderr)
        b = json.load(open(BASELINE, encoding="utf-8"))
        self.assertIn(str(b["total_linhas"]), r.stdout)
        self.assertIn(str(b["teto"]), r.stdout)


if __name__ == "__main__":
    unittest.main()
