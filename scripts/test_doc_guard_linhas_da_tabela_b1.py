#!/usr/bin/env python3
"""A coluna "variável que recebe o campo" das tabelas B1/B2 do jq-pontos diz a verdade.

docs/jq-pontos-de-decisao.md é doc autoral. Até 2026-12-05 a tabela cravava NÚMERO DE  (casa-ok: o caminho deste repositório é o assunto do teste)
LINHA do hook, que mudava a cada edição sem o comportamento mudar — e o conserto era
dobrar o código para caber no número. Por decisão do dono, a coluna passou a nomear a
variável que recebe o campo (`SESSION=`, `CMD=`). Este teste confere, linha a linha,
que cada `NOME=` citado é atribuído no hook a partir do campo da mesma posição.
Entradas sem `NOME=` (Python embutido, teste em linha) ficam fora da conferência.
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DOC = RAIZ / "docs" / "jq-pontos-de-decisao.md"


def defeitos():
    erros, conferidas = [], 0
    for ln in DOC.read_text(encoding="utf-8").splitlines():
        if not re.match(r"^\| B[12] \| `plugins/", ln):
            continue
        cols = [c.strip() for c in ln.strip().strip("|").split("|")]
        hook, onde, campo = cols[1].strip("`"), cols[2], cols[3]
        if re.search(r"\b\d+\b", onde):
            erros.append("%s: a coluna voltou a ter número de linha (%s)" % (hook, onde))
            continue
        campos = re.findall(r"`([a-z_.]+)`", campo)
        partes = [p.strip() for p in onde.split(",")]
        if len(partes) != len(campos):
            erros.append("%s: %d campo(s) e %d entrada(s) de variável" % (hook, len(campos), len(partes)))
            continue
        try:
            src = (RAIZ / hook).read_text(encoding="utf-8").splitlines()
        except OSError:
            erros.append("%s: o arquivo não existe" % hook)
            continue
        for parte, nome_campo in zip(partes, campos):
            m = re.fullmatch(r"`([A-Za-z_][A-Za-z0-9_]*)=`", parte)
            if not m:
                continue
            var = m.group(1)
            atrib = re.compile(r"^\s*(?:local\s+)?%s=" % re.escape(var))
            ok = any(atrib.match(s) and nome_campo in s for s in src
                     if not s.lstrip().startswith("#"))
            conferidas += 1
            if not ok:
                erros.append("%s: `%s=` não recebe `%s` em nenhuma linha" % (hook, var, nome_campo))
    if conferidas == 0:
        erros.append("nenhuma variável conferida — a tabela mudou de forma ou sumiu")
    return erros, conferidas


def main():
    erros, n = defeitos()
    for e in erros:
        print("FAIL " + e)
    if erros:
        return 1
    print("ok   %d variável(is) da tabela B conferidas contra os hooks" % n)
    return 0


if __name__ == "__main__":
    sys.exit(main())
