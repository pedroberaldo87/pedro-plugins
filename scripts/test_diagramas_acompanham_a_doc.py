#!/usr/bin/env python3
"""Os diagramas de docs/fluxos/ acompanham a doc curada (passo 2b do /doc-touch).  (casa-ok: o caminho deste repositório é o assunto do teste)

Defeito (AUD-K33/K39): o organismo.html dizia "plugins/ (23)", "23 entradas" e "Marketplace
público de 23 plugins" enquanto o catálogo tinha 26, e o capítulo 25 de runtime.md
(pr-externo) entrou sem o fluxo-<slug>.html dele. Diagrama que crava contagem envelhece
calado no primeiro plugin novo (Artigo 9); capítulo novo sem desenho é a camada visual
defasada que o capítulo 24 de runtime.md existe para evitar.
"""

import glob
import html
import json
import os
import re
import subprocess
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FLUXOS = os.path.join(RAIZ, "docs", "fluxos")
RUNTIME = os.path.join(RAIZ, "docs", "runtime.md")
# Os capítulos de runtime.md até o 24 nasceram antes de o diagrama virar documento
# (capítulo 24); daqui em diante todo capítulo novo nasce com o fluxo-<slug>.html dele.
PRIMEIRO_CAPITULO_COM_DIAGRAMA = 25

CONTAGEM = re.compile(
    r"(?<![-\w])\d+\s+(?:plugins?|entradas|arquivos-fonte|fam[ií]lias|c[oó]pias|pastas|skills|"
    r"diret[oó]rios|plugins com hooks)\b|plugins/\s*\(\d+\)")


def texto_visivel(caminho):
    with open(caminho, encoding="utf-8") as f:
        h = f.read()
    partes = re.findall(r'data-node-(?:label|sublabel|tag)="([^"]*)"', h)
    partes += re.findall(r'data-edge-label="([^"]*)"', h)
    partes += re.findall(r'<p class="subtitle">(.*?)</p>', h, re.S)
    partes += re.findall(r'<li>(.*?)</li>', h, re.S)
    partes += re.findall(r'<h1>(.*?)</h1>', h, re.S)
    return [html.unescape(p) for p in partes]


def h1(caminho):
    with open(caminho, encoding="utf-8") as f:
        m = re.search(r"<h1>(.*?)</h1>", f.read(), re.S)
    return html.unescape(m.group(1)).strip() if m else ""


class DiagramasAcompanhamADoc(unittest.TestCase):
    def test_organismo_nao_crava_contagem_que_envelhece(self):
        cravados = [p for p in texto_visivel(os.path.join(FLUXOS, "organismo.html"))
                    if CONTAGEM.search(p)]
        self.assertEqual(cravados, [],
                         "o organismo crava contagem de plugins/arquivos: %r" % cravados)

    def test_organismo_tem_o_no_do_catalogo(self):
        caminho = os.path.join(FLUXOS, "organismo.html")
        with open(caminho, encoding="utf-8") as f:
            self.assertIn('data-node-label="marketplace.json"', f.read())
        with open(os.path.join(RAIZ, ".claude-plugin", "marketplace.json")) as f:
            self.assertTrue(json.load(f)["plugins"])

    def test_capitulo_novo_de_runtime_tem_o_fluxo_dele(self):
        with open(RUNTIME, encoding="utf-8") as f:
            caps = re.findall(r"^## (\d+) · (.+)$", f.read(), re.M)
        titulos = {h1(p) for p in glob.glob(os.path.join(FLUXOS, "fluxo-*.html"))}
        faltando = []
        for num, titulo in caps:
            if int(num) < PRIMEIRO_CAPITULO_COM_DIAGRAMA:
                continue
            limpo = titulo.replace("`", "").strip()
            if limpo not in titulos:
                faltando.append("%s · %s" % (num, limpo))
        self.assertEqual(faltando, [],
                         "capítulo de runtime.md sem fluxo-<slug>.html com o mesmo título "
                         "em docs/fluxos/: %r" % faltando)  # casa-ok: teste deste repositório; o caminho é o dado do caso

    def test_fluxo_de_capitulo_novo_esta_no_indice_do_git(self):
        """O glob acima lê o disco; o CI lê o checkout. Fluxo fora do índice passa aqui e
        some no clone (AUD-K103: fluxo-trava-pr-externo.html estava untracked)."""
        with open(RUNTIME, encoding="utf-8") as f:
            caps = re.findall(r"^## (\d+) · (.+)$", f.read(), re.M)
        exigidos = {t.replace("`", "").strip() for n, t in caps
                    if int(n) >= PRIMEIRO_CAPITULO_COM_DIAGRAMA}
        fora = []
        for p in sorted(glob.glob(os.path.join(FLUXOS, "fluxo-*.html"))):
            if h1(p) not in exigidos:
                continue
            rel = os.path.relpath(p, RAIZ)
            r = subprocess.run(["git", "ls-files", "--error-unmatch", rel], cwd=RAIZ,
                               capture_output=True, text=True, start_new_session=True, stdin=subprocess.DEVNULL)
            if r.returncode != 0:
                fora.append(rel)
        self.assertEqual(fora, [], "fluxo de capítulo de runtime.md fora do índice do git "
                         "(o CI não o vê): %r" % fora)


if __name__ == "__main__":
    unittest.main()
