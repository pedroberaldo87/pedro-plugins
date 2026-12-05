#!/usr/bin/env python3
"""patterns.md nomeia TODO ponto do doc-guard que troca barra invertida por barra.

Defeito (AUD-C11/F4): o parágrafo das "três normalizações" dizia que o guarda troca
`\\` por `/` só no `cwd` e no `tool_input.path`, mas o código troca também no laço do
monorepo, no destino do `cd` e em cada token do comando Bash. Quem lê a doc para mexer
no guarda tira um desses `tr` achando que não existe — e a busca no Windows volta a
ser negada ou liberada pela chave errada.

O teste amarra os dois lados: os pontos de troca do guarda (exceto o `$0` do diário,
que não entra em chave de caminho) têm que ser exatamente os conhecidos, e o parágrafo
tem que nomear cada um. Ponto novo no código sem entrar na doc deixa o teste vermelho.
"""

import os
import re
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUARDA = os.path.join(RAIZ, "plugins", "project-skills", "hooks", "pretooluse-doc-guard.sh")
PATTERNS = os.path.join(RAIZ, "docs", "patterns.md")

# variável que recebe a troca no guarda -> o que o parágrafo tem que dizer
PONTOS = {
    "CWD": "`cwd`",
    "P": "`tool_input.path`",
    "c": "laço do monorepo",
    "D": "destino do `cd`",
    "cand": "cada token",
}


def bloco_das_normalizacoes():
    """A linha que abre com 'Três normalizações' mais a lista colada nela (até a linha em branco)."""
    with open(PATTERNS, encoding="utf-8") as f:
        linhas = f.read().splitlines()
    for i, l in enumerate(linhas):
        if l.startswith("Três normalizações"):
            bloco = [l]
            for seg in linhas[i + 1:]:
                if not seg.strip():
                    break
                bloco.append(seg)
            return "\n".join(bloco)
    return ""


class PatternsNomeiaPontosDaBarraInvertida(unittest.TestCase):
    def test_normalizacoes_e_pontos_do_guarda_saem_em_lista_nao_em_texto_corrido(self):
        # AUD-K21: doc técnico em texto corrido esconde a informação. Cada normalização
        # é um item de lista, e cada ponto do guarda que troca a barra é um subitem.
        bloco = bloco_das_normalizacoes()
        linhas = bloco.splitlines()
        itens = [l for l in linhas if re.match(r"- ", l)]
        subitens = [l for l in linhas if re.match(r"\s{2,}- ", l)]
        self.assertEqual(len(itens), 3, "esperava 3 itens (uma normalização cada): %r" % itens)
        for desc in PONTOS.values():
            donos = [l for l in subitens if desc in l]
            self.assertEqual(len(donos), 1,
                             "o ponto %s do guarda tem que ser um subitem próprio" % desc)

    def test_paragrafo_das_normalizacoes_nomeia_todo_ponto_do_guarda_que_troca_barra(self):
        with open(GUARDA, encoding="utf-8") as f:
            guarda = f.read()
        achados = set()
        for linha in guarda.splitlines():
            # dois jeitos de trocar: `tr '\\' /` (fork) ou a expansão `${x//\\//}` do
            # bash, que o laço de tokens usa para não abrir um subshell por token (R2)
            if "tr '\\\\' /" not in linha and "//\\\\//}" not in linha:
                continue
            m = re.match(r"\s*(?:cand=|([A-Za-z_]+)=)", linha)
            self.assertIsNotNone(m, "linha com tr sem atribuição reconhecida: %r" % linha)
            var = m.group(1) or "cand"
            if var == "HJ_SELF":
                continue
            achados.add(var)
        self.assertEqual(achados, set(PONTOS),
                         "pontos de troca do guarda mudaram; atualize o parágrafo de "
                         "docs/patterns.md e este teste: %r" % sorted(achados))  # casa-ok: teste deste repositório; o caminho é o dado do caso

        paragrafo = bloco_das_normalizacoes()
        self.assertTrue(paragrafo, "parágrafo das três normalizações sumiu de patterns.md")
        trecho = paragrafo.split("`pretooluse-doc-guard.sh`", 1)[-1]
        faltam = [d for d in PONTOS.values() if d not in trecho]
        self.assertEqual(faltam, [],
                         "o parágrafo não nomeia estes pontos do guarda: %r" % faltam)


if __name__ == "__main__":
    unittest.main()
