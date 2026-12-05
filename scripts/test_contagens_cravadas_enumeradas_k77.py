#!/usr/bin/env python3
"""Contagens cravadas que o detector genérico não pega saem ou ganham o comando ao lado.

Defeito (AUD-K77): três números envelheciam calados nos docs re-projetados e no README.
- runtime.md dizia que o orçamento do fim de turno "já está em 6 de 6" (o retrato real
  diz outra coisa) e citava "6 checks em test_hook_contract.py" sem o comando que conta;
- patterns.md cravava `grep -c python3 .claude/hooks/release-gate.sh` → **60**, número
  que muda a cada check novo do gate;
- os dois README contavam "os arquivos-fonte de `_shared/`" com `ls _shared | wc -l`,
  que soma `__pycache__`, testes e docs que nunca são vendorados.

Regra (enumerada): esses três pontos não têm o número solto; o que ficou tem comando
que roda e devolve o valor de hoje.
"""

import json
import os
import re
import subprocess
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def ler(rel):
    with open(os.path.join(RAIZ, rel), encoding="utf-8") as f:
        return f.read()


def roda(cmd, shell=False):
    return subprocess.run(cmd if shell else ["python3", "-c", cmd], cwd=RAIZ, shell=shell,
                          executable="/bin/bash" if shell else None, capture_output=True,
                          text=True, start_new_session=True, stdin=subprocess.DEVNULL)


def fontes_vendoradas():
    texto = ler("scripts/sync-shared.sh")
    bloco = texto[texto.index("SPECS=(\n"):]
    bloco = bloco[:bloco.index("\n)")]
    return {ln.split("::", 1)[1].strip().strip('"') for ln in bloco.splitlines()
            if "::" in ln and not ln.lstrip().startswith("#")}


class ContagensCravadasEnumeradas(unittest.TestCase):
    def test_runtime_orcamento_do_fim_de_turno_sem_6_de_6_e_com_o_comando(self):
        # AUD-K104: o parágrafo virou abertura + lista; lê o bloco até a linha em branco.
        lns = ler("docs/runtime.md").splitlines()  # casa-ok: teste deste repositório; o caminho é o dado do caso
        ini = next(i for i, ln in enumerate(lns) if ln.startswith("**Virou gate em 2026-08-02"))
        fim = next((j for j in range(ini, len(lns)) if not lns[j].strip()), len(lns))
        linha = "\n".join(lns[ini:fim])
        self.assertNotIn("6 de 6", linha)
        self.assertNotIn("6 checks em", linha)
        m = re.search(r"`python3 -c \"([^\"]*stop-budget\.baseline\.json[^\"]*)\"`", linha)
        self.assertIsNotNone(m, "sem o python3 -c que lê o retrato do fim de turno")
        r = roda(m.group(1))
        self.assertEqual(r.returncode, 0, r.stderr)
        with open(os.path.join(RAIZ, ".claude/stop-budget.baseline.json"), encoding="utf-8") as f:
            b = json.load(f)
        self.assertEqual(r.stdout.split(), [str(b["total_linhas"]), str(b["teto"])])
        m = re.search(r"`(sed [^`]*test_hook_contract\.py[^`]*grep -c[^`]*)`", linha)
        self.assertIsNotNone(m, "sem o comando que conta os checks do bloco da deriva")
        r = roda(m.group(1), shell=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertGreater(int(r.stdout.strip()), 0)

    def test_patterns_nao_crava_quantas_vezes_o_release_gate_chama_python3(self):
        pat = ler("docs/patterns.md")  # casa-ok: teste deste repositório; o caminho é o dado do caso
        self.assertIn("`grep -c python3 .claude/hooks/release-gate.sh`", pat)
        self.assertIsNone(re.search(r"`grep -c python3[^`]*` → \*\*\d+\*\*", pat))

    def test_readme_conta_so_os_arquivos_vendorados_de_shared(self):
        esperado = len(fontes_vendoradas())
        for rel in ("README.md", "README.pt-BR.md"):
            texto = ler(rel)
            self.assertNotIn("ls _shared | wc -l", texto, rel)
            linha = next(ln for ln in texto.splitlines()
                         if re.search(r"(source files in|arquivos-fonte de) `_shared/`", ln))
            m = re.search(r"`(sed -n '/\^SPECS=[^`]*sort -u[^`]*wc -l)`", linha)
            self.assertIsNotNone(m, "%s sem o comando que conta os vendorados" % rel)
            r = roda(m.group(1), shell=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(int(r.stdout.strip()), esperado, rel)


if __name__ == "__main__":
    unittest.main()
