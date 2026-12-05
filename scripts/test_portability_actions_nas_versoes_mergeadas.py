#!/usr/bin/env python3
"""A esteira de portabilidade não volta para trás nas actions que os PRs #34 e #35 subiram.

Defeito (AUD-C54): os PRs #34 (actions/setup-python 5.6.0 -> 7.1.0) e #35
(actions/checkout 4.4.0 -> 7.0.1) foram mergeados, mas nada travava o que eles
entregaram — uma edição de `portability.yml` podia devolver a action velha (ou tirar o
Windows da matriz) e a esteira seguiria verde sem medir o que os PRs mediram. Prova de
que as versões novas rodam no Windows: run 47444736850 (push d73095a9), job
`checks (windows-latest)` com conclusão success.

Regra: em `.github/workflows/portability.yml`, `actions/checkout` >= 7.0.1 e
`actions/setup-python` >= 7.1.0 (pela tag do comentário ao lado do SHA, ou pela própria
referência), e a matriz de push/PR contém `windows-latest`.
"""

import os
import re
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORKFLOW = os.path.join(RAIZ, ".github", "workflows", "portability.yml")

MINIMO = {"actions/checkout": (7, 0, 1), "actions/setup-python": (7, 1, 0)}


def _versao(txt):
    m = re.match(r"v?(\d+)(?:\.(\d+))?(?:\.(\d+))?$", txt.strip())
    if not m:
        return None
    return tuple(int(x or 0) for x in m.groups())


def defeitos(texto):
    """Lista o que viola a regra; vazia = conforme."""
    achados = []
    for action, minimo in MINIMO.items():
        usos = re.findall(r"uses:\s*" + re.escape(action) + r"@(\S+)(?:\s*#\s*(\S+))?", texto)
        if not usos:
            achados.append("%s-ausente" % action)
            continue
        for ref, tag in usos:
            v = _versao(tag) if tag else _versao(ref)
            if v is None or v < minimo:
                achados.append("%s-abaixo-de-%s" % (action, ".".join(map(str, minimo))))
    m = re.search(r"os:\s*\$\{\{.*?fromJSON\('(\[[^']*\])'\)", texto, re.S)
    if not m or '"windows-latest"' not in m.group(1):
        achados.append("matriz-sem-windows")
    return achados


class PortabilityActionsNasVersoesMergeadas(unittest.TestCase):
    def test_portability_usa_checkout_e_setup_python_dos_prs_mergeados_com_windows(self):
        with open(WORKFLOW, encoding="utf-8") as f:
            texto = f.read()
        self.assertEqual(defeitos(texto), [])

    def test_versao_velha_ou_matriz_sem_windows_fica_vermelha(self):
        with open(WORKFLOW, encoding="utf-8") as f:
            texto = f.read()
        velho = texto.replace("# v7.0.1", "# v4.4.0")
        self.assertIn("actions/checkout-abaixo-de-7.0.1", defeitos(velho))
        velho = texto.replace("# v7.1.0", "# v5.6.0")
        self.assertIn("actions/setup-python-abaixo-de-7.1.0", defeitos(velho))
        sem_win = texto.replace(',"windows-latest"]', "]")
        self.assertIn("matriz-sem-windows", defeitos(sem_win))


if __name__ == "__main__":
    unittest.main()
