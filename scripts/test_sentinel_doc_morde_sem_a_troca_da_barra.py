#!/usr/bin/env python3
"""test_sentinel_doc_morde_sem_a_troca_da_barra.py — os casos 9-16 de
scripts/test_sentinel_doc.sh só valem se ficam VERMELHOS quando a troca de barra
invertida (ou o reconhecimento de C:/ como caminho absoluto) some do código.

Cada mutação abaixo tira UM ponto de normalização de posttooluse-doc-read.sh ou de
pretooluse-doc-guard.sh, numa cópia temporária do plugin, e roda test_sentinel_doc.sh
contra a cópia. Sem mutação a suíte tem que sair verde; com cada mutação, vermelha.
A árvore real nunca é tocada.

Mutante equivalente, fora da lista de propósito: o `c=$(printf '%s' "$c" | tr '\\\\' /)`
do laço do monorepo. Todo candidato que chega ao laço já passou por uma troca antes
(CWD, tool_input.path, destino do cd, cada token), então tirá-lo não muda nenhuma
saída do guarda — medido em 2026-12-05: a suíte segue verde sem ele. Nenhum caso
consegue morder essa linha; ela é defesa redundante, e o teste de patterns.md exige
que ela continue existindo.
"""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "_shared"))
from bash_posix import bash_posix  # noqa: E402
G = "plugins/project-skills/hooks/pretooluse-doc-guard.sh"
R = "plugins/project-skills/hooks/posttooluse-doc-read.sh"

# (nome, arquivo, trecho original, trecho mutado)
MUTACOES = [
    ("leitura: troca no file_path", R, "FP=$(printf '%s' \"$FP\" | tr '\\\\' /)\n", ""),
    ("leitura: troca no cwd", R, "CWD=$(printf '%s' \"$CWD\" | tr '\\\\' /)\n", ""),
    ("leitura: C:/ como absoluto", R,
     'case "$FP" in /*|[A-Za-z]:/*) : ;;', 'case "$FP" in /*) : ;;'),
    ("guarda: troca no cwd", G, "CWD=$(printf '%s' \"$CWD\" | tr '\\\\' /)\n", ""),
    ("guarda: troca no tool_input.path", G,
     "tool_input.path | tr '\\\\' /)", "tool_input.path)"),
    ("guarda: troca no destino do cd", G, "D=$(printf '%s' \"$D\" | tr '\\\\' /)\n", ""),
    ("guarda: destino do cd C:/ como absoluto", G,
     '"$HOME${D#\\~}" ;; /*|[A-Za-z]:/*) : ;;', '"$HOME${D#\\~}" ;; /*) : ;;'),
    ("guarda: troca em cada token", G, "cand=${tok//\\\\//};", "cand=$tok;"),
    ("guarda: token C:/ como absoluto", G,
     'case "$cand" in /*|[A-Za-z]:/*) : ;;', 'case "$cand" in /*) : ;;'),
    ("find_doc_up: C:/ como absoluto", G,
     'case "$d" in /*|[A-Za-z]:[/\\\\]*) : ;;', 'case "$d" in /*) : ;;'),
    ("find_doc_up: para na raiz do drive", G,
     'case "$d" in [A-Za-z]:|[A-Za-z]:/) break ;; esac', ':'),
    ("monorepo: C:/ como absoluto", G,
     'case "$c" in /*|[A-Za-z]:/*) : ;;', 'case "$c" in /*) : ;;'),
]

# Mutante EQUIVALENTE só no Windows: lá o caminho chega como "C:/…", e a subida para
# sozinha no ponto fixo da linha seguinte (`dirname "C:/"` devolve "C:/"). Fora do
# Windows o teste simula o drive com uma pasta literal "C:", onde `dirname "C:"` dá "."
# e só esta linha segura a subida — então ela morde aqui e não lá (CI de 2026-12-05).
SO_FORA_DO_WINDOWS = {"find_doc_up: para na raiz do drive"}
if sys.platform == "win32":
    MUTACOES = [m for m in MUTACOES if m[0] not in SO_FORA_DO_WINDOWS]


def _arvore(mutacao=None):
    d = tempfile.mkdtemp(prefix="sentinel-mut-")
    shutil.copytree(os.path.join(RAIZ, "plugins/project-skills"),
                    os.path.join(d, "plugins/project-skills"))
    os.makedirs(os.path.join(d, "scripts"))
    shutil.copy(os.path.join(RAIZ, "scripts/test_sentinel_doc.sh"), os.path.join(d, "scripts"))
    if mutacao:
        _, arq, antes, depois = mutacao
        p = os.path.join(d, arq)
        with open(p, encoding="utf-8", newline="") as f:
            s = f.read()
        if s.count(antes) != 1:
            shutil.rmtree(d, ignore_errors=True)
            return None, f"trecho original achado {s.count(antes)} vez(es), esperado 1"
        with open(p, "w", encoding="utf-8", newline="") as f:
            f.write(s.replace(antes, depois))
    return d, ""


def _roda(mutacao=None):
    bash = bash_posix()
    d, erro = _arvore(mutacao)
    if d is None:
        return None, erro
    try:
        p = subprocess.run([bash, "scripts/test_sentinel_doc.sh"], cwd=d,
                           capture_output=True, text=True, timeout=600, stdin=subprocess.DEVNULL, start_new_session=True)
        falha = next((ln for ln in p.stdout.splitlines() if ln.startswith("FAIL")), "")
        return p.returncode, falha or p.stdout[-300:]
    finally:
        shutil.rmtree(d, ignore_errors=True)


class SentinelDocMordeSemATrocaDaBarra(unittest.TestCase):
    def setUp(self):
        # No Windows o `bash` do PATH é o lançador do WSL, que responde em UTF-16.
        if bash_posix() is None:
            self.skipTest("nenhum bash funcional nesta máquina: a suíte medida é de shell")

    def test_sem_mutacao_a_suite_e_verde(self):
        rc, saida = _roda()
        self.assertEqual(rc, 0, f"test_sentinel_doc.sh vermelho sem mutação: {saida}")

    def test_cada_ponto_de_normalizacao_removido_deixa_a_suite_vermelha(self):
        with ThreadPoolExecutor(max_workers=4) as ex:
            res = list(ex.map(_roda, MUTACOES))
        sobreviventes = []
        for (nome, *_), (rc, saida) in zip(MUTACOES, res):
            if rc is None:
                sobreviventes.append(f"{nome}: {saida}")
            elif rc == 0:
                sobreviventes.append(f"{nome}: suíte seguiu verde sem este ponto")
            else:
                print(f"vermelho | {nome} | {saida}")
        self.assertEqual(sobreviventes, [], "\n".join(sobreviventes))


if __name__ == "__main__":
    sys.exit(unittest.main())
