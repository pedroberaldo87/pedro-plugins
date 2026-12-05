#!/usr/bin/env python3
"""O capítulo 12 de runtime.md não crava quantos hooks o guardrails registra.

Defeito (AUD-K14): o capítulo dizia "registra 5 hooks — 4 em `PreToolUse` e 1 em
`PostToolUse`" enquanto plugins/guardrails/hooks/hooks.json tinha 6 (o de
`SessionStart` não estava na conta). Número ao lado do registro envelhece calado no
primeiro hook novo (Artigo 9): a doc aponta o arquivo e nomeia todo evento que ele usa.
"""

import json
import os
import re
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUNTIME = os.path.join(RAIZ, "docs", "runtime.md")
HOOKS = os.path.join(RAIZ, "plugins", "guardrails", "hooks", "hooks.json")


def capitulo_guardrails():
    with open(RUNTIME, encoding="utf-8") as f:
        texto = f.read()
    m = re.search(r"^## \d+ · Guardrails.*?(?=^## |\Z)", texto, re.M | re.S)
    if not m:
        raise AssertionError("runtime.md perdeu o capítulo do Guardrails")
    return m.group(0)


class RuntimeGuardrailsSemContagemDeHooks(unittest.TestCase):
    def test_capitulo_do_guardrails_nao_crava_numero_de_hooks(self):
        cap = capitulo_guardrails()
        cravados = re.findall(r"\b\d+\s+(?:hooks?\b|em\s+`(?:Pre|Post)ToolUse`|em\s+`SessionStart`)", cap)
        self.assertEqual(cravados, [],
                         "o capítulo crava a contagem de hooks do guardrails: %r" % cravados)

    def test_capitulo_do_guardrails_nomeia_todo_evento_registrado(self):
        cap = capitulo_guardrails()
        with open(HOOKS, encoding="utf-8") as f:
            eventos = json.load(f)["hooks"].keys()
        faltam = [e for e in eventos if "`%s`" % e not in cap]
        self.assertEqual(faltam, [],
                         "evento registrado no hooks.json que o capítulo não nomeia: %r" % faltam)


if __name__ == "__main__":
    unittest.main()
