#!/usr/bin/env python3
"""Todo script que um hooks.json manda rodar tem que estar no índice do git.

O release-gate avalia staged ∪ tracked-modificados: um `git commit -a` publica o
hooks.json sem o .py/.sh novo que ele cita (fora do git). Do lado de quem instala,
o interpretador sai com rc=2 ao não achar o arquivo, e rc=2 em hook quer dizer
NEGAR: todo Bash e todo prompt ficam bloqueados (AUD R1, trava de mídia).
"""
import glob
import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# "$CLAUDE_PLUGIN_ROOT"/hooks/x.sh  ·  $CLAUDE_PLUGIN_ROOT/hooks/x.py  ·  ${CLAUDE_PLUGIN_ROOT}/...
REF = re.compile(r'\$\{?CLAUDE_PLUGIN_ROOT\}?"?/([A-Za-z0-9_./-]+\.(?:py|sh))')

# Hooks que rodam script fora do índice num commit -a; saída limpa se o arquivo faltar.
SAIDA_LIMPA = {}


def comandos(hooks_json):
    with open(hooks_json, encoding="utf-8") as f:
        d = json.load(f)
    for lst in d.get("hooks", {}).values():
        for m in lst:
            for h in m.get("hooks", []):
                if isinstance(h.get("command"), str):
                    yield h["command"]


def fora_do_indice(raiz):
    fora = []
    for hj in sorted(glob.glob(os.path.join(raiz, "plugins", "*", "hooks", "hooks.json"))):
        plugin = os.path.dirname(os.path.dirname(hj))
        for cmd in comandos(hj):
            for ref in REF.findall(cmd):
                # barra normal: é a grafia do índice do git em qualquer sistema (no
                # Windows o relpath devolve `plugins\p\…`)
                rel = os.path.relpath(os.path.join(plugin, ref), raiz).replace(os.sep, "/")
                r = subprocess.run(["git", "ls-files", "--error-unmatch", rel], cwd=raiz,
                                   capture_output=True, text=True, stdin=subprocess.DEVNULL,
                                   start_new_session=True)
                if r.returncode != 0:
                    fora.append(rel)
    return fora


class HooksJsonSoCitaArquivoRastreado(unittest.TestCase):
    def test_todo_script_citado_em_hooks_json_esta_no_indice_do_git(self):
        self.assertEqual(fora_do_indice(RAIZ), [],
                         "hooks.json cita script fora do índice do git: um commit -a "
                         "publica o hooks.json sem ele e o hook nega tudo do instalador")

    def test_copia_com_script_fora_do_indice_fica_vermelha(self):
        tmp = tempfile.mkdtemp()
        try:
            hooks = os.path.join(tmp, "plugins", "p", "hooks")
            os.makedirs(hooks)
            cmd = '"$CLAUDE_PLUGIN_ROOT"/hooks/a.sh; "$PY" "$CLAUDE_PLUGIN_ROOT/hooks/b.py"'
            with open(os.path.join(hooks, "hooks.json"), "w") as f:
                json.dump({"hooks": {"PreToolUse": [{"hooks": [
                    {"type": "command", "command": cmd}]}]}}, f)
            for n in ("a.sh", "b.py"):
                open(os.path.join(hooks, n), "w").close()
            def git(*a):
                subprocess.run(["git", *a], cwd=tmp, capture_output=True,
                               check=True, stdin=subprocess.DEVNULL, start_new_session=True)
            git("init", "-q")
            git("add", "plugins/p/hooks/hooks.json", "plugins/p/hooks/a.sh")
            self.assertEqual(fora_do_indice(tmp), ["plugins/p/hooks/b.py"])
            git("add", "plugins/p/hooks/b.py")
            self.assertEqual(fora_do_indice(tmp), [])
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
