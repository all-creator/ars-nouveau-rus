# Данные для страницы на Modrinth

Всё, что нужно вставить при создании проекта (Create a project → Resource Pack).

| Поле | Значение |
|---|---|
| Name | `Ars Nouveau: Русский перевод` |
| URL (slug) | `ars-nouveau-rus` *(`ars-nouveau-ru-translation` уже занят)* |
| Summary | `Полный русский перевод Ars Nouveau и аддонов: Ars Elemental, Ars 'n Spells, Ars Additions, Ars Controle, Flavors & Delight и других. Единые термины, книга переведена.` |
| Icon | `dist/icon-512.png` *(нарисована скриптом, написанным ИИ; по правилам Modrinth 6.2 картинки на странице не должны быть созданы ИИ — лучше заменить своей)* |
| Categories | Features: **Locale** · Categories: **Modded** |
| Environment | Client-side |
| License | **GPL-3.0-only** — совместима с GPL/LGPL-лицензиями переведённых модов (Ars Elemental, Ars 'n Spells, Ars Additions и др.) |
| Source code | `https://github.com/all-creator/ars-nouveau-rus` — GPL требует, чтобы исходники были доступны |
| Issues | `https://github.com/all-creator/ars-nouveau-rus/issues` |
| AI disclosure | включить **Contains AI-generated content** (правила Modrinth, раздел 6.1) |

**Версия (Upload version):**
- файл: `dist/Ars Nouveau RU.zip`
- Version number: `1.1.0`
- Version title: `1.1.0 — Ars Nouveau 5.14.0`
- Loaders: **Minecraft** (для ресурспаков) · Game versions: **1.21.1**
- Release channel: Release
- Dependencies (необязательно, «optional»): Ars Nouveau и аддоны — чтобы пак показывался на их страницах в разделе зависимых проектов. Ars Elixirum не указывать, пока его перевод не входит в архив.

Описание проекта (Description) — содержимое [description.md](description.md). Оно повторяет README.md без ссылки на DEVELOPMENT.md: при изменении README обновите и его.

## Лицензии и права

- **Ars Nouveau** — «все права защищены»: ассеты нельзя распространять без разрешения автора. Поэтому в пак входят только наши 9 строк, а официальный перевод игра берёт из самого мода.
- **Ars Elixirum** — Obscuria Modding License: перевод можно опубликовать только с письменного разрешения автора (`obscurialithium@gmail.com` или Discord). До тех пор в `mods.json` стоит `"publish": false`, и `tools/build.sh` не кладёт его в архив. Для личной сборки со всеми модами — `ALL=1 tools/build.sh`.
- Остальные моды — GPL-3.0, LGPL-3.0, LGPL-2.1 или public domain; перевод распространяется под GPL-3.0 (файл `LICENSE` лежит в репозитории и в архиве).
