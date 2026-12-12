# 🚀 Flag Emoji for Windows Pro (`COLRv1` + `CBDT` Hybrid Engine)

**🌐 Language / Ngôn ngữ / 语言 / Язык:**
🇺🇸 **English** | 🇻🇳 [Tiếng Việt](README.vi.md) | 🇨🇳 [中文 (Chinese)](README.zh.md) | 🇷🇺 [Русский (Russian)](README.ru.md)

![262 Flags & Unicode 18.0 Showcase](assets/full_showcase.png)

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


> 🌐 **[Live Showcase (4 Languages)](https://tuannvbg.github.io/flag-emoji-for-windows-pro)** • 📋 **[Changelog (`v2.0.0`)](CHANGELOG.md)** • 🛠️ **[Engineering Notes](ENGINEERING_NOTES.md)** • 🔤 **Unicode 1.0 → 18.0** • 🪟 **Win11 Pure Hybrid (`13.64 MB`)** • 🖥️ **Ultra HD 8-Strike (`20→192px`)** • 📱 **Honor / Huawei `.hwt` Ready** • ✅ **Solves Issue #3**


**The Ultimate All-in-One Emoji Engine for Windows 11, Windows 10 & Android / Honor MagicOS.**  
Combines native Windows 11 **3D `COLRv1`** vectors with **7,079+ crisp `CBDT/CBLC` bitmaps**, **all 262 country & subdivision flags**, **3,136 native multi-skin-tone ZWJ sequences**, and **full Unicode 17.0 & 18.0** support in a clean, modular binary pipeline.

👉 **[Explore the 4-Language Interactive Showcase & Debug Gallery](https://tuannvbg.github.io/flag-emoji-for-windows-pro)**

---

📋 **[Full Changelog (`v1.0.0` → `v2.0.0`)](CHANGELOG.md)** | 🌐 **Ecosystem Trilogy:** [Gen 1 (`unicode-flags-for-windows`)](https://github.com/tuannvbg/unicode-flags-for-windows) • **Gen 2 (`flag-emoji-for-windows-pro`)** • [Gen 3 (`universal-emoji-forge`)](https://github.com/tuannvbg/universal-emoji-forge)

---

## 🆕 What's New in `v2.0.0` (`Typographic Precision Edition` — `PASS 100%`)

Building upon the **`v1.0.0` Hybrid `COLRv1` + `CBDT` architecture** below, **`v2.0.0`** introduces full OpenType metric standardization, tighter Shared-GID recycling, 2x supersampling, and automated 1-Click installers:

1. **Exact `hmtx` & Line-Height Lock (`add_emoji_smart_cbdt_pro.py`):**
   * Synchronizes `advanceWidth = 2812` and `lsb = 0` across **100% of recycled `COLR` slots** (`457` bitmaps) and newly injected flags/sequences—eliminating tight inline spacing (`A🇻🇳B`) in Chromium browsers (Vivaldi, Chrome, Edge).
   * Locks all 11 global bounding-box and line-height metrics (`head`, `hhea`, `OS/2`) with `reorderTables=False` to match stock Microsoft `seguiemj.ttf` 100%, reducing `PureHybrid` glyph count from `65,352` (`v1.0`) down to **`64,895 / 65,535` (`+12 GIDs`)** and `FullHybrid` from `65,527` down to **`65,192 / 65,535`**—while preserving **65,077** to **58,456 free `CBDT` slots** for Unicode 19.0+.
2. **2x Supersampling, Dynamic Padding & Disk Cache (`colr2cbdt_3d_skia.py`):**
   * Renders at `218px` (`2x`) before `LANCZOS` downscaling to `109px` with `5.5%` dynamic shadow padding, multi-process workers, persistent `.cbdt_cache` disk caching, and `BearingY <= sTypoAscender` anti-clipping (**0 clipped bitmaps**).
3. **1-Click UAC `.bat` & `.reg` Auto-Installer + 4-Language QA Suite (`EN / VI / ZH / RU`):**
   * Automatically generates admin-elevated `Install_<font>.bat` + UTF-16 LE `Install_<font>.reg` scripts (`Restore_Stock_SegoeUIEmoji.bat` to revert), plus `audit_typographic_metrics.py` (`PASS 100%`) and `build_vivaldi_qa.py` (zero-reboot `@font-face` browser comparator).

   ![v1.0 vs v2.0 Typographic & Anti-Clipping QA](assets/v1_vs_v2_qa.png)  
   *Side-by-side Chromium/Vivaldi verification (`14px → 72px`): stock `seguiemj.ttf` (Col #1), `v1.0` (Col #2), and `v2.0` (`PASS 100%`, Col #3).*

   ![v2.0 OpenType Glyph Budget & Typographic PASS 100% Audit](assets/glyph_budget_proof_v2.png)  
   *`v2.0` binary audit (`fontTools`): `PureHybrid` reduced to `64,895 / 65,535` (`+12 GIDs`) and `FullHybrid` reduced to `65,192 / 65,535` with `PASS 100%` across all 4 typographic checks.*

### ⚡ `v2.0.0` Quick Install, Build & Developer Benchmark Commands

* **1-Click Install (Windows 11 / 10):**  
  Double-click the auto-generated `Install_<font_name>.bat` (requests UAC admin rights, copies the font to `C:\Windows\Fonts\`, and imports `Install_<font_name>.reg`), then restart your browser.
* **Build Full 3D Hybrid (`Win11 + Win10` — `65,192 / 65,535` GIDs):**
  ```bash
  python colr2cbdt_3d_skia.py seguiemj.ttf seguiemj_full_base_v2.ttf --lang en && python add_emoji_smart_cbdt_pro.py seguiemj_full_base_v2.ttf NotoColorEmoji.ttf Twemoji.Mozilla_cbdt.ttf seguiemj_full_3d_v2.ttf --lang en
  ```
* **Reproduce OpenType Glyph & `CBDT` Slot Budget Audit + `PASS 100%` Check:**
  ```bash
  python -c "from fontTools.ttLib import TTFont; files=[('Microsoft Stock (seguiemj.ttf)', 'seguiemj.ttf'), ('Win11 PureHybrid v2.0 (13.64 MB)', 'seguiemj_pc_3d_v2.ttf'), ('Win11+Win10 FullHybrid v2.0', 'seguiemj_full_3d_v2.ttf')]; print(f'{\"Font Edition\":<38} | {\"Total GID\":<14} | {\"COLR Vectors\":<12} | {\"CBDT Bitmaps\":<14} | {\"Free CBDT Slots\"}'); print('-'*98); [print(f'{n:<38} | {len(TTFont(p).getGlyphOrder()):>6}/65535   | {len(TTFont(p)[\"COLR\"].table.BaseGlyphRecordArray.BaseGlyphRecord) if \"COLR\" in TTFont(p) else 0:>12} | {len(next(iter(TTFont(p)[\"CBDT\"].strikeData))) if \"CBDT\" in TTFont(p) else 0:>6}/65535   | {(65535 - (len(next(iter(TTFont(p)[\"CBDT\"].strikeData))) if \"CBDT\" in TTFont(p) else 0)):>15}') for n,p in files]" && python audit_typographic_metrics.py seguiemj.ttf seguiemj_full_3d_v2.ttf --lang en
  ```
* **Zero-Reboot Side-by-Side Browser QA (`14px → 72px`):**
  ```bash
  python build_vivaldi_qa.py seguiemj.ttf seguiemj_pc_base_v2.ttf seguiemj_pc_3d_v2.ttf --lang=en
  ```


---

## ✨ Core Architectural Breakthroughs

1. **Pure PC Hybrid Mode (`--pc-hybrid` — `13.59 MB`):**  
   Instead of bloating Windows 11 fonts with redundant bitmaps, `--pc-hybrid` builds a minimal 1-glyph `CBDT` shell (`12.34 MB`) and injects only the **262 missing flags + Unicode 18.0** (`13.59 MB` final)—preserving **100% lossless native `COLRv1` vectors** for all built-in Windows 11 emojis and ZWJ sequences.
2. **Independent `COLRv1` & `CBDT` Layers + Century-Scale Capacity (Slot Recycling):**  
   Microsoft's native `COLRv1` vector table remains **100% untouched** (`3,487` base vectors, `0` added—so Microsoft handles its own vector budget when Windows updates). Meanwhile, our independent `CBDT` bitmap layer uses only **`458` slots** (`PureHybrid`, `65,352 / 65,535` total) or **`7,079` slots** (`FullHybrid`, `65,527 / 65,535` total) by recycling redundant internal `COLR` component slots (`recyclable_step1`). This packs **3,136 dynamic multi-person & multi-skin-tone ZWJ sequences** (*Neutrals Holding Hands `🧑🏻‍🤝‍🧑🏼`*, *Fight Cloud `👩🏿‍😶‍🌫️‍👩🏾`*, *Bunny Ears `👩🏿‍🐰‍👩🏾`*, *Wrestling `👩🏿‍🤼‍👩🏾`*, *Ballet Dancers `🧑🏻‍🩰`*) + **262 flags** + **Unicode 18.0** today—while leaving **`65,077` (`PureHybrid`) to `58,456` (`FullHybrid`) free `CBDT` slots**, enough headroom for **Unicode 19.0, 20.0+ for centuries to come**.

   ![OpenType Glyph & CBDT Budget Verification](assets/glyph_budget_proof.png)  
   *Binary audit (`fontTools`) comparing stock Windows 11 `seguiemj.ttf` (`3,487` COLR vectors) against `PureHybrid` (`65,077` free CBDT slots) and `FullHybrid` (`58,456` free CBDT slots).*
> **💡 Technical Note: Why `65,180 – 65,192 / 65,535` in `maxp` Does NOT Mean Running Out of Space for Unicode 19.0+?**
>
> At first glance, seeing `65,180+ / 65,535` glyphs in the `maxp` table leads many developers (and even top AI models!) to assume the font has only a few hundred slots left before hitting OpenType's 16-bit (`uint16`) ceiling. **In reality, over 58,456+ bitmap slots remain completely free!**
>
> * **The "Same Street Address, Different Floors" Analogy:** Imagine every `GlyphID` as a **house address** inside the font. Microsoft's stock `seguiemj.ttf` already registered over 61,000 addresses solely to store tiny internal vector sub-components (eyes, eyebrows, shading gradients) on the **Ground Floor (`COLRv1`)**. These sub-component addresses are *never* referenced directly by keyboard mappings (`cmap`) or ligature rules (`GSUB`).
> * **Zero-Collision Slot Recycling:** Instead of building new houses at the end of the street (bloating `maxp` toward 65,535), our engine locks all active addresses (`protected_glyphs`: system glyphs, `cmap`, `GSUB` sequences, and `COLR` `BaseGlyph` entries) and **reuses the empty Upper Floor (`CBDT` bitmap)** of those safe `COLR` sub-component addresses.
> * **100% Layer Independence:** Windows 11's `COLRv1` renderer only enters the Ground Floor to composite native vectors, while the `CBDT` bitmap renderer only visits the Upper Floor for flags and Unicode 18.0/19.0+ emojis—**never colliding or overwriting each other**.
> * **Century-Scale Headroom:** Even if Unicode 19.0, 20.0, or 25.0 adds thousands of new emojis, the `maxp` address count stays virtually flat while utilizing **58,456+ free `CBDT` slots**.

3. **Apple + Noto Ultra HD 8-Strike (`20 → 192px`):**  
   `make_apple_multistrike.py` strips `COLR/CPAL` and parallel-downscales a master `192px` font into **8 crisp PPEM strikes (`20, 32, 40, 48, 64, 96, 160, 192 px`)**—surpassing Apple Color Emoji's 7-strike ceiling for 2K/4K displays.
4. **MagicOS / Android System Fallback Mastery (`FALLBACK_CHARS`):**  
   Syncs `VS16` (`U+FE0F`) into **`cmap` Format 14 (UVS)** for mobile keyboards while stripping text arrows (`→`, `➔`, `➜`, `⇒`) and dashes (`—`, `–`, `―`) from `cmap`—triggering Android's native system font fallback so chat punctuation never renders blank.

> **100% Solves [Chasmical/flag-emojis-for-windows#3](https://github.com/Chasmical/flag-emojis-for-windows/issues/3):** Full HarfBuzz + Skia rasterization of every dynamic multi-skin-tone ZWJ sequence in Windows 11!


---

## 💡 Future Roadmap & Community Ideas

* **Cross-Table Multi-OS Hybrid (`COLRv1 + sbix + CBDT` Shared-GID Architecture):**  
  Since this engine already pairs native `COLRv1` with `CBDT` via **Shared Glyph IDs (`GID`)** and builds multi-strike `sbix` tables (`make_apple_multistrike.py`), the next architectural leap is packing **`COLRv1 + sbix + CBDT`** (or **`sbix + CBDT`**) into a single universal `.ttf` file—delivering native rendering across **Windows 10/11** (`COLRv1`/`CBDT`), **Android** (`CBDT`), and **macOS / iOS / Adobe Creative Suite** (`sbix`) with zero GID bloat. *(Community contributors with macOS/iOS devices are welcome to test and collaborate!)*

## 📦 4 Optimized Release Editions

| Edition | Target Platform | Build Time | Output Size | Technical Architecture |
| :--- | :--- | :---: | :---: | :--- |
| **Win11 Pure Hybrid** (`--pc-hybrid`) | **Windows 11 PC** | ~60s | **13.59 MB** | 100% native `COLRv1` vectors for Win11 emojis/ZWJ + `CBDT` for 262 flags & Unicode 18.0 |
| **Win10 / Full Hybrid** (`109px`) | **Windows 10 & Legacy Apps** | ~5m | **40.94 MB** | Full `COLRv1` + **7,079** `109px` 3D bitmaps (3,136 ZWJ families + 262 flags + U18.0) |
| **Ultra HD 8-Strike** (`20 → 192px`) | **2K/4K Displays (Apple-Style)** | ~7m | **~110 MB** | Pure bitmap 3D across **8 strikes (`20, 32, 40, 48, 64, 96, 160, 192 px`)**, zero `COLR` |
| **Honor / Huawei `.hwt`** | **MagicOS / EMUI (Android)** | ~5s | **31.94 MB** | **7,079** 3D bitmaps + **342 `VS16`** Format 14 + **6,144 `GSUB`** rules + System Fallback |

---

## 🚀 Quick Start & CLI Usage

### 1. Install Dependencies
Place `seguiemj.ttf` (Windows 11), `NotoColorEmoji.ttf` (CBDT U18.0), `Twemoji.Mozilla_cbdt.ttf` (262 flags), and `template.hwt` (for Honor `.hwt`) in the project folder:
```bash
pip install -r requirements.txt
```

### 2. Build Windows 11 Pure Hybrid (`--pc-hybrid` — Recommended, `13.59 MB`)
```bash
python colr2cbdt_3d_skia.py seguiemj.ttf seguiemj_pc_base.ttf --pc-hybrid
python add_emoji_smart_cbdt_pro.py seguiemj_pc_base.ttf NotoColorEmoji.ttf Twemoji.Mozilla_cbdt.ttf seguiemj_win11_hybrid.ttf
```

### 3. Build Full 3D Pack + Honor / Huawei `.hwt` Theme
```bash
python colr2cbdt_3d_skia.py seguiemj.ttf seguiemj_3d_pro.ttf
python add_emoji_smart_cbdt_pro.py seguiemj_3d_pro.ttf NotoColorEmoji.ttf Twemoji.Mozilla_cbdt.ttf seguiemj_3d_pro_final.ttf
python merge_emoji_into_honor_font_pro.py template.hwt seguiemj_3d_pro_final.ttf Win11_3D_Honor.hwt
```

### 4. Build Apple + Noto Ultra HD 8-Strike (`20, 32, 40, 48, 64, 96, 160, 192 px`)
```bash
python colr2cbdt_3d_skia.py seguiemj.ttf seguiemj_192_base.ttf --ppem 192 --strip-colr
python add_emoji_smart_cbdt_pro.py seguiemj_192_base.ttf NotoColorEmoji.ttf Twemoji.Mozilla_cbdt.ttf seguiemj_192_final.ttf
python make_apple_multistrike.py seguiemj_192_final.ttf Win11_Ultra8Strikes_3D.ttf
```

---

## 💻 How to Install

* **Windows 11 / 10 (Safe `.reg` Registry Method — Recommended):**
  1. Right-click your chosen font (`seguiemj_win11_hybrid.ttf`, `seguiemj_3d_pro_final.ttf`, or `Win11_Ultra8Strikes_3D.ttf`) → **Install for all users** (so Windows copies it into `C:\Windows\Fonts\`).
  2. Double-click `Install_Win11_Hybrid_Emoji.reg` (points `"Segoe UI Emoji (TrueType)"` in `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Fonts` to the new font without overwriting Microsoft's protected system file) and restart your PC or browser.
  3. To revert anytime, simply double-click `Restore_Default_SegoeUIEmoji.reg`.
* **Honor / Huawei (MagicOS / EMUI):**  
  Copy `Win11_3D_Honor.hwt` into `Internal Storage/Honor/Themes/` (or `Huawei/Themes/`), open the **Themes** app → **Me** → **Themes**, and tap **Apply**.

---

## 🙏 Acknowledgments & Supporting Tools

This project was made possible thanks to the incredible open-source libraries, development tools, and AI assistants below:

### 1. Core Libraries & Open-Source Projects
* **[FontTools](https://github.com)** — Created by **Just van Rossum** and maintained by **Behdad Esfahbod** & the **Google Fonts** team; used for binary manipulation of OpenType/TrueType tables (`COLR`, `CPAL`, `CBDT`, `CBLC`, `GSUB`, `cmap`).
* **[Skia](https://skia.org) & [skia-python](https://github.com)** — 2D graphics engine by **Google** (Python bindings by **Kota Yamaguchi**); used to rasterize `COLRv1` / `COLRv0` vector glyphs into high-resolution bitmaps.
* **[HarfBuzz](https://github.io) & [uHarfBuzz](https://github.com)** — Created by **Behdad Esfahbod**; OpenType text shaping engine used to compose multi-person and multi-skin-tone ZWJ sequences.
* **[pngquant](https://pngquant.org)** — Created by **Kornel Lesiński (PorneL)**; lossy PNG compressor reducing `CBDT` table sizes by up to 75% while preserving full alpha transparency.
* **[Pillow (PIL Fork)](https://python-pillow.org)** — Originally created by **Fredrik Lundh** (`PIL`) and maintained by **Jeffrey A. Clark (aclark4life)** & contributors; used for pixel-accurate bounding-box cropping, `LANCZOS` resampling, and `FASTOCTREE` mobile quantization.
* **[Chasmical/flag-emojis-for-windows](https://github.com)** — Created by **Chasmical**; original inspiration for bringing full flag emoji support to Windows.

### 2. Development Environments & Input Methods (PC & Mobile)
* **Windows PC:** **Notepad++** (high-speed source code editing) & **UniKey** (standard Vietnamese input method).
* **Android Mobile:** **Termux** & **Pydroid 3** (terminal and on-device Python runtime for instant testing), alongside **Vikey** & **Laban Key** (text input support throughout research and mobile debugging).

### 3. AI Assistants
* **Google Gemini**, **xAI Grok**, **OpenAI ChatGPT**, **ByteDance Dola AI**, and **Microsoft Copilot** — invaluable companions for analyzing OpenType binary structures, optimizing multi-threaded algorithms, and real-world cross-platform testing on Windows and Android.

## ⚖️ Artwork Copyright & Fair Use Attribution

* **Source Code (`MIT License`):** All Python build scripts, binary table manipulators, and web showcase files in this repository are licensed under the **MIT License**.
* **Emoji Artwork Trademarks:**
  * **Windows 11 Fluent 3D Emoji** (`Segoe UI Emoji`) artwork belongs to **Microsoft Corporation**.
  * **Noto Color Emoji** & **Blobmoji** artwork belongs to **Google LLC** (Apache 2.0 / SIL OFL).
  * **Twemoji** artwork belongs to **Twitter / X Corp** & **jdecked/twemoji** contributors (CC-BY 4.0).
  * **OpenMoji** artwork belongs to **OpenMoji** (CC-BY-SA 4.0).
  * **Proprietary Emoji Sets (Future Research & Educational Compatibility):** Any references or experimental tools supporting **Apple Color Emoji** (Apple Inc.), **JoyPixels** (JoyPixels Inc.), **Samsung One UI Emoji** (Samsung Electronics), **WhatsApp Emoji**, or **Facebook Emoji** are strictly intended for **personal educational, interoperability, and font-engineering research purposes only**. All respective trademarks and artwork copyrights belong solely to their original owners.

