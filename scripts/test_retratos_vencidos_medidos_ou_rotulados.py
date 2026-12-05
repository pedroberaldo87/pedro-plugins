#!/usr/bin/env python3
"""Retrato vencido nos docs re-projetados: ou é medido hoje, ou é rotulado histórico.

Defeito (AUD-K75): a re-projeção do /doc deixou retratos de outra época escritos como
se fossem de hoje. O índice citava como raiz o commit `2587006` e o organismo em
`1e0bb99`, hashes que não resolvem mais desde a reescrita do histórico; data-stores.md
mostrava `git rev-parse HEAD` devolvendo `2587006…`, 252 arquivos rastreados, e o ledger
com 267 sessões e `last_commit` `2587006…` (o ledger real tem outro sha e outro número);
patterns.md dizia que o release-gate chama `python3` 38 vezes. E a enumeração dos
fluxos no índice tinha itens colados sem vírgula.

Regra (enumerada, não genérica):
- no .claude/CLAUDE.md e nos dois trechos de data-stores.md (o aviso da região A e a
  A2 do ledger), todo sha citado resolve como commit, ou a linha diz "não resolve";
- a A2 não crava quantas sessões o ledger tem nem o sha gravado, e traz um
  `python3 -c` que lê o ledger real (quando ele existe nesta máquina);
- as contagens do release-gate em patterns.md batem com `grep -c` de hoje;
- a enumeração dos fluxos no índice não cola dois itens sem vírgula.
"""

import json
import os
import re
import subprocess
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHA = re.compile(r'`([0-9a-f]{7,40})`|#\s+([0-9a-f]{40})\b|"([0-9a-f]{40})"')


def ler(rel):
    with open(os.path.join(RAIZ, rel), encoding="utf-8") as f:
        return f.read()


def resolve(sha):
    r = subprocess.run(["git", "-C", RAIZ, "cat-file", "-e", sha + "^{commit}"],
                       capture_output=True, start_new_session=True, stdin=subprocess.DEVNULL)
    return r.returncode == 0


def shas_mortos(texto):
    mortos = []
    for n, linha in enumerate(texto.splitlines(), 1):
        if "não resolve" in linha:
            continue
        for m in SHA.finditer(linha):
            s = next(g for g in m.groups() if g)
            if not s.isdigit() and not resolve(s):
                mortos.append((n, s))
    return mortos


def trecho(texto, inicio, fim):
    i = texto.index(inicio)
    j = texto.find(fim, i + len(inicio))
    return texto[i:j if j != -1 else len(texto)]


def regiao_a(ds):
    return trecho(ds, "⚠️ **O repositório foi recriado", "\n## ")


def secao_a2(ds):
    return trecho(ds, "### A2 · `.claude/.project-doc/ledger.json`", "\n### A3 ")


class RetratosVencidos(unittest.TestCase):
    def test_indice_so_cita_sha_que_resolve_ou_rotulado(self):
        self.assertEqual(shas_mortos(ler(".claude/CLAUDE.md")), [])

    def test_data_stores_regiao_a_so_cita_sha_que_resolve_ou_rotulado(self):
        self.assertEqual(shas_mortos(regiao_a(ler("docs/data-stores.md"))), [])  # casa-ok: teste deste repositório; o caminho é o dado do caso

    def test_data_stores_a2_so_cita_sha_que_resolve_ou_rotulado(self):
        self.assertEqual(shas_mortos(secao_a2(ler("docs/data-stores.md"))), [])  # casa-ok: teste deste repositório; o caminho é o dado do caso

    def test_a2_nao_crava_o_retrato_do_ledger(self):
        a2 = secao_a2(ler("docs/data-stores.md"))  # casa-ok: teste deste repositório; o caminho é o dado do caso
        self.assertIsNone(re.search(r"dict com \d+ entradas", a2))
        self.assertIsNone(re.search(r"last_commit\s+\"[0-9a-f]{7,40}\"", a2))

    def test_a2_traz_o_comando_que_le_o_ledger_real(self):
        a2 = secao_a2(ler("docs/data-stores.md"))  # casa-ok: teste deste repositório; o caminho é o dado do caso
        m = re.search(r"python3 -c \"([^\"]*ledger\.json[^\"]*)\"", a2)
        self.assertIsNotNone(m, "A2 sem o python3 -c que lê o ledger")
        ledger = os.path.join(RAIZ, ".claude/.project-doc/ledger.json")
        if not os.path.exists(ledger):
            self.skipTest("ledger é gitignorado; ausente nesta máquina")
        r = subprocess.run(["python3", "-c", m.group(1)], cwd=RAIZ, capture_output=True,
                           text=True, start_new_session=True, stdin=subprocess.DEVNULL)
        self.assertEqual(r.returncode, 0, r.stderr)
        with open(ledger, encoding="utf-8") as f:
            d = json.load(f)
        self.assertIn(str(len(d["mined_sessions"])), r.stdout)
        self.assertIn(d["last_commit"], r.stdout)

    def test_patterns_contagens_do_release_gate_batem_com_grep_de_hoje(self):
        pat = ler("docs/patterns.md")  # casa-ok: teste deste repositório; o caminho é o dado do caso
        gate = ler(".claude/hooks/release-gate.sh").splitlines()
        m = re.search(r"`grep -c jq[^`]*` → \*\*(\d+)\*\*", pat)
        self.assertIsNotNone(m, "patterns.md sem a contagem de jq")
        self.assertEqual(int(m.group(1)), sum(1 for ln in gate if "jq" in ln), "jq")
        # python3 muda a cada check novo do gate (AUD-K77): fica o comando, sai o número
        self.assertIn("`grep -c python3 .claude/hooks/release-gate.sh`", pat)
        self.assertIsNone(re.search(r"`grep -c python3[^`]*` → \*\*\d+\*\*", pat),
                          "patterns.md voltou a cravar quantas vezes o gate chama python3")

    def test_enumeracao_dos_fluxos_no_indice_tem_virgula_entre_os_itens(self):
        linha = next(ln for ln in ler(".claude/CLAUDE.md").splitlines()
                     if ln.startswith("- **[runtime.md]"))
        for colado in ("gate de plano o ciclo", "por MCP o diagrama"):
            self.assertNotIn(colado, linha)


if __name__ == "__main__":
    unittest.main()
