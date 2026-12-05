#!/usr/bin/env python3
"""Limite aceito escrito pelo laço de revisão não vale como anistia sem o dono.

Defeito (AUD-K71): o Artigo 14 da constituição diz que achado acima do piso só
escapa do conserto por uma porta, a ratificação do dono ("o laço propõe; quem
anistia é quem paga a conta"). O laço gravou em .claude/limites-aceitos.md uma
seção com "Por que é limite e não conserto" citando o próprio achado (AUD-K67),
sem ratificação, e ela passava a valer como anistia.

Regra cobrada: toda seção de .claude/limites-aceitos.md que cita um achado do laço
(id `AUD-...`) ou carrega a marca "Ratificado pelo dono em AAAA-MM-DD", ou carrega
"PENDENTE DE RATIFICAÇÃO DO DONO" junto da frase "não vale como anistia".
"""

import os
import re
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIMITES = os.path.join(RAIZ, ".claude", "limites-aceitos.md")

ACHADO_DO_LACO = re.compile(r"\bAUD-[A-Z0-9]+\b")
RATIFICADO = re.compile(r"Ratificado pelo dono em \d{4}-\d{2}-\d{2}")
PENDENTE = "PENDENTE DE RATIFICAÇÃO DO DONO"
SEM_ANISTIA = "não vale como anistia"


def secoes(texto):
    """[(titulo, corpo)] de cada '## ' do arquivo."""
    partes = re.split(r"^## ", texto, flags=re.M)
    out = []
    for p in partes[1:]:
        titulo, _, corpo = p.partition("\n")
        out.append((titulo.strip(), corpo))
    return out


def defeitos(texto):
    falta = []
    for titulo, corpo in secoes(texto):
        if not ACHADO_DO_LACO.search(corpo):
            continue
        if RATIFICADO.search(corpo):
            continue
        if PENDENTE not in corpo or SEM_ANISTIA not in corpo:
            falta.append(titulo)
    return falta


class LimiteDoLacoSemRatificacao(unittest.TestCase):
    def test_limite_escrito_pelo_laco_fica_pendente_ate_o_dono_ratificar(self):
        with open(LIMITES, encoding="utf-8") as f:
            texto = f.read()
        self.assertEqual(defeitos(texto), [],
                         "seção escrita pelo laço valendo como anistia sem o dono")

    def test_secao_do_laco_sem_marca_e_acusada(self):
        texto = "## X\n\nMedido (AUD-Z1).\n\n**Por que é limite e não conserto:** y.\n"
        self.assertEqual(defeitos(texto), ["X"])

    def test_secao_ratificada_ou_pendente_passa(self):
        ok1 = "## A\n\nAUD-Z1. Ratificado pelo dono em 2026-12-05.\n"
        ok2 = "## B\n\nAUD-Z1. **%s** — %s.\n" % (PENDENTE, SEM_ANISTIA)
        self.assertEqual(defeitos(ok1 + ok2), [])


if __name__ == "__main__":
    unittest.main()
