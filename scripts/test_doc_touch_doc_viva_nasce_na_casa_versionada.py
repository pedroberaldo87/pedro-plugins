#!/usr/bin/env python3
"""O passo 2b do /doc-touch re-renderiza os diagramas vivos na pasta fluxos da casa da doc.

Defeito (R1): a receita do passo 2b era `resolve-dir.sh "$PWD" docs/fluxos`, e o  (casa-ok: o caminho deste repositório é o assunto do teste)
resolve-dir sempre monta `<raiz>/.claude/<subdir>` — o diagrama vivo caía numa pasta
que não é a casa da doc, enquanto a skill archify já perguntava ao `casa_da_doc`.
Este teste não confere o TEXTO da receita: ele RODA a linha `FLUXOS_DIR=` do passo 2b
num repositório temporário com a doc em `docs/` e exige `<raiz>/docs/fluxos`.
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

SKILL = os.path.join(RAIZ, "plugins", "project-skills", "skills", "doc-touch", "SKILL.md")
PLUGIN_ARCHIFY = os.path.join(RAIZ, "plugins", "archify")


def bash_ou_pula(caso):
    """O bash que RODA (no Windows o do PATH é o lançador do WSL, que responde em UTF-16)."""
    bash = bash_posix()
    if bash is None:
        caso.skipTest("nenhum bash funcional nesta máquina: a receita é um comando de shell")
    return bash


def passo_2b():
    with open(SKILL, encoding="utf-8") as f:
        texto = f.read()
    m = re.search(r"^### 2b .*?(?=^### )", texto, re.S | re.M)
    return m.group(0) if m else ""


def receita_fluxos_dir(secao):
    linhas = [ln for ln in secao.splitlines() if ln.startswith("FLUXOS_DIR=")]
    return linhas


class DocTouchDocVivaNaCasaVersionada(unittest.TestCase):
    def test_receita_do_passo_2b_rodada_num_repo_com_doc_em_docs_da_docs_fluxos(self):
        secao = passo_2b()
        self.assertTrue(secao, "o passo 2b sumiu do doc-touch")
        linhas = receita_fluxos_dir(secao)
        self.assertEqual(len(linhas), 1, "o passo 2b precisa de UMA linha FLUXOS_DIR=")
        # barra normal dentro do comando: a invertida do Windows chegaria ao bash como texto
        receita = linhas[0].replace("<plugin archify>", PLUGIN_ARCHIFY.replace(os.sep, "/"))
        bash = bash_ou_pula(self)
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(["git", "init", "-q", tmp], check=True,
                           capture_output=True, start_new_session=True, stdin=subprocess.DEVNULL)
            os.makedirs(os.path.join(tmp, "docs"))
            with open(os.path.join(tmp, "docs", "architecture.md"), "w",
                      encoding="utf-8") as f:
                f.write("---\nproject: x\n---\n# arquitetura\n")
            r = subprocess.run([bash, "-c", receita + '\nprintf "%s\\n" "$FLUXOS_DIR"'],
                               cwd=tmp, capture_output=True, text=True, timeout=30,
                               start_new_session=True, stdin=subprocess.DEVNULL)
            saida = r.stdout.strip().splitlines()
            destino = saida[-1] if saida else ""
            self.assertTrue(destino, "a receita não imprimiu destino: %r" % (r.stderr,))
            self.assertEqual(os.path.realpath(destino),
                             os.path.realpath(os.path.join(tmp, "docs", "fluxos")),
                             "diagrama vivo tem que nascer em <raiz>/docs/fluxos "
                             "(casa da doc), não em %r" % destino)

    def test_prosa_do_passo_2b_nao_crava_a_casa_velha_dos_fluxos(self):
        secao = passo_2b()
        self.assertNotIn(".claude/docs/fluxos", secao,  # casa-ok: teste deste repositório; o caminho é o dado do caso
                         "o passo 2b ainda manda o diagrama para a casa velha")
        self.assertNotIn('resolve-dir.sh "$PWD" docs/fluxos', secao)  # casa-ok: teste deste repositório; o caminho é o dado do caso


def passo_5():
    with open(SKILL, encoding="utf-8") as f:
        texto = f.read()
    m = re.search(r"^### 5 .*?(?=^## )", texto, re.S | re.M)
    return m.group(0) if m else ""


def receita_do_primeiro_commit(secao):
    """O bloco bash do passo 5 até o `git commit` do 1º commit (exclusive)."""
    m = re.search(r"```bash\n(.*?)```", secao, re.S)
    if not m:
        return ""
    linhas = []
    for ln in m.group(1).splitlines():
        if ln.startswith("git commit"):
            break
        linhas.append(ln)
    return "\n".join(linhas)


class DocTouchCommitLevaDocEDiagramaDaCasaDaDoc(unittest.TestCase):
    """AUD-K78: o `git add` do passo 5 cravava `.claude/docs/<tocados>` e um  (casa-ok: o caminho deste repositório é o assunto do teste)
    `<casa da doc>` nunca definido. Num projeto com a doc em `docs/`, o caminho
    inexistente faz o `git add` sair 128 e recusar o comando INTEIRO — o diagrama
    re-renderizado no passo 2b nunca chegava ao commit."""

    def test_primeiro_commit_do_passo_5_rodado_num_repo_com_doc_em_docs_leva_doc_e_diagrama(self):
        secao = passo_5()
        self.assertTrue(secao, "o passo 5 sumiu do doc-touch")
        receita = receita_do_primeiro_commit(secao)
        self.assertIn("git add", receita)
        receita = (receita.replace("<arquivos tocados>", "")
                   .replace("<re-renderizados>", "organismo.html")
                   .replace("<tocados>", "architecture.md"))
        self.assertNotIn("<", receita.replace("<<", ""),
                         "placeholder sem definição na receita: %r" % receita)
        bash = bash_ou_pula(self)
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(["git", "init", "-q", tmp], check=True,
                           capture_output=True, start_new_session=True, stdin=subprocess.DEVNULL)
            for rel, corpo in (("docs/architecture.md", "---\nproject: x\n---\n# a\n"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
                               ("docs/fluxos/organismo.html", "<html></html>\n"),  # casa-ok: teste deste repositório; o caminho é o dado do caso
                               (".claude/.project-doc/findings.jsonl", "{}\n"),
                               ("graphify-out/graph.json", "{}\n")):
                os.makedirs(os.path.dirname(os.path.join(tmp, rel)), exist_ok=True)
                with open(os.path.join(tmp, rel), "w", encoding="utf-8") as f:
                    f.write(corpo)
            amb = dict(os.environ,
                       CLAUDE_PLUGIN_ROOT=os.path.join(RAIZ, "plugins", "project-skills"))
            r = subprocess.run([bash, "-c", "set -e\n" + receita], cwd=tmp, env=amb,
                               capture_output=True, text=True, timeout=30,
                               start_new_session=True, stdin=subprocess.DEVNULL)
            self.assertEqual(r.returncode, 0, "a receita do 1º commit falhou: %r" % r.stderr)
            staged = subprocess.run(["git", "diff", "--cached", "--name-only"], cwd=tmp,
                                    capture_output=True, text=True,
                                    start_new_session=True, stdin=subprocess.DEVNULL).stdout.split()
            self.assertIn("docs/architecture.md", staged)  # casa-ok: teste deste repositório; o caminho é o dado do caso
            self.assertIn("docs/fluxos/organismo.html", staged,  # casa-ok: teste deste repositório; o caminho é o dado do caso
                          "o diagrama re-renderizado no 2b não chegou ao commit")

    def test_passo_5_nao_crava_a_casa_velha_nem_placeholder_sem_dono(self):
        secao = passo_5()
        self.assertNotIn(".claude/docs/<tocados>", secao)  # casa-ok: teste deste repositório; o caminho é o dado do caso
        self.assertNotIn("<casa da doc>", secao)
        self.assertIn('"$FLUXOS_DIR/<re-renderizados>"', secao)


if __name__ == "__main__":
    unittest.main()
