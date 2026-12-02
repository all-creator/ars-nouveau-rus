# Ars Nouveau + аддоны — русский перевод (ресурспак)

Русский перевод Ars Nouveau и его дополнений для **Minecraft 1.21.1 (NeoForge)**.

| Мод | Версия | Строк | Основа |
|---|---|---|---|
| Ars Nouveau | 5.14.0 | 2334 | официальный перевод (PR #2296, 26.11.2026) + 9 новых строк |
| Ars Additions | 21.3.0 | 236 | переведено с нуля |
| Ars Creo | 5.4.0 | 18 | переведено с нуля |
| Ars Énergistique | 2.1.1-beta | 17 | перевод из репозитория, термины приведены к официальным («исток», «банка») |
| Ars 'n Spells | 3.3.5 | 625 | переведено с нуля |
| Ars Nouveau's Flavors & Delight | 2.2.5 | 186 | переведено с нуля |
| Ars Elemental | 0.7.11.3 (и 0.7.10.x) | 673 + 11 | переведено заново: старый перевод из репозитория был неполным (≈390 строк на английском) и расходился с терминами основного мода |
| Ars Polymorphia | 1.0.4 | — | в моде нет строк для перевода |

Точные версии и коммиты исходников указаны в `mods.json`.

## Установка
1. Возьмите `dist/Ars Nouveau RU v<версия>.zip` или соберите его сами (см. ниже).
2. Положите в `.minecraft/resourcepacks/`.
3. В игре: Настройки → Пакеты ресурсов → включите пакет **выше** ресурсов модов.
4. Язык игры: «Русский (Россия)».

Лишние моды не мешают: если какой-то аддон не установлен, его строки просто не используются.

## Глоссарий
Термины основного мода взяты из официального перевода, в аддонах они такие же.

| EN | RU |
|---|---|
| Source | исток |
| Archwood | перводрево (Blazing/Cascading/Flourishing/Vexing/Flashing → пылающее/каскадное/цветущее/досадное/сверкающее) |
| Spell Book | колдовская книга (книга Iron's — «книга заклинаний») |
| Charm | талисман |
| Familiar | фамильяр |
| Thread | пряжа |
| Ritual Tablet | скрижаль |
| Focus / Lesser Focus | фокус / малый фокус |
| Weald Walker | ходячая вельда |
| Wilden | Дикарь |
| Drygmy / Starbuncle / Whirlisprig / Wixie | Добрыня / Звёздоух / Вертявка / Пиксида |
| Bastion Fruit / Bombegranate / Frostaya / Mendosteen / Sourceberry | фрутоплот / бомбгранат / морозник / здоровлянка / истошка |
| Flashpine / Dawnberry / Lightchee | искрянка / зорянка / светличи *(новые)* |
| Flarecannon / Flashjack / Siren | Огнепушка / Искрогалка / Сирена *(новые, Ars Elemental)* |
| Anima (школа) | анима |
| Spell Loom | чародейский станок *(Ars 'n Spells)* |

Оформление: названия предметов и глифов в «ёлочках», кнопки как `<ПКМ>` / `<ЛКМ>` / `<Shift + ПКМ>`, буква «ё».

## Структура
```
VERSION                     ← версия самого ресурспака (попадает в имя архива)
mods.json                   ← список модов: версия, репозиторий, коммит, пути к lang-файлам
modrinth/                   ← тексты и поля для страницы на Modrinth
pack/                       ← корень ресурспака (то, что попадает в zip)
  pack.mcmeta               pack_format 34 = MC 1.21–1.21.1, описание в меню паков
  pack.png                  иконка (рисуется tools/make_icon.py)
  assets/<modid>/lang/ru_ru.json   ← собирается автоматически, руками не править
upstream/<modid>/           ← оригинальные en_us.json (и ru_ru.json, если был) из репозитория мода
translations/<modid>.json   ← НАШИ строки и правки (главнее upstream/ru_ru.json)
translations/<modid>.extra.json ← ключи других версий мода и ключи, которые мод забыл положить в en_us.json
tools/
  merge.py                  сборка ru_ru.json + отчёт о пропусках и плейсхолдерах
  build.sh                  merge + упаковка в dist/
  update_upstream.py        подтянуть новую версию мода и показать изменения
```

## Как обновлять под новую версию мода
```bash
tools/update_upstream.py ars_elemental <тег-или-коммит>   # покажет NEW / CHANGED / REMOVED
# перевести NEW, проверить CHANGED → правки в translations/ars_elemental.json
# обновить version/ref в mods.json
tools/build.sh
```
Чтобы исправить любую строку, впишите её ключ с новым текстом в `translations/<modid>.json`.

## Что не переводилось
- Книги Patchouli (`patchouli_books/worn_notebook`) в Ars 'n Spells и Flavors & Delight. В Ars Nouveau 5.x своя система документации, и эти книги в игре не отображаются. Их текст для новой системы уже есть в lang-файлах, и он переведён.
- Названия ритуалов «Arcane Permanence» и «Locate Structure» в Ars Additions: мод вписывает их прямо в код (`getLangName()`), поэтому ресурспаком их не перевести.
- Идентификаторы настроек и аргументы команд (`iss_primary`, `mana_well_range`, `/ans journal` и т.п.) оставлены как есть.
