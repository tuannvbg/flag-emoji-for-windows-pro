# 🚀 Flag Emoji for Windows Pro (`COLRv1` + `CBDT` Гибридный движок)

**🌐 Язык / Language / Ngôn ngữ / 语言:**
🇺🇸 [English](README.md) | 🇻🇳 [Tiếng Việt](README.vi.md) | 🇨🇳 [中文 (Chinese)](README.zh.md) | 🇷🇺 **Русский (Russian)**

![Витрина 262 флагов и Unicode 18.0](assets/full_showcase.png)

<div align="center">
  <p>
    <a href="https://github.com/tuannvbg/flag-emoji-for-windows-pro/releases">
      <img src="https://img.shields.io/github/downloads/tuannvbg/flag-emoji-for-windows-pro/total?label=Downloads&style=flat" alt="Downloads"/>
    </a>
    <a href="https://github.com/tuannvbg/flag-emoji-for-windows-pro/stargazers">
      <img src="https://img.shields.io/github/stars/tuannvbg/flag-emoji-for-windows-pro?color=green&label=Stars&style=flat" alt="Stars"/>
    </a>
    <a href="https://github.com/tuannvbg/flag-emoji-for-windows-pro/subscription">
      <img src="https://img.shields.io/github/watchers/tuannvbg/flag-emoji-for-windows-pro?color=green&label=Watchers&style=flat" alt="Watchers"/>
    </a>
    <a href="https://github.com/tuannvbg/flag-emoji-for-windows-pro/forks">
      <img src="https://img.shields.io/github/forks/tuannvbg/flag-emoji-for-windows-pro?label=Forks&style=flat-square" alt="Forks"/>
    </a>
  </p>
</div>


> 🌐 **[Витрина (4 языка)](https://tuannvbg.github.io/flag-emoji-for-windows-pro)** • 📋 **[Журнал изменений (`v2.0.0`)](CHANGELOG.ru.md)** • 🛠️ **[Инженерное руководство](ENGINEERING_NOTES.ru.md)** • 🔤 **Unicode 1.0 → 18.0** • 🪟 **Win11 Pure Hybrid (`13.64 MB`)** • 🖥️ **Ultra HD 8-Strike (`20→192px`)** • 📱 **Темы Honor / Huawei `.hwt`** • ✅ **Решает Issue #3**


**Универсальный гибридный движок эмодзи для Windows 11, Windows 10 и Android / Honor MagicOS.**  
Объединяет штатные векторы **3D `COLRv1`** из Windows 11 с **7 079+ четкими битмапами `CBDT/CBLC`**, **всеми 262 флагами стран и регионов**, **3 136 ZWJ-последовательностями с оттенками кожи** и полной поддержкой **Unicode 17.0 и 18.0** в чистом модульном конвейере.

👉 **[Открыть интерактивную витрину и галерею отладки на 4 языках](https://tuannvbg.github.io/flag-emoji-for-windows-pro)**

---

📋 **[Полный журнал изменений (`v1.0.0` → `v2.0.0`)](CHANGELOG.ru.md)** | 🌐 **Трилогия экосистемы:** [Поколение 1 (`unicode-flags-for-windows`)](https://github.com/tuannvbg/unicode-flags-for-windows) • **Поколение 2 (`flag-emoji-for-windows-pro`)** • [Поколение 3 (`universal-emoji-forge`)](https://github.com/tuannvbg/universal-emoji-forge)

---


## 🆕 Что нового в `v2.0.0` (`Typographic Precision Edition` — `PASS 100%`)

Развивая **гибридную архитектуру `COLRv1` + `CBDT` версии `v1.0.0`**, релиз **`v2.0.0`** внедряет полную стандартизацию типографических метрик OpenType, более плотную переработку слотов Shared-GID, 2x суперсэмплинг и автоматические 1-Click установщики:

1. **Точная синхронизация `hmtx` и фиксация высоты строки (`add_emoji_smart_cbdt_pro.py`):**
   * Выравнивает горизонтальную ширину шага (`advanceWidth = 2812`) и левый отступ (`lsb = 0`) для **100% переработанных слотов `COLR`** (`457` битмапов) и всех добавленных флагов/последовательностей — полностью устраняя слипание символов (`A🇻🇳B`) в браузерах на базе Chromium (Vivaldi, Chrome, Edge).
   * Фиксирует все 11 глобальных метрик границ и высоты строки (`head`, `hhea`, `OS/2`) с параметром `reorderTables=False` в полном соответствии с оригинальным `seguiemj.ttf` от Microsoft, сокращая общее число глифов `PureHybrid` с `65,352` (`v1.0`) до **`64,895 / 65,535` (всего `+12 GID`)**, а `FullHybrid` — с `65,527` до **`65,192 / 65,535`**, сохраняя от **65,077** до **58,456 свободных слотов `CBDT`** для Unicode 19.0+.
2. **Суперсэмплинг x2, динамический отступ теней и дисковый кэш (`colr2cbdt_3d_skia.py`):**
   * Рендерит в разрешении `218px` (`2x`) перед уменьшением `LANCZOS` до `109px` с динамическим отступом теней `5.5%`, многопроцессной обработкой, постоянным дисковым кэшем `.cbdt_cache` и ограничением `BearingY <= sTypoAscender` против обрезки (**0 обрезанных битмапов**).
3. **1-Click UAC `.bat` и `.reg` автоустановщики + 4-язычный набор QA (`EN / VI / ZH / RU`):**
   * Автоматически генерирует скрипты `Install_<font>.bat` (с запросом прав администратора UAC) и UTF-16 LE `Install_<font>.reg` (`Restore_Stock_SegoeUIEmoji.bat` для отката к оригиналу), а также бинарный аудитор `audit_typographic_metrics.py` (`PASS 100%`) и браузерный компаратор без перезагрузки ПК `build_vivaldi_qa.py`.

   ![Сравнение типографики и защиты от обрезки v1.0 и v2.0](assets/v1_vs_v2_qa.png)  
   *Построчная проверка в Chromium / Vivaldi (`14px → 72px`): штатный `seguiemj.ttf` (Колонка #1), `v1.0` (Колонка #2) и `v2.0` (`PASS 100%`, Колонка #3).*

   ![Аудит бюджета глифов OpenType и типографики PASS 100% v2.0](assets/glyph_budget_proof_v2.png)  
   *Бинарный аудит `v2.0` (`fontTools`): `PureHybrid` оптимизирован до `64,895 / 65,535` (`+12 GID`), `FullHybrid` — до `65,192 / 65,535` с результатом `PASS 100%` по всем 4 проверкам.*

### ⚡ Команды быстрой 1-Click установки, сборки и бенчмарков для разработчиков (`v2.0.0`)

* **Установка в 1 клик (Windows 11 / 10):**  
  Дважды щелкните автоматически созданный файл `Install_<имя_шрифта>.bat` (запросит права администратора UAC, скопирует шрифт в `C:\Windows\Fonts\` и импортирует `Install_<имя_шрифта>.reg`), затем перезапустите браузер.
* **Сборка полной 3D-гибридной версии (`Win11 + Win10` — `65,192 / 65,535` GID):**
  ```bash
  python colr2cbdt_3d_skia.py seguiemj.ttf seguiemj_full_base_v2.ttf --lang ru && python add_emoji_smart_cbdt_pro.py seguiemj_full_base_v2.ttf NotoColorEmoji.ttf Twemoji.Mozilla_cbdt.ttf seguiemj_full_3d_v2.ttf --lang ru
  ```
* **Воспроизведение аудита бюджета глифов OpenType, слотов `CBDT` и проверки `PASS 100%`:**
  ```bash
  python -c "from fontTools.ttLib import TTFont; files=[('Microsoft Stock (seguiemj.ttf)', 'seguiemj.ttf'), ('Win11 PureHybrid v2.0 (13.64 MB)', 'seguiemj_pc_3d_v2.ttf'), ('Win11+Win10 FullHybrid v2.0', 'seguiemj_full_3d_v2.ttf')]; print(f'{\"Font Edition\":<38} | {\"Total GID\":<14} | {\"COLR Vectors\":<12} | {\"CBDT Bitmaps\":<14} | {\"Free CBDT Slots\"}'); print('-'*98); [print(f'{n:<38} | {len(TTFont(p).getGlyphOrder()):>6}/65535   | {len(TTFont(p)[\"COLR\"].table.BaseGlyphRecordArray.BaseGlyphRecord) if \"COLR\" in TTFont(p) else 0:>12} | {len(next(iter(TTFont(p)[\"CBDT\"].strikeData))) if \"CBDT\" in TTFont(p) else 0:>6}/65535   | {(65535 - (len(next(iter(TTFont(p)[\"CBDT\"].strikeData))) if \"CBDT\" in TTFont(p) else 0)):>15}') for n,p in files]" && python audit_typographic_metrics.py seguiemj.ttf seguiemj_full_3d_v2.ttf --lang ru
  ```
* **Визуальное сравнение в браузере без перезагрузки (`14px → 72px`):**
  ```bash
  python build_vivaldi_qa.py seguiemj.ttf seguiemj_pc_base_v2.ttf seguiemj_pc_3d_v2.ttf --lang=ru
  ```

---

## ✨ Ключевые архитектурные прорывы

1. **Режим Pure PC Hybrid (`--pc-hybrid` — `13.59 МБ`):**  
   Вместо раздувания шрифта Windows 11 лишними растрами, `--pc-hybrid` создает минимальную оболочку `CBDT` на 1 эталонный глиф (`12.34 МБ`) и внедряет только недостающие **262 флага + Unicode 18.0** (`13.59 МБ` в итоге) — сохраняя **100% нативные векторы `COLRv1`** для всех встроенных эмодзи и ZWJ-серий Windows 11.
2. **Независимые слои `COLRv1` и `CBDT` + запас вместимости на столетия (переработка слотов):**  
   Нативная векторная таблица `COLRv1` от Microsoft остаётся **на 100% нетронутой** (`0` добавленных векторных глифов — при будущих обновлениях Windows компания Microsoft сама управляет своим векторным бюджетом). В то же время наш независимый растровый слой `CBDT` за счёт переработки избыточных внутренних слотов компонентов `COLR` (`recyclable_step1`) использует всего **`458` слотов** в версии `PureHybrid` (итого `65 352 / 65 535`) или **`7 079` слотов** в версии `FullHybrid` (итого `65 527 / 65 535`). Это позволяет уже сегодня упаковать все **3 136 динамических ZWJ-последовательностей с разными людьми и оттенками кожи** (*держащиеся за руки `🧑🏻‍🤝‍🧑🏼`*, *облако драки `👩🏿‍😶‍🌫️‍👩🏾`*, *заячьи ушки `👩🏿‍🐰‍👩🏾`*, *борьба `👩🏿‍🤼‍👩🏾`*, *артисты балета `🧑🏻‍🩰`*) + **262 флага** + **Unicode 18.0**, оставляя **`65 535 - 7 079 = 58 456` свободных слотов `CBDT`** — этого запаса хватит для **Unicode 19.0, 20.0+ на столетия вперёд**.
> **💡 Техническое примечание: почему `64,895 – 65,192 / 65,535` в таблице `maxp` НЕ означает нехватку места для Unicode 19.0+?**
>
> На первый взгляд цифры `64,895+ / 65,535` глифов в таблице `maxp` заставляют многих разработчиков (и даже топовые ИИ-модели!) думать, что в шрифте осталось всего несколько сотен свободных слотов до 16-битного потолка OpenType (`uint16`). **На самом деле более 58,456 – 65,077 растровых слотов остаются полностью свободными!**
>
> * **Аналогия «Один почтовый адрес — разные этажи»:** Представьте каждый `GlyphID` как **номер дома** внутри шрифта. Штатный `seguiemj.ttf` от Microsoft уже зарегистрировал более 61 000 адресов исключительно для хранения мелких внутренних векторных подкомпонентов (глаз, бровей, градиентов теней) на **первом этаже (`COLRv1`)**. Эти внутренние адреса *никогда* не вызываются напрямую раскладкой клавиатуры (`cmap`) или правилами лигатур (`GSUB`).
> * **Переработка слотов без коллизий (Zero-Collision Slot Recycling):** Вместо строительства новых домов в конце улицы (раздувая `maxp` до предела 65 535), наш движок блокирует все активные адреса (`protected_glyphs`: системные глифы, `cmap`, последовательности `GSUB` и базовые записи `BaseGlyph` таблицы `COLR`) и **повторно использует пустующий верхний этаж (битмапы `CBDT`)** этих безопасных подкомпонентных адресов `COLR`.
> * **100% независимость слоев:** Рендерер `COLRv1` в Windows 11 заходит только на первый этаж для сборки штатных векторов, тогда как растровый рендерер `CBDT` обращается только на верхний этаж за флагами и эмодзи Unicode 18.0/19.0+ — **они никогда не пересекаются и не перезаписывают друг друга**.
> * **Запас прочности на столетия:** Даже если Unicode 19.0, 20.0 или 25.0 добавит тысячи новых эмодзи, число адресов в `maxp` останется практически неизменным, задействуя **58,456 – 65,077 свободных слотов `CBDT`**.

3. **Apple + Noto Ultra HD 8-Strike (`20 → 192px`):**  
   Скрипт `make_apple_multistrike.py` удаляет `COLR/CPAL` и в многопоточном режиме масштабирует мастер-шрифт `192px` в **8 четких размеров PPEM (`20, 32, 40, 48, 64, 96, 160, 192 px`)** — превосходя 7-уровневый лимит Apple Color Emoji для экранов 2K/4K.
4. **Нативный System Fallback на Honor MagicOS / Android (`FALLBACK_CHARS`):**  
   Синхронизирует `VS16` (`U+FE0F`) в таблицу **`cmap` Format 14 (UVS)** для мобильных клавиатур и удаляет текстовые стрелки (`→`, `➔`, `➜`, `⇒`) и тире (`—`, `–`, `―`) из `cmap` — активируя штатный системный fallback Android, чтобы знаки препинания в чатах никогда не пропадали.

> **На 100% решает [Chasmical/flag-emojis-for-windows#3](https://github.com):** Преодолевает лимит 65 535 глифов OpenType и обеспечивает полную поддержку ZWJ с разными оттенками кожи для **Unicode 17.0, 18.0 и будущих версий** с помощью HarfBuzz + Skia и умной переработки слотов!

---
## 💡 Дорожная карта и идеи для сообщества

* **Кросс-табличный мультиплатформенный гибрид (`COLRv1 + sbix + CBDT` с общими `GID`):**  
  Поскольку наш движок уже объединяет нативный `COLRv1` и `CBDT` через **общие Glyph ID (`Shared GID`)** и умеет собирать многоразмерные таблицы `sbix` (`make_apple_multistrike.py`), следующим шагом станет упаковка **`COLRv1 + sbix + CBDT`** (или **`sbix + CBDT`**) в один универсальный файл `.ttf` — это обеспечит нативный рендеринг одновременно на **Windows 10/11** (`COLRv1`/`CBDT`), **Android** (`CBDT`) и **macOS / iOS / Adobe** (`sbix`) без раздувания таблицы `GID`. *(Приглашаем участников сообщества с устройствами macOS/iOS к совместному тестированию и развитию!)*

## 📦 4 оптимизированные редакции

| Редакция | Целевая платформа | Время сборки | Размер | Техническая архитектура |
| :--- | :--- | :---: | :---: | :--- |
| **Win11 Pure Hybrid** (`--pc-hybrid`) | **Windows 11 ПК** | ~60 сек | **13.59 МБ** | 100% нативные векторы `COLRv1` для Win11 + `CBDT` для 262 флагов и Unicode 18.0 |
| **Win10 / Full Hybrid** (`109px`) | **Windows 10 и старые ПО** | ~5 мин | **40.94 МБ** | Полный `COLRv1` + **7 079** 3D-битмапов `109px` (3 136 ZWJ + 262 флага + U18.0) |
| **Ultra HD 8-Strike** (`20 → 192px`) | **Экраны 2K/4K (как Apple)** | ~7 мин | **~110 МБ** | Чистый растр 3D в **8 размерах (`20, 32, 40, 48, 64, 96, 160, 192 px`)**, без `COLR` |
| **Honor / Huawei `.hwt`** | **MagicOS / EMUI (Android)** | ~5 сек | **31.94 МБ** | **7 079** 3D-битмапов + **342 `VS16`** Format 14 + **6 144 `GSUB`** правил + System Fallback |

---

## 🚀 Быстрый старт и команды CLI

### 1. Установка зависимостей
Поместите `seguiemj.ttf` (Windows 11), `NotoColorEmoji.ttf` (CBDT U18.0), `Twemoji.Mozilla_cbdt.ttf` (262 флага) и `template.hwt` (для темы Honor) в папку проекта:
```bash
pip install -r requirements.txt
```

### 2. Сборка Windows 11 Pure Hybrid (`--pc-hybrid` — рекомендуется, `13.59 МБ`)
```bash
python colr2cbdt_3d_skia.py seguiemj.ttf seguiemj_pc_base.ttf --pc-hybrid
python add_emoji_smart_cbdt_pro.py seguiemj_pc_base.ttf NotoColorEmoji.ttf Twemoji.Mozilla_cbdt.ttf seguiemj_win11_hybrid.ttf
```

### 3. Сборка полного 3D-пакета и темы Honor / Huawei `.hwt`
```bash
python colr2cbdt_3d_skia.py seguiemj.ttf seguiemj_3d_pro.ttf
python add_emoji_smart_cbdt_pro.py seguiemj_3d_pro.ttf NotoColorEmoji.ttf Twemoji.Mozilla_cbdt.ttf seguiemj_3d_pro_final.ttf
python merge_emoji_into_honor_font_pro.py template.hwt seguiemj_3d_pro_final.ttf Win11_3D_Honor.hwt
```

### 4. Сборка Apple + Noto Ultra HD 8-Strike (`20, 32, 40, 48, 64, 96, 160, 192 px`)
```bash
python colr2cbdt_3d_skia.py seguiemj.ttf seguiemj_192_base.ttf --ppem 192 --strip-colr
python add_emoji_smart_cbdt_pro.py seguiemj_192_base.ttf NotoColorEmoji.ttf Twemoji.Mozilla_cbdt.ttf seguiemj_192_final.ttf
python make_apple_multistrike.py seguiemj_192_final.ttf Win11_Ultra8Strikes_3D.ttf
```

---

## 💻 Инструкция по установке

* **Windows 11 / 10 (безопасный метод через `.reg` — рекомендуется):**
  1. Нажмите правой кнопкой мыши на выбранный файл шрифта (`seguiemj_win11_hybrid.ttf`, `seguiemj_3d_pro_final.ttf` или `Win11_Ultra8Strikes_3D.ttf`) → выберите **Установить для всех пользователей (Install for all users)**, чтобы система скопировала его в `C:\Windows\Fonts\`.
  2. Дважды щелкните по файлу `Install_Win11_Hybrid_Emoji.reg` (перенаправляет ключ `"Segoe UI Emoji (TrueType)"` в `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Fonts` на новый шрифт без перезаписи защищенного системного файла Microsoft) и перезагрузите ПК или браузер.
  3. Чтобы вернуться к стандартному шрифту, просто запустите `Restore_Default_SegoeUIEmoji.reg`.
* **Honor / Huawei (MagicOS / EMUI):**  
  Скопируйте `Win11_3D_Honor.hwt` в папку `Внутренняя память/Honor/Themes/` (или `Huawei/Themes/`), откройте приложение **Темы (Themes)** → **Я (Me)** → **Темы (Themes)** и нажмите **Применить (Apply)**.

---

## 🙏 Благодарности и используемые инструменты

Проект стал возможен благодаря следующим библиотекам с открытым исходным кодом, инструментам разработки и ИИ-помощникам:

### 1. Основные библиотеки и Open-Source проекты
* **[FontTools](https://github.com)** — создан **Юстом ван Россумом (Just van Rossum)**, поддерживается **Бехдадом Эсфахбодом (Behdad Esfahbod)** и командой **Google Fonts**; используется для работы с бинарными таблицами OpenType/TrueType (`COLR`, `CPAL`, `CBDT`, `CBLC`, `GSUB`, `cmap`).
* **[Skia](https://skia.org) & [skia-python](https://github.com)** — 2D-графический движок от **Google** (Python-биндинги от **Коты Ямагути / Kota Yamaguchi**); используется для растеризации векторных глифов `COLRv1` / `COLRv0` в растры высокого разрешения.
* **[HarfBuzz](https://github.io) & [uHarfBuzz](https://github.com)** — создан **Бехдадом Эсфахбодом (Behdad Esfahbod)**; движок шейпинга текста OpenType для сборки сложных ZWJ-последовательностей с несколькими людьми и оттенками кожи.
* **[pngquant](https://pngquant.org)** — создан **Корнелом Лесиньским (Kornel Lesiński / PorneL)**; компрессор PNG с потерями, уменьшающий размер таблицы `CBDT` до 75% с полным сохранением альфа-канала прозрачности.
* **[Pillow (PIL Fork)](https://python-pillow.org)** — изначально создан **Фредриком Лундом (Fredrik Lundh)** (`PIL`), поддерживается **Джеффри А. Кларком (Jeffrey A. Clark / aclark4life)** и сообществом; используется для попиксельной обрезки границ, ресемплинга `LANCZOS` и квантования `FASTOCTREE` на мобильных устройствах.
* **[Chasmical/flag-emojis-for-windows](https://github.com)** — создан **Chasmical**; первоначальное вдохновение для добавления всех флагов в Windows.

### 2. Среды разработки и клавиатуры (ПК и мобильные устройства)
* **Windows ПК:** **Notepad++** (быстрое редактирование исходного кода) и **UniKey** (стандартная вьетнамская клавиатура).
* **Android Mobile:** **Termux** и **Pydroid 3** (терминал и среда выполнения Python прямо на смартфоне для мгновенной отладки), а также **Vikey** и **Laban Key** (удобный ввод текста во время исследований и мобильного тестирования).

### 3. ИИ-помощники
* **Google Gemini**, **xAI Grok**, **OpenAI ChatGPT**, **ByteDance Dola AI** и **Microsoft Copilot** — незаменимые помощники в анализе бинарных структур OpenType, оптимизации многопоточных алгоритмов и реальном кроссплатформенном тестировании на Windows и Android.
