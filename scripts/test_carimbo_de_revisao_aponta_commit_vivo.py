#!/usr/bin/env python3
"""O carimbo de revisão dos docs autorais aponta para um commit que EXISTE.

Defeito (AUD-C30): docs/constituicao.md e docs/jq-pontos-de-decisao.md levavam no  (casa-ok: o caminho deste repositório é o assunto do teste)
frontmatter `generated-commit: 47e05c17...`, um commit apagado quando a história do
repositório foi recriada (2026-07-31). Carimbo que não resolve faz todo mecanismo que
compara contra ele cair no caminho de partida a frio. O dono re-carimbou em d73095a9;
este teste impede a volta. Só lê: o corpo desses docs é autoral e não se edita.
"""

import os
import re
import shutil
import subprocess
import tempfile
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = ("docs/constituicao.md", "docs/jq-pontos-de-decisao.md")  # casa-ok: teste deste repositório; o caminho é o dado do caso
APAGADO = "47e05c1718f1efec75015dbeb052b61175d91af4"


def carimbo(texto):
    """O sha de `generated-commit:` do frontmatter, ou None."""
    m = re.match(r"---\n(.*?)\n---\n", texto, re.S)
    if not m:
        return None
    c = re.search(r"^generated-commit:\s*([0-9a-fA-F]+)\s*$", m.group(1), re.M)
    return c.group(1) if c else None


def commit_existe(sha):
    r = subprocess.run(["git", "-C", RAIZ, "cat-file", "-e", sha + "^{commit}"],
                       capture_output=True, start_new_session=True, stdin=subprocess.DEVNULL)
    return r.returncode == 0


def defeito(caminho):
    """None se o carimbo resolve para um commit vivo; senão a razão."""
    with open(caminho, encoding="utf-8") as f:
        sha = carimbo(f.read())
    if not sha:
        return "sem generated-commit no frontmatter"
    if len(sha) >= 7 and APAGADO.startswith(sha.lower()):
        return "carimbo no commit apagado na reescrita do histórico"
    if not commit_existe(sha):
        return "carimbo %s não resolve para commit" % sha
    return None


class CarimboDeRevisao(unittest.TestCase):
    def test_carimbo_dos_docs_autorais_aponta_commit_que_existe(self):
        for rel in DOCS:
            with self.subTest(doc=rel):
                self.assertIsNone(defeito(os.path.join(RAIZ, rel)))

    def test_morde_sha_inexistente_e_sha_apagado_numa_copia(self):
        tmp = tempfile.mkdtemp()
        try:
            for rel in DOCS:
                with open(os.path.join(RAIZ, rel), encoding="utf-8") as f:
                    texto = f.read()
                for falso in ("deadbeefdeadbeefdeadbeefdeadbeefdeadbeef", APAGADO):
                    copia = os.path.join(tmp, os.path.basename(rel))
                    with open(copia, "w", encoding="utf-8") as f:
                        f.write(re.sub(r"(?m)^generated-commit:.*$",
                                       "generated-commit: " + falso, texto, count=1))
                    with self.subTest(doc=rel, sha=falso[:8]):
                        self.assertIsNotNone(defeito(copia))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
