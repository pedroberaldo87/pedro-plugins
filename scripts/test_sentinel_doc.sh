#!/bin/bash
# test_sentinel_doc.sh — RED→GREEN do furo B (sentinel por-doc no monorepo).
# Trava: ler a doc do app A NÃO destrava busca cega no app B.
# Red hoje: o sentinel é por-projeto — ler A libera busca em B.
# Estrutura do monorepo real: docs em $PROJ/.claude/docs/apps/{app}.md.  # casa-ok: fixture de teste, o literal e o dado do caso
H="plugins/project-skills/hooks/pretooluse-doc-guard.sh"
R="plugins/project-skills/hooks/posttooluse-doc-read.sh"
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
mkdir -p "$TMP/.claude/docs/apps" "$TMP/apps/a" "$TMP/apps/b"  # casa-ok: fixture de teste, o literal e o dado do caso
printf '# proj\n' > "$TMP/CLAUDE.md"
printf '# a\n' > "$TMP/.claude/docs/apps/a.md"  # casa-ok: fixture de teste, o literal e o dado do caso
printf '# b\n' > "$TMP/.claude/docs/apps/b.md"  # casa-ok: fixture de teste, o literal e o dado do caso
printf '# index\n' > "$TMP/.claude/docs/index.md"  # casa-ok: fixture de teste, o literal e o dado do caso
S="sent-$$"

# 1) lê a doc do app A (grava sentinel do projeto + por-doc de A)
printf '{"tool_name":"Read","session_id":"%s","cwd":"%s","tool_input":{"file_path":"%s/.claude/docs/apps/a.md"}}' "$S" "$TMP" "$TMP" | bash "$R" >/dev/null 2>&1  # casa-ok: fixture de teste, o literal e o dado do caso

# 2) busca cega em apps/B → DEVE negar (o sentinel de B não foi gravado)
OUT=$(printf '{"tool_name":"Grep","session_id":"%s","cwd":"%s","tool_input":{"path":"%s/apps/b"}}' \
  "$S" "$TMP" "$TMP" | bash "$H")
if echo "$OUT" | grep -qE 'permissionDecision"[[:space:]]*:[[:space:]]*"deny'; then
  echo "ok   busca em B negada (sentinel por-doc)"
else
  echo "FAIL busca em B passou — furo B aberto"; exit 1
fi

# 2b) busca cega NA RAÍZ do monorepo (grep -r foo .) → DEVE negar: varre todos
#     os apps, e ler a doc do app A não destrava a raiz (furo B parcial R5)
OUT=$(printf '{"tool_name":"Bash","session_id":"%s","cwd":"%s","tool_input":{"command":"grep -r foo ."}}' \
  "$S" "$TMP" | bash "$H")
if echo "$OUT" | grep -qE 'permissionDecision"[[:space:]]*:[[:space:]]*"deny'; then
  echo "ok   busca na raiz negada (exige índice)"
else
  echo "FAIL busca na raiz passou — furo B parcial aberto"; exit 1
fi

# 2c) lê o índice da raiz → busca na raiz libera (sentinel por-doc do índice)
printf '{"tool_name":"Read","session_id":"%s","cwd":"%s","tool_input":{"file_path":"%s/.claude/docs/index.md"}}' "$S" "$TMP" "$TMP" | bash "$R" >/dev/null 2>&1  # casa-ok: fixture de teste, o literal e o dado do caso
OUT=$(printf '{"tool_name":"Bash","session_id":"%s","cwd":"%s","tool_input":{"command":"grep -r foo ."}}' \
  "$S" "$TMP" | bash "$H")
if echo "$OUT" | grep -qE 'permissionDecision"[[:space:]]*:[[:space:]]*"deny'; then
  echo "FAIL busca na raiz negada mesmo após ler o índice"; exit 1
else
  echo "ok   busca na raiz liberada após ler o índice"
fi

# 3) busca em apps/A → deve passar (sentinel de A existe)
OUT=$(printf '{"tool_name":"Grep","session_id":"%s","cwd":"%s","tool_input":{"path":"%s/apps/a"}}' \
  "$S" "$TMP" "$TMP" | bash "$H")
if echo "$OUT" | grep -qE 'permissionDecision"[[:space:]]*:[[:space:]]*"deny'; then
  echo "FAIL busca em A negada (deveria passar)"; exit 1
else
  echo "ok   busca em A liberada"
fi

# ── A casa da doc em docs/ na raiz: é o que a mensagem de bloqueio manda ler.
# Medido em 2026-11-05: ler docs/kommo-sync.md não liberava, e a busca seguia negada.  # casa-ok: fixture de teste, o literal e o dado do caso
le() { printf '{"tool_name":"Read","session_id":"%s","cwd":"%s","tool_input":{"file_path":"%s"}}' "$S" "$1" "$2" | bash "$R" 2>/dev/null; }
negada() {
  printf '{"tool_name":"Grep","session_id":"%s","cwd":"%s","tool_input":{"path":"%s"}}' "$S" "$1" "$1" | bash "$H" \
    | grep -qE 'permissionDecision"[[:space:]]*:[[:space:]]*"deny'
}
novo_projeto() {
  local p; p=$(mktemp -d "$TMP/proj.XXXXXX")
  mkdir -p "$p/docs/sub" "$p/src/docs"
  printf '# proj\n' > "$p/CLAUDE.md"
  printf '# a\n' > "$p/docs/a.md"
  printf '# n\n' > "$p/docs/sub/n.md"
  printf '# x\n' > "$p/src/docs/x.md"
  printf '%s' "$p"
}

# 4) lê um arquivo de docs/ → busca libera; antes de ler, nega
P=$(novo_projeto)
negada "$P" && echo "ok   sem leitura, busca negada" || { echo "FAIL busca passou sem ler a doc"; exit 1; }
SAIDA=$(le "$P" "$P/docs/a.md")
negada "$P" && { echo "FAIL ler docs/a.md não liberou a busca"; exit 1; } || echo "ok   ler docs/a.md libera a busca"  # casa-ok: fixture de teste, o literal e o dado do caso

# 5) o aviso de doc defasada/indeterminada também vale para quem lê em docs/
case "$SAIDA" in
  *DEFASADA*|*INDETERMINADO*) echo "ok   aviso de staleness sai na leitura de docs/" ;;
  *) echo "FAIL leitura de docs/ não avisou staleness"; exit 1 ;;
esac

# 6) subpasta da casa também libera
P=$(novo_projeto); le "$P" "$P/docs/sub/n.md" >/dev/null
negada "$P" && { echo "FAIL ler docs/sub/n.md não liberou"; exit 1; } || echo "ok   subpasta de docs/ libera"  # casa-ok: fixture de teste, o literal e o dado do caso

# 7) pasta docs/ que NÃO é a casa não libera (src/docs/ de outro uso)
P=$(novo_projeto); le "$P" "$P/src/docs/x.md" >/dev/null
negada "$P" && echo "ok   src/docs/x.md não libera" || { echo "FAIL src/docs/ liberou a busca"; exit 1; }

# 8) casa na .claude/docs com prosa solta em docs/: ler a prosa não libera, ler a casa libera  # casa-ok: fixture de teste, o literal e o dado do caso
P=$(novo_projeto); mkdir -p "$P/.claude/docs"  # casa-ok: fixture de teste, o literal e o dado do caso
printf -- '---\nproject: p\n---\n# f\n' > "$P/.claude/docs/f.md"  # casa-ok: fixture de teste, o literal e o dado do caso
le "$P" "$P/docs/a.md" >/dev/null
negada "$P" && echo "ok   prosa em docs/ não libera quando a casa é outra" || { echo "FAIL prosa fora da casa liberou"; exit 1; }
le "$P" "$P/.claude/docs/f.md" >/dev/null  # casa-ok: fixture de teste, o literal e o dado do caso
negada "$P" && { echo "FAIL ler a casa velha não liberou"; exit 1; } || echo "ok   casa velha segue liberando"

# ── Issue #7: no Windows o caminho chega com barra invertida (C:\Users\…), e o guarda
# lê o cwd enquanto a leitura lê o file_path. Sem trocar \ por / nas duas pontas, a
# leitura não grava a marca, ou grava sob uma chave que o guarda nunca procura — e a
# busca fica trancada a sessão inteira. Aqui o caminho real é reescrito com \.
win() { printf '%s' "$1" | tr / '\\'; }
jesc() { printf '%s' "$1" | sed 's/\\/\\\\/g'; }
le_raw() { printf '{"tool_name":"Read","session_id":"%s","cwd":"%s","tool_input":{"file_path":"%s"}}' "$S" "$(jesc "$1")" "$(jesc "$2")" | bash "$R" >/dev/null 2>&1; }
# O guarda roda de uma pasta SEM CLAUDE.md: se ele não reconhecer o caminho com \, cai
# em "." — e de dentro do repositório acharia o CLAUDE.md DELE e negaria por acaso.
HA="$PWD/$H"; RA="$PWD/$R"
VAZIO=$(mktemp -d); trap 'rm -rf "$TMP" "$VAZIO"' EXIT
negada_raw() {
  ( cd "$VAZIO" && printf '{"tool_name":"Grep","session_id":"%s","cwd":"%s","tool_input":{"path":"%s"}}' "$S" "$(jesc "$1")" "$(jesc "$1")" | bash "$HA" ) \
    | grep -qE 'permissionDecision"[[:space:]]*:[[:space:]]*"deny'
}

# 9) tudo com barra invertida: o guarda nega antes, e ler a doc libera
P=$(novo_projeto); WP=$(win "$P")
negada_raw "$WP" && echo "ok   cwd com \\ : busca negada antes de ler" || { echo "FAIL cwd com \\ : guarda não reconheceu o projeto"; exit 1; }
le_raw "$WP" "$WP\\docs\\a.md"
negada_raw "$WP" && { echo "FAIL ler a doc com \\ não liberou a busca (issue #7)"; exit 1; } || echo "ok   ler a doc com \\ libera a busca"

# 10) leitura com \ e guarda com / (os dois lados chegam com grafias diferentes)
P=$(novo_projeto); WP=$(win "$P")
le_raw "$P" "$WP\\docs\\a.md"
negada_raw "$P" && { echo "FAIL leitura com \\ não liberou o guarda com /"; exit 1; } || echo "ok   leitura com \\ libera o guarda com /"

# 11) leitura com / e guarda com \ (o PHASH das duas pontas tem que bater)
P=$(novo_projeto); WP=$(win "$P")
le_raw "$P" "$P/docs/a.md"
negada_raw "$WP" && { echo "FAIL guarda com \\ não achou a marca gravada com /"; exit 1; } || echo "ok   guarda com \\ acha a marca gravada com /"

# 12) monorepo com grafia de drive (C:\proj\…): ler a doc do app A não destrava a busca
#     no app B nem na raiz. O laço do monorepo tratava "C:/…" como relativo, colava o cwd
#     na frente, perdia o app e a raiz, e o sentinel do projeto liberava as duas buscas.
#     Fora do Windows a "unidade" é uma pasta literal C: e o hook roda de dentro dela;
#     no Git Bash a pasta C: é inválida, então vale a grafia real de drive do temporário.
#     Lá o "drive" é o de verdade: a subida das pastas passa por todo ancestral até C:/,
#     então a pasta dos casos NÃO pode morar dentro de $TMP — o $TMP/CLAUDE.md do começo
#     viraria o projeto de toda pasta "sem doc" (12b, 15) e a busca sairia negada.
case "$(uname -s)" in
  MINGW*|MSYS*|CYGWIN*) DRV=$(mktemp -d); trap 'rm -rf "$TMP" "$VAZIO" "$DRV"' EXIT
                        REAL="$DRV/proj"; DP="$(cygpath -m "$REAL")" ;;
  *) DRV=$(mktemp -d "$TMP/drv.XXXXXX"); mkdir -p "$DRV/C:"; REAL="$DRV/C:/proj"; DP="C:/proj" ;;
esac
mkdir -p "$REAL/.claude/docs/apps" "$REAL/apps/a" "$REAL/apps/b"  # casa-ok: fixture de teste, o literal e o dado do caso
printf '# proj\n' > "$REAL/CLAUDE.md"
printf '# a\n' > "$REAL/.claude/docs/apps/a.md"  # casa-ok: fixture de teste, o literal e o dado do caso
printf '# b\n' > "$REAL/.claude/docs/apps/b.md"  # casa-ok: fixture de teste, o literal e o dado do caso
printf '# index\n' > "$REAL/.claude/docs/index.md"  # casa-ok: fixture de teste, o literal e o dado do caso
WD=$(win "$DP"); S="drv-$$"
( cd "$DRV" && printf '{"tool_name":"Read","session_id":"%s","cwd":"%s","tool_input":{"file_path":"%s"}}' \
  "$S" "$(jesc "$WD")" "$(jesc "$WD\\.claude\\docs\\apps\\a.md")" | bash "$RA" >/dev/null 2>&1 )  # casa-ok: fixture de teste, o literal e o dado do caso
OUT=$(cd "$DRV" && printf '{"tool_name":"Grep","session_id":"%s","cwd":"%s","tool_input":{"path":"%s"}}' \
  "$S" "$(jesc "$WD")" "$(jesc "$WD\\apps\\b")" | bash "$HA")
echo "$OUT" | grep -qE 'permissionDecision"[[:space:]]*:[[:space:]]*"deny' \
  && echo "ok   drive C:\\ : busca no app B negada depois de ler só a doc do app A" \
  || { echo "FAIL drive C:\\ : ler a doc do app A liberou a busca no app B"; exit 1; }
OUT=$(cd "$DRV" && printf '{"tool_name":"Bash","session_id":"%s","cwd":"%s","tool_input":{"command":"grep -r foo ."}}' \
  "$S" "$(jesc "$WD")" | bash "$HA")
echo "$OUT" | grep -qE 'permissionDecision"[[:space:]]*:[[:space:]]*"deny' \
  && echo "ok   drive C:\\ : busca na raiz negada depois de ler só a doc do app A" \
  || { echo "FAIL drive C:\\ : ler a doc do app A liberou a busca na raiz"; exit 1; }
# 12b) o lado positivo: a doc do app A lida libera a busca NO app A. E com o cwd numa
#      pasta SEM doc o caminho da busca é o único que aponta o projeto — se ele não vira
#      C:/… antes de subir as pastas, o guarda não acha projeto nenhum e libera o app B.
case "$(uname -s)" in
  MINGW*|MSYS*|CYGWIN*) V12="$DRV/vazio12"; DV12="$(cygpath -m "$V12")" ;;
  *) V12="$DRV/C:/vazio12"; DV12="C:/vazio12" ;;
esac
mkdir -p "$V12"; WV12=$(win "$DV12")
grep_nega() {  # $1 = cwd, $2 = caminho da busca
  ( cd "$DRV" && printf '{"tool_name":"Grep","session_id":"%s","cwd":"%s","tool_input":{"path":"%s"}}' \
    "$S" "$(jesc "$1")" "$(jesc "$2")" | bash "$HA" ) | grep -qE 'permissionDecision"[[:space:]]*:[[:space:]]*"deny'
}
grep_nega "$WD" "$WD\\apps\\a" \
  && { echo "FAIL drive C:\\ : ler a doc do app A não liberou a busca no app A"; exit 1; } \
  || echo "ok   drive C:\\ : ler a doc do app A libera a busca no app A"
grep_nega "$WV12" "$WD\\apps\\b" \
  && echo "ok   drive C:\\ : busca no app B com cwd sem doc segue negada" \
  || { echo "FAIL drive C:\\ : com cwd sem doc o caminho C:\\…\\apps\\b não apontou o projeto"; exit 1; }
grep_nega "$WV12" "$WD\\apps\\a" \
  && { echo "FAIL drive C:\\ : com cwd sem doc a busca no app A ficou negada"; exit 1; } \
  || echo "ok   drive C:\\ : com cwd sem doc a busca no app A é liberada"
# 12c) cd "C:\proj" && grep -r foo . é busca na RAIZ: negada só com a doc do app A,
#      liberada depois de ler o índice — o destino do cd tem que virar C:/proj.
bash12_nega() {
  ( cd "$DRV" && printf '{"tool_name":"Bash","session_id":"%s","cwd":"%s","tool_input":{"command":"%s"}}' \
    "$S" "$(jesc "$WV12")" "$(jesc "cd \"$WD\" && grep -r foo ." | sed 's/"/\\"/g')" | bash "$HA" ) \
    | grep -qE 'permissionDecision"[[:space:]]*:[[:space:]]*"deny'
}
bash12_nega && echo "ok   drive C:\\ : cd \"C:\\proj\" && grep na raiz negado só com a doc do app A" \
  || { echo "FAIL drive C:\\ : cd \"C:\\proj\" && grep não foi levado à raiz do monorepo"; exit 1; }
( cd "$DRV" && printf '{"tool_name":"Read","session_id":"%s","cwd":"%s","tool_input":{"file_path":"%s"}}' \
  "$S" "$(jesc "$WD")" "$(jesc "$WD\\.claude\\docs\\index.md")" | bash "$RA" >/dev/null 2>&1 )  # casa-ok: fixture de teste, o literal e o dado do caso
bash12_nega && { echo "FAIL drive C:\\ : ler o índice não liberou cd \"C:\\proj\" && grep -r foo ."; exit 1; } \
  || echo "ok   drive C:\\ : ler o índice libera cd \"C:\\proj\" && grep -r foo ."
# 12d) leitura com caminho RELATIVO e cwd com barra invertida: o cwd que completa o
#      caminho tem que virar C:/proj, senão a marca cai numa chave que o guarda não procura.
S="drv-rel-$$"
( cd "$DRV" && printf '{"tool_name":"Read","session_id":"%s","cwd":"%s","tool_input":{"file_path":"%s"}}' \
  "$S" "$(jesc "$WD")" "$(jesc ".claude\\docs\\apps\\a.md")" | bash "$RA" >/dev/null 2>&1 )  # casa-ok: fixture de teste, o literal e o dado do caso
grep_nega "$WD" "$WD\\apps\\a" \
  && { echo "FAIL drive C:\\ : ler a doc do app A por caminho relativo ao cwd C:\\proj não liberou o app A"; exit 1; } \
  || echo "ok   drive C:\\ : leitura relativa com cwd C:\\proj libera o app A"

# 13) issue #7 com grafia de drive no projeto comum (C:\proj\docs\a.md): a leitura
#     tem que tratar "C:/…" como absoluto — senão cola o cwd na frente, não acha o
#     projeto e a busca fica trancada. Guarda nas duas grafias (C:\… e C:/…).
case "$(uname -s)" in
  MINGW*|MSYS*|CYGWIN*) R2="$DRV/proj2"; DP2="$(cygpath -m "$R2")" ;;
  *) R2="$DRV/C:/proj2"; DP2="C:/proj2" ;;
esac
mkdir -p "$R2/docs"; printf '# proj\n' > "$R2/CLAUDE.md"; printf '# a\n' > "$R2/docs/a.md"
WD2=$(win "$DP2")
for G in "$WD2" "$DP2"; do
  S="drv2-$$-${#G}-$RANDOM"
  guarda_nega() {
    ( cd "$DRV" && printf '{"tool_name":"Grep","session_id":"%s","cwd":"%s","tool_input":{"path":"%s"}}' \
      "$S" "$(jesc "$G")" "$(jesc "$G")" | bash "$HA" ) | grep -qE 'permissionDecision"[[:space:]]*:[[:space:]]*"deny'
  }
  guarda_nega && echo "ok   drive $G : busca negada antes de ler" || { echo "FAIL drive $G : guarda não reconheceu o projeto"; exit 1; }
  ( cd "$DRV" && printf '{"tool_name":"Read","session_id":"%s","cwd":"%s","tool_input":{"file_path":"%s"}}' \
    "$S" "$(jesc "$WD2")" "$(jesc "$WD2\\docs\\a.md")" | bash "$RA" >/dev/null 2>&1 )
  guarda_nega && { echo "FAIL drive $G : ler C:\\…\\docs\\a.md não liberou a busca (issue #7)"; exit 1; } \
    || echo "ok   drive $G : ler C:\\…\\docs\\a.md libera a busca"
done

# 14) issue #7 no ramo Bash: o destino do `cd` e os tokens da linha também chegam com
#     barra invertida (cd "C:\proj3" && grep …, grep -r foo C:\proj3). Sem a troca \ -> /
#     o destino não existe como pasta, a busca fica presa ao projeto do cwd e é negada
#     mesmo depois de ler a doc certa; e o token com \ não é visto, a busca cega passa.
#     Só C:\ e C:/ são tratadas (grafia /c/… fica fora, igual a find_doc_up).
case "$(uname -s)" in
  MINGW*|MSYS*|CYGWIN*) R3="$DRV/proj3"; O3="$DRV/outro"; V3="$DRV/vazio"; DP3="$(cygpath -m "$R3")"; DO3="$(cygpath -m "$O3")"; DV3="$(cygpath -m "$V3")" ;;
  *) R3="$DRV/C:/proj3"; O3="$DRV/C:/outro"; V3="$DRV/C:/vazio"; DP3="C:/proj3"; DO3="C:/outro"; DV3="C:/vazio" ;;
esac
mkdir -p "$R3/docs" "$O3/docs" "$V3"
printf '# proj\n' > "$R3/CLAUDE.md"; printf '# a\n' > "$R3/docs/a.md"
printf '# outro\n' > "$O3/CLAUDE.md"; printf '# o\n' > "$O3/docs/o.md"
WD3=$(win "$DP3"); S="drv3-$$"
bash_nega() {  # $1 = cwd, $2 = comando
  ( cd "$DRV" && printf '{"tool_name":"Bash","session_id":"%s","cwd":"%s","tool_input":{"command":"%s"}}' \
    "$S" "$(jesc "$1")" "$(jesc "$2" | sed 's/"/\\"/g')" | bash "$HA" ) | grep -qE 'permissionDecision"[[:space:]]*:[[:space:]]*"deny'
}
bash_nega "$(win "$DV3")" "grep -r foo $WD3" \
  && echo "ok   Bash token C:\\ : busca cega em C:\\proj3 negada antes de ler" \
  || { echo "FAIL Bash token C:\\ : guarda não viu o caminho com \\ na linha"; exit 1; }
( cd "$DRV" && printf '{"tool_name":"Read","session_id":"%s","cwd":"%s","tool_input":{"file_path":"%s"}}' \
  "$S" "$(jesc "$WD3")" "$(jesc "$WD3\\docs\\a.md")" | bash "$RA" >/dev/null 2>&1 )
bash_nega "$(win "$DO3")" "cd \"$WD3\" && grep -r foo ." \
  && { echo "FAIL Bash cd C:\\ : ler a doc de C:\\proj3 não liberou cd \"C:\\proj3\" && grep (issue #7)"; exit 1; } \
  || echo "ok   Bash cd C:\\ : ler a doc libera cd \"C:\\proj3\" && grep"
bash_nega "$(win "$DV3")" "grep -r foo $WD3" \
  && { echo "FAIL Bash token C:\\ : ler a doc não liberou grep em C:\\proj3"; exit 1; } \
  || echo "ok   Bash token C:\\ : ler a doc libera grep em C:\\proj3"

# 15) subida sem cair em ".": a partir de um caminho de drive (C:/semdoc), find_doc_up
#     sobe para "C:" e o dirname de "C:" é "." — a pasta do PROCESSO. Se o processo roda
#     dentro de um projeto documentado, o guarda achava o CLAUDE.md dele, a chave do
#     sentinel (de ".") nunca casava com a gravada pela leitura (caminho completo) e a
#     busca ficava negada para sempre. Pasta de drive sem doc tem que ser LIBERADA.
P=$(novo_projeto); S="drv-pf-$$"
case "$(uname -s)" in
  MINGW*|MSYS*|CYGWIN*) SD=$(mktemp -d "$DRV/semdoc.XXXXXX"); DSD="$(cygpath -m "$SD")" ;;
  *) mkdir -p "$P/C:/semdoc"; DSD="C:/semdoc" ;;
esac
le "$P" "$P/docs/a.md" >/dev/null
( cd "$P" && printf '{"tool_name":"Bash","session_id":"%s","cwd":"%s","tool_input":{"command":"%s"}}' \
  "$S" "$P" "$(jesc "cd $(win "$DSD") && grep -r foo .")" | bash "$HA" ) \
  | grep -qE 'permissionDecision"[[:space:]]*:[[:space:]]*"deny' \
  && { echo "FAIL subida de C:\\semdoc caiu em \".\" e achou o projeto do processo (negação permanente)"; exit 1; } \
  || echo "ok   cd C:\\semdoc && grep: subida para na raiz do drive, pasta sem doc liberada"

# 16) comando longo não estoura o timeout do hook: cada token do ramo Bash troca \ por /
#     SEM subshell. Um `$(printf | tr)` por token custava um fork cada (800 tokens = 2,5 s
#     no macOS, várias vezes mais no Windows); estourado o timeout de 10 s do hooks.json,
#     o guarda caía no fail-open e LIBERAVA a busca. Teto: metade do timeout.
P=$(novo_projeto); S="longo-$$"
LONGO="grep -r foo"; i=0
while [ $i -lt 3000 ]; do LONGO="$LONGO arq$i"; i=$((i+1)); done
T0=$(python3 -c 'import time;print(time.time())')
( cd "$P" && printf '{"tool_name":"Bash","session_id":"%s","cwd":"%s","tool_input":{"command":"%s"}}' \
  "$S" "$(jesc "$P")" "$LONGO" | bash "$HA" ) \
  | grep -qE 'permissionDecision"[[:space:]]*:[[:space:]]*"deny' \
  || { echo "FAIL comando com 3000 tokens: busca cega não foi negada antes de ler"; exit 1; }
DT=$(python3 -c "import time;print(time.time()-$T0)")
python3 -c "import sys;sys.exit(0 if $DT < 5 else 1)" \
  && echo "ok   comando com 3000 tokens: guarda responde em ${DT%.*}s (teto 5s, timeout 10s)" \
  || { echo "FAIL comando com 3000 tokens levou ${DT}s (teto 5s): subshell por token estoura o timeout e libera a busca"; exit 1; }
