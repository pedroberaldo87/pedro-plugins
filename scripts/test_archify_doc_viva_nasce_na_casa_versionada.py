#!/usr/bin/env python3
"""A documentação viva do archify (organismo, app-, fluxo-) nasce na casa VERSIONADA.

Defeito (AUD-K47): a seção "Onde o arquivo mora" da skill archify mandava TODO diagrama
para `resolve-dir.sh "$PWD" archify` (`.claude/archify/`, pasta de sessão gitignorada),
inclusive organismo/app-/fluxo-. A decisão do dono (2026-08-13) pôs essas três camadas
na casa versionada da doc; `.claude/archify/` ficou só para o diagrama avulso de sessão.

Defeito (R1): a receita seguinte, `resolve-dir.sh "$PWD" docs/fluxos`, também errava o  (casa-ok: o caminho deste repositório é o assunto do teste)
alvo — o resolve-dir sempre monta `<raiz>/.claude/<subdir>`, então o diagrama vivo caía
numa pasta que não é a casa da doc. Este teste não confere o TEXTO da receita: ele RODA
a receita da linha 'Documentação viva' num repositório temporário com a doc em `docs/`
e exige que o destino seja `<raiz>/docs/fluxos`.
"""

import os
import re
import subprocess
import sys
import tempfile
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "_shared"))
from bash_posix import bash_posix  # noqa: E402

PASTA_SKILL = os.path.join(RAIZ, "plugins", "archify", "skills", "archify")
# Dentro do comando de shell o caminho vai com barra normal: no Windows a invertida
# chegaria ao bash como texto, e o Git Bash aceita `D:/…` sem conversão.
PASTA_SKILL_SH = PASTA_SKILL.replace(os.sep, "/")


def bash_ou_pula(caso):
    """O bash que RODA (no Windows o do PATH é o lançador do WSL, que responde em UTF-16)."""
    bash = bash_posix()
    if bash is None:
        caso.skipTest("nenhum bash funcional nesta máquina: a receita é um comando de shell")
    return bash
SKILL = os.path.join(PASTA_SKILL, "SKILL.md")


def secao(texto, titulo):
    m = re.search(r"^## " + re.escape(titulo) + r"\n(.*?)(?=^## )", texto, re.S | re.M)
    return m.group(1) if m else ""


def linhas_da_tabela():
    with open(SKILL, encoding="utf-8") as f:
        texto = f.read()
    s = secao(texto, "Onde o arquivo mora, e como ele se chama")
    return s, s.splitlines()


def receita_do_destino(linha):
    """O primeiro trecho de código da coluna Destino (segunda célula da tabela)."""
    celulas = linha.split("|")
    m = re.search(r"`([^`]+)`", celulas[2])
    return m.group(1) if m else ""


def roda_receita(bash, receita, cwd):
    comando = receita.replace("<pasta desta skill>", PASTA_SKILL_SH)
    env = dict(os.environ)
    env["PATH"] = PASTA_SKILL + os.pathsep + env.get("PATH", "")
    r = subprocess.run([bash, "-c", comando], cwd=cwd, env=env,
                       capture_output=True, text=True, timeout=30, stdin=subprocess.DEVNULL, start_new_session=True)
    saida = r.stdout.strip().splitlines()
    return (saida[-1] if saida else ""), r


class ArchifyDocVivaNaCasaVersionada(unittest.TestCase):
    def test_documentacao_viva_resolve_pela_casa_da_doc_e_avulso_resolve_archify(self):
        s, linhas = linhas_da_tabela()
        self.assertTrue(s, "seção 'Onde o arquivo mora' sumiu da skill archify")
        self.assertNotIn("Destino sempre pelo passo 0", s,
                         "a skill manda TODO diagrama para .claude/archify/, "
                         "inclusive organismo/app-/fluxo-")
        viva = [ln for ln in linhas if "Documentação viva" in ln]
        avulso = [ln for ln in linhas if "**Avulso**" in ln]
        self.assertEqual(len(viva), 1, "linha 'Documentação viva' da tabela")
        self.assertEqual(len(avulso), 1, "linha 'Avulso' da tabela")
        self.assertIn('resolve-dir.sh "$PWD" archify', avulso[0],
                      "diagrama avulso continua em .claude/archify/")

    def test_receita_da_documentacao_viva_rodada_num_repo_com_doc_em_docs_da_docs_fluxos(self):
        _, linhas = linhas_da_tabela()
        viva = [ln for ln in linhas if "Documentação viva" in ln]
        self.assertEqual(len(viva), 1, "linha 'Documentação viva' da tabela")
        receita = receita_do_destino(viva[0])
        self.assertTrue(receita, "a coluna Destino da documentação viva perdeu a receita")
        bash = bash_ou_pula(self)
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(["git", "init", "-q", tmp], check=True,
                           capture_output=True, start_new_session=True, stdin=subprocess.DEVNULL)
            os.makedirs(os.path.join(tmp, "docs"))
            with open(os.path.join(tmp, "docs", "architecture.md"), "w",
                      encoding="utf-8") as f:
                f.write("---\nproject: x\n---\n# arquitetura\n")
            destino, r = roda_receita(bash, receita, tmp)
            esperado = os.path.realpath(os.path.join(tmp, "docs", "fluxos"))
            self.assertTrue(destino, "a receita não imprimiu destino: %r" % (r.stderr,))
            self.assertEqual(os.path.realpath(destino), esperado,
                             "documentação viva tem que nascer em <raiz>/docs/fluxos "
                             "(casa da doc), não em %r" % destino)


class ArchifyContaOsFluxosNaCasaDaDoc(unittest.TestCase):
    """AUD-K78: o passo 'Função principal' contava os fluxos em `.claude/docs/runtime.md`  (casa-ok: o caminho deste repositório é o assunto do teste)
    cravado — num projeto com a doc em `docs/` o grep não acha o arquivo e a camada de
    fluxo nunca nasce."""

    def test_receita_de_contar_fluxos_rodada_num_repo_com_doc_em_docs_conta_os_capitulos(self):
        with open(SKILL, encoding="utf-8") as f:
            texto = f.read()
        self.assertNotIn(".claude/docs/runtime.md", texto)  # casa-ok: teste deste repositório; o caminho é o dado do caso
        linhas = [ln for ln in texto.splitlines()
                  if ln.startswith("grep -c '^## '") and "runtime.md" in ln]
        self.assertEqual(len(linhas), 1, "a receita de contar fluxos sumiu ou duplicou")
        receita = linhas[0].split("  # ")[0].replace("<pasta desta skill>", PASTA_SKILL_SH)
        bash = bash_ou_pula(self)
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(["git", "init", "-q", tmp], check=True,
                           capture_output=True, start_new_session=True, stdin=subprocess.DEVNULL)
            os.makedirs(os.path.join(tmp, "docs"))
            with open(os.path.join(tmp, "docs", "runtime.md"), "w", encoding="utf-8") as f:
                f.write("---\nproject: x\n---\n## 1 · a\n## 2 · b\n")
            r = subprocess.run([bash, "-c", receita], cwd=tmp, capture_output=True,
                               text=True, timeout=30, start_new_session=True, stdin=subprocess.DEVNULL)
            self.assertEqual(r.stdout.strip(), "2", "stderr: %r" % r.stderr)


if __name__ == "__main__":
    unittest.main()
