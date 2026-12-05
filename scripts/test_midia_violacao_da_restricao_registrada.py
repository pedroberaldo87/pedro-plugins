#!/usr/bin/env python3
"""A restrição 'geração de mídia pergunta provedor e teto de crédito' está MEDIDA.

Defeito (AUD-K67): docs/constraints.md declara, como restrição dura, que provedor e  (casa-ok: o caminho deste repositório é o assunto do teste)
teto de crédito são perguntados no início de TODA rodada que gera imagem ou vídeo.
Na geração da capa do README (sessão 1ab31c3a) o teto nunca foi perguntado e a troca
Higgsfield -> Codex, por falta de crédito, foi feita sem pergunta. Nada registrava
isso: o item seguia como se cumprido.

A medição é só LEITURA, nunca geração de mídia:
  1. .claude/limites-aceitos.md tem a seção que registra o item como VIOLADO no
     passado, com a prova (sessão + linhas) e o débito declarado.
  2. docs/constraints.md (acordo aprovado) continua com o item e não é tocado.  (casa-ok: o caminho deste repositório é o assunto do teste)
  3. Se a transcrição da sessão existe nesta máquina, as linhas citadas dizem o
     que a seção afirma. Sem a transcrição (CI, outra máquina) essa parte é pulada,
     porque registro de trabalho não sobe para o git.
"""

import glob
import json
import os
import re
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIMITES = os.path.join(RAIZ, ".claude", "limites-aceitos.md")
CONSTRAINTS = os.path.join(RAIZ, "docs", "constraints.md")
SESSAO = "1ab31c3a"
# Linhas da transcrição contadas a partir de zero (a do `sed -n` é esta + 1).
LINHAS = (354, 535, 542, 557)
TITULO = "## Geração de mídia sem perguntar provedor e teto"


def secao(texto, titulo):
    """O corpo da seção que começa em `titulo`, até o próximo '## ' ou o fim."""
    i = texto.find(titulo)
    if i < 0:
        return None
    resto = texto[i + len(titulo):]
    j = resto.find("\n## ")
    return resto if j < 0 else resto[:j]


def defeitos_do_registro(texto):
    """Lista do que falta na seção do registro; vazia quando a medição está lá."""
    corpo = secao(texto, TITULO)
    if corpo is None:
        return ["secao-ausente"]
    falta = []
    if "VIOLADO" not in corpo:
        falta.append("sem-veredito-VIOLADO")
    if SESSAO not in corpo:
        falta.append("sem-sessao")
    for n in LINHAS:
        if not re.search(r"\b%d\b" % n, corpo):
            falta.append("sem-linha-%d" % n)
    for palavra in ("Higgsfield", "Codex", "teto"):
        if palavra not in corpo:
            falta.append("sem-" + palavra)
    if "O que revoga" not in corpo:
        falta.append("sem-condicao-de-revogacao")
    if "nenhuma mídia" not in corpo.lower():
        falta.append("sem-declarar-que-a-medicao-nao-gera-midia")
    return falta


def transcricao():
    padrao = os.path.expanduser("~/.claude/projects/*/%s*.jsonl" % SESSAO)
    achados = sorted(glob.glob(padrao))
    return achados[0] if achados else None


def textos(linha):
    """Texto visível de uma linha do jsonl: fala, chamada de ferramenta, resultado."""
    try:
        d = json.loads(linha)
    except ValueError:
        return ""
    c = (d.get("message") or {}).get("content")
    if isinstance(c, str):
        return c
    partes = []
    for b in c or []:
        if b.get("type") == "text":
            partes.append(b.get("text", ""))
        elif b.get("type") == "tool_use":
            partes.append(json.dumps(b.get("input"), ensure_ascii=False))
    return " ".join(partes)


class RestricaoDeMidiaMedida(unittest.TestCase):

    def test_o_item_de_midia_esta_registrado_como_violado_com_prova_e_debito(self):
        with open(LIMITES, encoding="utf-8") as f:
            self.assertEqual(defeitos_do_registro(f.read()), [])

    def test_registro_sem_a_secao_fica_vermelho(self):
        self.assertEqual(defeitos_do_registro("# Limites aceitos\n"), ["secao-ausente"])

    def test_registro_sem_o_veredito_fica_vermelho(self):
        with open(LIMITES, encoding="utf-8") as f:
            texto = f.read().replace("VIOLADO", "cumprido")
        self.assertIn("sem-veredito-VIOLADO", defeitos_do_registro(texto))

    def test_o_acordo_aprovado_continua_com_o_item_e_aprovado(self):
        with open(CONSTRAINTS, encoding="utf-8") as f:
            texto = f.read()
        self.assertRegex(texto, r"(?m)^status: approved$")
        self.assertIn("provedor e teto de crédito são perguntados", texto)

    def test_as_linhas_citadas_dizem_o_que_o_registro_afirma(self):
        arq = transcricao()
        if not arq:
            self.skipTest("transcrição da sessão %s ausente nesta máquina" % SESSAO)
        with open(arq, encoding="utf-8") as f:
            linhas = f.readlines()
        # 354: a única pergunta ao dono antes da geração (formato), sem teto.
        self.assertIn('"questions"', textos(linhas[354]))
        # 535: o custo da capa consultado, sem perguntar teto.
        self.assertIn("generate cost", textos(linhas[535]))
        # 542: a troca Higgsfield -> Codex anunciada, não perguntada.
        t542 = textos(linhas[542])
        self.assertIn("Higgsfield", t542)
        self.assertIn("Codex", t542)
        # 557: as gerações disparadas no Codex.
        self.assertIn("codex exec", textos(linhas[557]))
        # Entre a pergunta e o disparo, nenhuma pergunta sobre teto/crédito/provedor.
        for i in range(354, 558):
            d = linhas[i]
            if '"AskUserQuestion"' in d:
                self.assertNotRegex(textos(d).lower(), r"teto|crédito|credit|provedor")


if __name__ == "__main__":
    unittest.main()
