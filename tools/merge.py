#!/usr/bin/env python3
"""Сборка pack/assets/<modid>/lang/ru_ru.json для всех модов из mods.json.

Приоритет источников (от высшего к низшему):
  1. translations/<modid>.json   — наши строки и правки
  2. upstream/<modid>/ru_ru.json — перевод из репозитория мода (если use_upstream_ru)
Если у мода стоит "upstream_ru_in_jar": true, строки из upstream/ru_ru.json в пак
не пишутся: они уже есть в самом моде, а его ассеты нельзя распространять.
В пак попадают только наши строки, но проверяется покрытие всех ключей.
Набор и порядок ключей берутся из upstream/<modid>/en_us.json.
В конец дописываются ключи из translations/<modid>.extra.json: ключи других
версий мода и ключи, которые мод запрашивает, но забыл положить в en_us.json.
Ключи без перевода попадают в отчёт и временно заполняются английским текстом.

Запуск: tools/merge.py [modid ...]   (без аргументов — все моды)
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FMT = re.compile(r"%(?:\d+\$)?[sd]")

# Проверены вручную: расхождение плейсхолдеров здесь корректно.
FMT_OK = {
    # значение дописывает сам виджет-слайдер, %s в en_us не используется
    "ars_nouveau.color_gui.red_slider",
    "ars_nouveau.color_gui.green_slider",
    "ars_nouveau.color_gui.blue_slider",
    # в en_us опечатка "%3$" (без s), в переводе верно "%3$s"
    "death.attack.freeze.item",
}


def load(p):
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def build(modid, cfg):
    en = load(ROOT / "upstream" / modid / "en_us.json")
    up = load(ROOT / "upstream" / modid / "ru_ru.json") if cfg.get("use_upstream_ru") else {}
    ours = load(ROOT / "translations" / f"{modid}.json")
    out, missing, fmt_warn = {}, [], []
    skip_up = cfg.get("upstream_ru_in_jar", False)
    from_up = set()
    for k, v in en.items():
        if k in ours:
            t = ours[k]
        elif k in up:
            t = up[k]
            from_up.add(k)
        elif not re.search(r"[A-Za-z]", v):
            t = v  # пустые строки, «%s» и т.п.
        else:
            missing.append(k)
            t = v
        if k not in FMT_OK and sorted(FMT.findall(t)) != sorted(FMT.findall(v)):
            fmt_warn.append(k)
        out[k] = t
    stale = sorted(set(ours) - set(en))
    total = len(out)
    if skip_up:
        out = {k: t for k, t in out.items() if k not in from_up}
    extra = load(ROOT / "translations" / f"{modid}.extra.json")
    for k, t in extra.items():
        if k in en:
            print("    КЛЮЧ ИЗ extra УЖЕ ЕСТЬ В en_us:", k)
        out.setdefault(k, t)
    dst = ROOT / "pack" / "assets" / modid / "lang" / "ru_ru.json"
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    done = len(en) - len(missing)
    more = f"  (+{len(extra)} доп.)" if extra else ""
    if skip_up:
        more += f"  [в пак: {total - len(from_up)}, остальное есть в моде]"
    print(f"{cfg['name']:<34} {cfg['version']:<11} {done:>5}/{len(en):<5} без перевода: {len(missing)}{more}")
    for k in missing:
        print("    НЕТ ПЕРЕВОДА:", k)
    for k in fmt_warn:
        print("    ПЛЕЙСХОЛДЕРЫ:", k, "|", en[k], "|", out[k])
    for k in stale:
        print("    ЛИШНИЙ КЛЮЧ в translations:", k)
    return len(missing) + len(fmt_warn)


def main():
    mods = json.loads((ROOT / "mods.json").read_text(encoding="utf-8"))
    want = sys.argv[1:] or list(mods)
    problems = sum(build(m, mods[m]) for m in want)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
