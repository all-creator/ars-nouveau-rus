#!/usr/bin/env python3
"""Обновляет upstream/<modid>/ из GitHub и показывает изменения английских строк.

  tools/update_upstream.py <modid> <git-ref>   # ref — тег, ветка или sha нужной версии
  tools/update_upstream.py <modid>             # перекачать по ref из mods.json
  tools/update_upstream.py <modid> <jar-url>   # для модов без исходников (поле "jar" в mods.json)

После обновления ref и версию нужно поправить в mods.json вручную.
"""
import io
import json
import sys
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def fetch(repo, ref, path):
    url = f"https://raw.githubusercontent.com/{repo}/{ref}/{path}"
    try:
        with urllib.request.urlopen(url, timeout=30) as r:
            return json.loads(r.read().decode("utf-8"))
    except Exception as e:  # noqa: BLE001
        print(f"  не удалось скачать {url}: {e}")
        return None


def fetch_jar(url, path):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "arsnovrus-translation-tool"})
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.loads(zipfile.ZipFile(io.BytesIO(r.read())).read(path).decode("utf-8"))
    except Exception as e:  # noqa: BLE001
        print(f"  не удалось взять {path} из {url}: {e}")
        return None


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    modid = sys.argv[1]
    cfg = json.loads((ROOT / "mods.json").read_text(encoding="utf-8"))[modid]
    jar = "jar" in cfg
    ref = sys.argv[2] if len(sys.argv) > 2 else cfg["jar" if jar else "ref"]
    d = ROOT / "upstream" / modid
    old_path = d / "en_us.json"
    old = json.loads(old_path.read_text(encoding="utf-8")) if old_path.exists() else {}
    new = fetch_jar(ref, cfg["en"]) if jar else fetch(cfg["repo"], ref, cfg["en"])
    if new is None:
        return 1
    for k in new:
        if k not in old:
            print("NEW     ", k, "|", new[k])
        elif old[k] != new[k]:
            print("CHANGED ", k, "|", old[k], "=>", new[k])
    for k in old:
        if k not in new:
            print("REMOVED ", k)
    d.mkdir(parents=True, exist_ok=True)
    old_path.write_text(json.dumps(new, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if cfg.get("ru"):
        ru = fetch_jar(ref, cfg["ru"]) if jar else fetch(cfg["repo"], ref, cfg["ru"])
        if ru is not None:
            (d / "ru_ru.json").write_text(json.dumps(ru, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Готово ({ref}). Переведите NEW, проверьте CHANGED в translations/{modid}.json, обновите mods.json и запустите tools/build.sh")
    return 0


if __name__ == "__main__":
    sys.exit(main())
