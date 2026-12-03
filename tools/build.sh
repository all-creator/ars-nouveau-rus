#!/usr/bin/env bash
# Собирает ru_ru.json всех модов и упаковывает ресурспак в dist/.
# Моды с "publish": false в mods.json (нет разрешения автора) в архив не попадают.
# ALL=1 tools/build.sh — собрать архив со всеми модами для личного использования.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
VERSION="$(tr -d '[:space:]' < "$ROOT/VERSION")"
python3 "$ROOT/tools/merge.py" || echo "ВНИМАНИЕ: есть непереведённые строки или проблемы с плейсхолдерами (см. выше)"
for f in "$ROOT"/pack/assets/*/lang/ru_ru.json; do
  python3 -c "import json,sys; json.load(open(sys.argv[1], encoding='utf-8'))" "$f"
done
[ -f "$ROOT/pack/pack.png" ] || python3 "$ROOT/tools/make_icon.py"
mkdir -p "$ROOT/dist"
OUT="$ROOT/dist/Ars Nouveau RU.zip"
rm -f "$ROOT"/dist/*.zip
EXCLUDE=()
if [ "${ALL:-0}" != 1 ]; then
  while IFS= read -r m; do
    [ -n "$m" ] || continue
    EXCLUDE+=(-x "assets/$m/*")
    echo "Не входит в архив (нет разрешения автора): $m"
  done < <(python3 -c "import json,sys; [print(k) for k,v in json.load(open(sys.argv[1])).items() if v.get('publish') is False]" "$ROOT/mods.json")
fi
(cd "$ROOT/pack" && zip -qrX "$OUT" . -x '.*' -x '*/.*' ${EXCLUDE[@]+"${EXCLUDE[@]}"})
(cd "$ROOT" && zip -qX "$OUT" LICENSE)
echo "Собрано: $OUT (версия $VERSION)"
