#!/usr/bin/env python3
"""Prova que aponta para o commit `2587006` é re-medida na raiz de hoje ou rotulada.

Defeito (AUD-K76): três provas dos docs re-projetados se apoiam no `2587006`, que não
resolve mais desde a reescrita do histórico, e se apresentam como medição de hoje:
- architecture.md (§9) diz que os números do grafo "valem para `2587006`";
- data-stores.md diz que as tags `archive/*` não são ancestrais do `2587006`, e crava
  "# 6" tags;
- patterns.md diz que o commit-raiz `2587006` não traz manifesto, com um `git ls-tree
  2587006` que ninguém consegue rodar.
O detector de test_retratos_vencidos_medidos_ou_rotulados.py não pega esse sha porque
ele é feito só de dígitos.

Regra (enumerada nos três arquivos):
- toda linha que cita `2587006` diz "não resolve" na mesma linha;
- patterns.md mede a raiz por `git rev-list --max-parents=0 HEAD` e o número que mostra
  bate com o ls-tree de hoje;
- o "# N" ao lado de `git tag -l 'archive/*' | wc -l` em data-stores.md bate com hoje.
"""

import os
import re
import subprocess
import sys
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "_shared"))
from bash_posix import bash_posix  # noqa: E402
ARQUIVOS = ("docs/architecture.md", "docs/data-stores.md", "docs/patterns.md")  # casa-ok: teste deste repositório; o caminho é o dado do caso


def ler(rel):
    with open(os.path.join(RAIZ, rel), encoding="utf-8") as f:
        return f.read()


def sh(caso, cmd):
    bash = bash_posix()  # no Windows o `bash` do PATH é o lançador do WSL
    if bash is None:
        caso.skipTest("nenhum bash funcional nesta máquina: o comando da doc é de shell")
    r = subprocess.run([bash, "-c", cmd], cwd=RAIZ, capture_output=True, text=True,
                       start_new_session=True, stdin=subprocess.DEVNULL)
    return r.returncode, r.stdout.strip()


class ProvasDoShaMorto(unittest.TestCase):
    def test_linha_que_cita_2587006_diz_que_nao_resolve(self):
        sem_rotulo = []
        for rel in ARQUIVOS:
            for n, ln in enumerate(ler(rel).splitlines(), 1):
                if re.search(r"\b2587006\b", ln) and "não resolve" not in ln:
                    sem_rotulo.append(f"{rel}:{n}")
        self.assertEqual(sem_rotulo, [])

    def test_patterns_mede_a_raiz_de_hoje(self):
        pat = ler("docs/patterns.md")  # casa-ok: teste deste repositório; o caminho é o dado do caso
        par = next(p for p in pat.split("\n\n")
                   if "Qual plugin não mudou desde a raiz" in p)
        m = re.search(r"`(git ls-tree \"\$\(git rev-list --max-parents=0 HEAD\)\"[^`]*)`"
                      r" devolve \*\*(\d+)\*\*", par)
        self.assertIsNotNone(m, "patterns.md sem o ls-tree sobre a raiz de hoje")
        rc, out = sh(self, m.group(1))
        self.assertEqual(rc, 0)
        self.assertEqual(int(out), int(m.group(2)))

    def test_data_stores_conta_as_tags_de_hoje(self):
        ds = ler("docs/data-stores.md")  # casa-ok: teste deste repositório; o caminho é o dado do caso
        m = re.search(r"git tag -l 'archive/\*' \| wc -l\s+# (\d+)", ds)
        self.assertIsNotNone(m)
        rc, out = sh(self, "git tag -l 'archive/*' | wc -l")
        self.assertEqual(rc, 0)
        if int(out) == 0:
            # As tags archive/* são de resgate local e nunca subiram ao GitHub: num clone
            # (o CI) a contagem é 0 e não mede nada sobre o texto da doc.
            self.skipTest("sem tags archive/* nesta máquina — elas só existem onde foram criadas")
        self.assertEqual(int(out), int(m.group(1)))


if __name__ == "__main__":
    unittest.main()
