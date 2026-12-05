#!/usr/bin/env python3
"""Os parágrafos que 32bcbfd1 escreveu em texto corrido nos outros docs re-projetados viram lista.

Defeito (AUD-K61): a re-projeção de 2026-12-03 escreveu, em runtime.md, patterns.md,
data-stores.md e no índice .claude/CLAUDE.md, parágrafos de 750 a 2000 caracteres numa
linha só (ou 11 linhas seguidas) de informação técnica. `docs/quality-goals.md` pede que  (casa-ok: o caminho deste repositório é o assunto do teste)
informação técnica viaje em bullets. O fato continua inteiro, só muda de forma: frase de
abertura curta e lista. É o irmão do AUD-K60 (architecture.md).

Regra medida: cada parágrafo enumerado em ALVOS (arquivo + começo literal da frase de
abertura) existe e, como texto corrido, não passa de TETO_LINHAS linhas nem de
TETO_CARACTERES caracteres. O bloco "Três normalizações" de patterns.md e a seção A5a de
data-stores.md ficam de fora: têm forma travada por invariante própria.
"""

import os
import sys
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "scripts"))
from test_architecture_secoes_reprojetadas_sem_paragrafo_corrido import (  # noqa: E402
    paragrafos_corridos,
)

TETO_LINHAS = 7
TETO_CARACTERES = 700  # o mesmo "~700 caracteres" que o irmão de architecture.md usa

ALVOS = (
    ("docs/runtime.md", "**O id vira nome de arquivo, então é texto do repositório"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**Duas travas novas no pré-check (2026-11-11 e 2026-11-14).**"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**Lista de confiança — o gate não executa teste de repositório"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "`posttooluse-doc-read.sh` (PostToolUse, matcher `Read`) escreve"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**O \"uma vez por sessão\" mora numa pasta do USUÁRIO"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**Desde 2026-11-14 a etapa 1 pergunta a classe do repositório"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/patterns.md", "🔴 **Estado que mora DENTRO do projeto do usuário"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/patterns.md", "**Quarta aplicação, 2026-08-21 (pente fino)"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/patterns.md", "**Quinta aplicação, 2026-11-12: o temporário é compartilhado"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/patterns.md", "🔴 **O juiz aninhado roda SEM ferramentas"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/patterns.md", "Tudo é stdlib ou módulo-irmão do próprio plugin"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/patterns.md", "Forma repetida [confirmado em `doc_lint.py:main`"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/patterns.md", "🔴 **O corpo de um heredoc não é comando"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/patterns.md", "**Os kill-switches de hoje**"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/patterns.md", "Sem baseline os achados vivos são quase todos `R6`"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/data-stores.md", "**O sétimo chegou em 2026-08-21 e JÁ ESTÁ RASTREADO"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    (".claude/CLAUDE.md", "Marketplace **público** de plugins do Claude Code"),
    (".claude/CLAUDE.md", "Os diagramas de arquitetura vivem em três camadas"),
    (".claude/CLAUDE.md", "Grafo do marketplace em `graphify-out/`"),
    # AUD-K66: os blocos densos que sobraram fora dos alvos acima (4 linhas / 1900
    # caracteres no §7 de architecture.md; 900 caracteres numa linha nos dois README).
    ("docs/architecture.md", "O mapa de hoje, medido pelos comandos acima"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("README.md", "Code that is truly common lives in `_shared/`"),
    ("README.pt-BR.md", "Código realmente comum mora em `_shared/`"),
    # AUD-K72: o resto dos parágrafos densos (mais de 7 linhas ou 700 caracteres) dos
    # docs minerados e do índice. As tabelas HTML da vitrine dos README não são prosa.
    ("docs/runtime.md", "**Passo 0, desde 2026-08-02: o spec passa pela régua de form"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**Passo 0b2, desde 2026-08-09: o parecer do juiz de clareza "),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**Passo 0c, desde 2026-08-21: página que pede aprovação de D"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**Desde 2026-08-15 o plano é LIDO antes de a corrida acender"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**E desde esta rodada a pendência declarada deixou de ser a "),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**E desde 2026-08-21 o mesmo relatório passou a guardar o TI"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**Antes de decompor, a rodada 1 pergunta ao DISCO o que já p"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**O ponto de salvamento diz QUAL bloco fechou e grava só o q"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**A conferência final passou a rodar também na PARADA.**"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**Rodada limpa virou CANDIDATA a fecho: entre ela e o `built"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**E a lente E2E sem infra fecha DECLARADO, em vez de girar o"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**Onda estéril ENCERRA a corrida.**"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**O VIGIA DEIXOU DE MEDIR TEMPO — o script não tem relógio ("),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**A LEVA TAMBÉM TEM TETO, e o excedente é fila — não falha.*"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**O diagnóstico de tarefa-presa virou LAÇO, não parecer únic"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**A frente ganhou uma TERCEIRA pergunta, e ela roda fora da "),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**A medição de PROJETO saiu do julgamento de PLANO, e a fron"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**E a completude passou a contar só o que ainda está VIVO.**"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**A missão passou a se MEDIR ao fim, e a medição tem freio.*"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**A missão ganhou VIGÍLIA, e ela nasce e morre com o sinal d"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**E desde 2026-08-21 a seção de problemas do relatório deixo"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**E a rodada de autópsia não toca o projeto que audita — nem"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "🔴 **Três voltaram a nascer ligados em 2026-08-08, e os três "),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "⚠️ **Payload sem `session_id` LIBERA — o sentinela \"unknown\""),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**A recusa fala em cabeçalho + bullets desde 2026-08-21** (`"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "⚠️ **O total desta rodada CAIU, e a queda é informação, não "),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "O guard de busca: kill-switch `GRAPHIFY_GATE=0` antes do std"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "Até a v1.3.8 a regra era \"suíte viva no fim do turno é lixo "),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "⚠️ **O estado NASCE numa pasta NEUTRA — `~/.claude/andamento"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "⚠️ **O sinal tem TRÊS quem-apaga, e a terceira nasceu de cin"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "🔴 **E o quem-apaga (2) apagava missão VIVA — a assimetria se"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "⚠️ **E a barra anda DENTRO da onda.**"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**A trava do briefing contaminado (v0.5.0).**"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**A pergunta é do disco.**"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**A trava anti-medida deixou de ser só do juiz (v0.10.0).**"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**A abertura passou a recusar eixo-receita (v0.5.0).**"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**A missão sobrevive ao fim da sessão (v0.4.2).**"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "Campos da saída:"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**O bloco de lacuna PARA o preâmbulo.**"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**Desde 2026-08-15 a entrevista não faz mais pergunta em bra"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**E a etapa não fecha mais sem separar o que o dono decidiu "),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**A marca é a MESMA do shell, e é aí que o mecanismo se prov"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/runtime.md", "**A ida ao mapa da régua, dentro da skill `plan`, ganhou cob"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/patterns.md", "⚠️ **Fail-open MUDO é o único proibido — e isso vale também "),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/patterns.md", "✅ **A segunda não tinha conserto de código, e virou uma régu"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/patterns.md", "🔴 **E este par virou o exemplo mais limpo do §1.14 ao contrá"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/patterns.md", "⚠️ **\"Ligado ou desligado\" é pouco: o flag do scope-cop é te"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/patterns.md", "**A FORMA da recusa também é convenção desde 2026-08-21 (pen"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/patterns.md", "⚠️ **Quando os dois lados falam LINGUAGENS diferentes, \"uma "),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/patterns.md", "🔴 **E a divergência apareceu justamente onde o teste não olh"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/patterns.md", "O primeiro é o mais caro, e é o que o §1.7 já ensina com out"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/patterns.md", "⚠️ **A colheita do lixeiro no Windows tem causa medida e con"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/patterns.md", "O motivo é mecânico, não estético: quem cobra o formato é `p"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/patterns.md", "🔴 **O terceiro estreitamento apagou uma conferência inteira "),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/patterns.md", "🔴 **O veredito do juiz virou PÁGINA, e o `validate` impede q"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/patterns.md", "⚠️ **E o check varre o repositório INTEIRO, não o que está s"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/patterns.md", "✅ **A terceira forma da mesma régua: quando o que se repete "),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/patterns.md", "✅ **As três formas viraram premissa escrita, com cobrador — "),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/patterns.md", "**Desde 2026-08-10 o caminho de INSTALAÇÃO segue a mesma inv"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/patterns.md", "Quem avisa é `.claude/hooks/sessionstart-avisa-cadeia.sh`, u"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/patterns.md", "**Todo achado sai com o PAR DE CITAÇÕES — `who` que resolve "),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/patterns.md", "⚠️ **Harness de mutação cresce por MULTIPLICAÇÃO, e o teto d"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/patterns.md", "⚠️ **A suíte mede a FUNÇÃO, e o defeito mora na COSTURA — fo"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/patterns.md", "⚠️ **A disputa se conserta na CASA, não na ordem — e desde 2"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/patterns.md", "⚠️ **E instabilidade virou coisa MEDIDA, não impressão.**"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/architecture.md", "O problema, medido no cabeçalho: **`git branch --merged` men"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/architecture.md", "Campos da saída:"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/architecture.md", "⚠️ **Mas ausência deixou de ser rodapé: desde 2026-08-12 ela"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/architecture.md", "⚠️ **E o bloco não é só aviso: ele PARA a missão.**"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/architecture.md", "Um god node deste grafo merece leitura como sintoma, não com"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    ("docs/architecture.md", "`ferramentas_externas.itens` lista binários que **plugins de"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
    (".claude/CLAUDE.md", "**Quem cobra:** `scripts/public_repo_check.py` (checagem H d"),
    # AUD-K104: escapou dos ALVOS acima (953 caracteres numa linha só).
    ("docs/runtime.md", "**Virou gate em 2026-08-02, e barra a DERIVA, não o número.**"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
)

# AUD-C96: arquivos varridos INTEIROS, não só pelos começos de ALVOS. Hoje nenhum
# parágrafo corrido deles passa do teto, e o que nascer depois também não pode passar
# (ALVOS só enxerga o que já foi reescrito; um parágrafo novo ficava invisível).
# AUD-K104: o mesmo vale para os outros docs gerados — um parágrafo de runtime.md
# passou do teto sem estar em ALVOS. Os README ficam de fora (tabelas HTML da vitrine).
VARRIDOS_INTEIROS = ("docs/durability.md", ".claude/CLAUDE.md", "docs/runtime.md",  # casa-ok: teste deste repositório; o caminho é o dado do caso
                     "docs/patterns.md", "docs/architecture.md", "docs/data-stores.md")  # casa-ok: teste deste repositório; o caminho é o dado do caso


def medida(linhas, ancora):
    """(n_linhas, n_caracteres) do parágrafo corrido que abre com `ancora`, ou None."""
    for _sec, ini, n in paragrafos_corridos(linhas):
        if linhas[ini - 1].startswith(ancora):
            return n, sum(len(linhas[i - 1]) for i in range(ini, ini + n))
    return None


class DocsReprojetadosSemParagrafoCorrido(unittest.TestCase):
    def test_paragrafos_reprojetados_viraram_abertura_curta_e_lista(self):
        cache, defeitos = {}, []
        for arq, ancora in ALVOS:
            if arq not in cache:
                with open(os.path.join(RAIZ, arq), encoding="utf-8") as f:
                    cache[arq] = f.read().split("\n")
            m = medida(cache[arq], ancora)
            if m is None:
                defeitos.append("%s: abertura sumiu: %r" % (arq, ancora[:50]))
            elif m[0] > TETO_LINHAS or m[1] > TETO_CARACTERES:
                defeitos.append("%s: %r tem %d linhas / %d caracteres corridos"
                                % (arq, ancora[:50], m[0], m[1]))
        self.assertEqual(defeitos, [], "parágrafo corrido prolixo: %r" % defeitos)

    def test_durability_e_indice_sem_paragrafo_corrido_em_lugar_nenhum(self):
        defeitos = []
        for arq in VARRIDOS_INTEIROS:
            with open(os.path.join(RAIZ, arq), encoding="utf-8") as f:
                linhas = f.read().split("\n")
            for _sec, ini, n in paragrafos_corridos(linhas):
                c = sum(len(linhas[i - 1]) for i in range(ini, ini + n))
                if n > TETO_LINHAS or c > TETO_CARACTERES:
                    defeitos.append("%s:%d (%d linhas / %d caracteres)" % (arq, ini, n, c))
        self.assertEqual(defeitos, [], "parágrafo corrido prolixo: %r" % defeitos)

    def test_nenhum_alvo_cai_em_doc_autoral(self):
        """A régua vale só para doc minerado: doc autoral (authored-by) não é reescrito."""
        autorais = []
        for arq in sorted({a for a, _ in ALVOS} | set(VARRIDOS_INTEIROS)):
            with open(os.path.join(RAIZ, arq), encoding="utf-8") as f:
                linhas = f.read().split("\n")
            if linhas and linhas[0] == "---":
                topo = linhas[1:linhas.index("---", 1)]
                if any(l.startswith(("authored-by:", "status: approved")) for l in topo):
                    autorais.append(arq)
        self.assertEqual(autorais, [], "alvo em doc autoral: %r" % autorais)

    def test_a_medida_acusa_linha_longa_e_poupa_abertura_com_lista(self):
        longa = ["## x", "Abre " + "palavra " * 120]
        lista = ["## x", "Abre curta:", "- " + "palavra " * 120]
        self.assertGreater(medida(longa, "Abre")[1], TETO_CARACTERES)
        self.assertLessEqual(medida(lista, "Abre")[1], TETO_CARACTERES)


if __name__ == "__main__":
    unittest.main()
