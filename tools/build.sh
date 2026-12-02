#!/usr/bin/env bash
# Собирает ru_ru.json всех модов и упаковывает ресурспак в dist/.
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
(cd "$ROOT/pack" && zip -qrX "$OUT" . -x '.*' -x '*/.*')
echo "Собрано: $OUT (версия $VERSION)"
