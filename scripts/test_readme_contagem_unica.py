#!/usr/bin/env python3
"""Nos dois README, toda contagem é conferida pelo readme_counts_check ou não existe.

Defeito (AUD-K57): a mesma contagem aparecia repetida em vários pontos do README (o
rateio de skills por plugin no topo, de novo na abertura de 'Plugins', de novo no título
de project-skills) e a seção do código compartilhado cravava quantos arquivos-fonte há em
`_shared/` e em quantos plugins cada um vive. Só UMA das cópias era conferida; as outras
envelheciam caladas (o README dizia 32 arquivos-fonte quando já eram 33).

A regra: número de contagem no README só fica se cair dentro de uma afirmação que
`scripts/readme_counts_check.py` confere (AFIRMACOES). O resto vira texto sem número ou
o comando que o produz.
"""

import os
import re
import sys
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "scripts"))
import readme_counts_check as rcc  # noqa: E402

NUM_EN = (r"two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen"
          r"|sixteen|seventeen|eighteen|nineteen|twenty")
NUM_PT = (r"dois|duas|três|quatro|cinco|seis|sete|oito|nove|dez|onze|doze|treze|catorze"
          r"|quatorze|quinze|dezesseis|dezessete|dezoito|dezenove|vinte")

# O que conta como contagem do repositório (enumerado, não genérico): número seguido do
# substantivo contado, o "traz/ships N" do rateio de skills, e o "Um/One" que abria a
# lista dos desligados de fábrica.
CONTAGEM = {
    "en": [
        r"(?<!Step )\b(?:\d+|%s)\s+(?:independent\s+)?(?:plugins?|skills?|hooks|source files|copies"
        r"|destination folders|registrations|each)\b" % NUM_EN,
        r"\bships? (?:%s)\b" % NUM_EN,
        r"^One ships \*\*disabled",
        r"\b[A-Z][A-Za-z]+×\d+",
    ],
    "pt": [
        r"\b(?:\d+|%s)\s+(?:plugins?|skills?|hooks|arquivos-fonte|cópias|pastas de destino"
        r"|registros|cada)\b" % NUM_PT,
        r"\btraz(?:em)? (?:%s)\b" % NUM_PT,
        r"^Um vem \*\*desligado",
        r"\b[A-Z][A-Za-z]+×\d+",
    ],
}


def contagens_soltas(texto, lang):
    """(linha, trecho) de toda contagem fora das afirmações conferidas."""
    conferidas = []
    for af in rcc.AFIRMACOES:
        for m in re.finditer(rcc._padrao(af, lang), texto):
            conferidas.append(m.span())
    # AUD-K99: a coluna 'Eventos' da tabela de hooks ('PreToolUse×5') é conferida
    # linha a linha contra o hooks.json do plugin por _confere_tabela_de_hooks.
    for m in re.finditer(rcc.TABELA_HOOKS, texto, re.MULTILINE):
        conferidas.append(m.span(2))
    soltas = []
    for padrao in CONTAGEM[lang]:
        for m in re.finditer(padrao, texto, re.IGNORECASE | re.MULTILINE):
            if any(a <= m.start() and m.end() <= b for a, b in conferidas):
                continue
            soltas.append((texto.count("\n", 0, m.start()) + 1, m.group(0)))
    return sorted(soltas)


class ReadmeContagemUnica(unittest.TestCase):
    def test_toda_contagem_do_readme_e_uma_que_o_readme_counts_check_confere(self):
        for lang, caminho in (("en", rcc.README_EN), ("pt", rcc.README)):
            with open(caminho, encoding="utf-8") as f:
                texto = f.read()
            with self.subTest(readme=os.path.basename(caminho)):
                self.assertEqual(contagens_soltas(texto, lang), [],
                                 "contagem que ninguém confere em %s"
                                 % os.path.basename(caminho))

    def test_o_detector_pega_a_contagem_repetida(self):
        # Sanidade: sem isto, um padrão quebrado deixaria o teste de cima verde à toa.
        self.assertTrue(contagens_soltas("`visual` ships two\n", "en"))
        self.assertTrue(contagens_soltas("Um plugin só, **treze skills**\n", "pt"))
        self.assertTrue(contagens_soltas("São 32 arquivos-fonte em `_shared/`\n", "pt"))
        self.assertTrue(contagens_soltas("`visual` traz duas\n", "pt"))

    def test_contagem_antiga_recolocada_numa_copia_do_readme_fica_vermelha(self):
        # Mutação do plano A.6: as frases que o README já teve ('25 independent
        # plugins', 'Nineteen', 'Dezenove') voltando numa cópia em memória têm que
        # ser pegas — senão o teste de cima segue verde com a contagem de volta.
        mutacoes = {
            "en": ["It ships 25 independent plugins.", "Nineteen plugins register hooks.",
                   "`visual` ships nineteen"],
            "pt": ["Dezenove plugins registram hooks.", "`visual` traz dezenove"],
        }
        for lang, caminho in (("en", rcc.README_EN), ("pt", rcc.README)):
            with open(caminho, encoding="utf-8") as f:
                texto = f.read()
            for frase in mutacoes[lang]:
                with self.subTest(readme=os.path.basename(caminho), frase=frase):
                    self.assertTrue(contagens_soltas(texto + "\n" + frase + "\n", lang))

    def test_contagem_por_evento_da_tabela_de_hooks_e_conferida_contra_o_hooks_json(self):
        # AUD-K99: 'PreToolUse×5', 'SessionStart×2'... são contagem e ninguém conferia.
        # O detector tem que enxergar o '×N' fora da tabela, e a tabela tem que ser
        # conferida: trocar o ×4 do guardrails por ×3 numa cópia em memória reprova.
        self.assertTrue(contagens_soltas("O guardrails tem PreToolUse×5.\n", "pt"))
        self.assertTrue(contagens_soltas("guardrails has PreToolUse×5.\n", "en"))
        for lang, caminho in (("en", rcc.README_EN), ("pt", rcc.README)):
            with open(caminho, encoding="utf-8") as f:
                texto = f.read()
            with self.subTest(readme=os.path.basename(caminho)):
                achados, nm = [], []
                rcc._confere_tabela_de_hooks(texto, achados, nm, caminho)
                self.assertEqual((achados, nm), ([], []))
                self.assertIn("| `guardrails` | SessionStart · PreToolUse×4 ·", texto)
                mutado = texto.replace("| `guardrails` | SessionStart · PreToolUse×4 ·",
                                       "| `guardrails` | SessionStart · PreToolUse×3 ·")
                achados = []
                rcc._confere_tabela_de_hooks(mutado, achados, nm, caminho)
                self.assertEqual([a["afirmado"] for a in achados][:1],
                                 ["SessionStart · PreToolUse×3 · PostToolUse"])

    def test_descricao_do_marketplace_nao_crava_contagem(self):
        # AUD-C88: a descrição do catálogo é a primeira frase que quem instala lê e
        # nenhuma afirmação do readme_counts_check a confere. O pagina_de_apresentacao
        # só barra dígito; 'Nineteen plugins' por extenso passava.
        import json
        with open(os.path.join(RAIZ, ".claude-plugin", "marketplace.json"),
                  encoding="utf-8") as f:
            desc = json.load(f)["metadata"]["description"]
        self.assertEqual(contagens_soltas(desc, "en"), [],
                         "contagem cravada em metadata.description do marketplace.json")
        for mutada in ("Nineteen plugins for session continuity.",
                       "24 plugins for session continuity."):
            with self.subTest(mutada=mutada):
                self.assertTrue(contagens_soltas(mutada, "en"))


if __name__ == "__main__":
    unittest.main()
