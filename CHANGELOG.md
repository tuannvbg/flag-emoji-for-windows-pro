# 📋 Changelog — Flag Emoji for Windows Pro (`COLRv1` + `CBDT` Hybrid Engine)

**🌐 Language / Ngôn ngữ / 语言 / Язык:**  
🇺🇸 **English** | 🇻🇳 [Tiếng Việt](CHANGELOG.vi.md) | 🇨🇳 [中文 (Chinese)](CHANGELOG.zh.md) | 🇷🇺 [Русский (Russian)](CHANGELOG.ru.md)

⬅️ **[Back to Project Overview (`README.md`)](README.md)** | 🌐 **[Live 4-Language Showcase](https://github.io)**

All notable architectural upgrades, typographic precision fixes, and quality assurance tools for **`flag-emoji-for-windows-pro`** are documented in this changelog.

---

## [v2.0.0] — 2026-12-12 (`Typographic Precision Edition`)

### 🔍 Visual Before vs. After Comparison (Chromium / Vivaldi Verification)


| Version | Inline Spacing & Anti-Clipping Audit (`Vivaldi / Chrome`) | `audit_typographic_metrics.py` Status |
| :---: | :---: | :--- |
| **`v1.0.0` (Before)** | ![v1.0 Before QA](assets/v1_before_qa.png)<br>*`v1.0` (`seguiemj_pc_3d_final.ttf`): Recycled `COLR` slots retained legacy `hmtx` widths, causing tight spacing (`A🇻🇳B`) and uneven vertical alignment.* | ⚠️ `New Flags hmtx (2812): DIFF (262)` |
| **`v2.0.0` (After)** | ![v1.0 vs v2.0 QA](assets/v1_vs_v2_qa.png)<br>*`v2.0` (`seguiemj_pc_3d_v2.ttf`, Col #3): All 262 flags & sequences locked to `advanceWidth = 2812`, `lsb = 0`, and `BearingY <= sTypoAscender` across `14px → 72px`.* | 🎉 **`PASS 100%` (All 4 Checks)** |


---

### ✨ What's New & Fixed in `v2.0.0`

1. **Exact `hmtx` Synchronization for Shared-GID Slots (`add_emoji_smart_cbdt_pro.py`):**
   * Fixed horizontal advance widths (`advanceWidth = 2812`) and left sidebearings (`lsb = 0`) across **100% of recycled `COLR` slots** (`457` bitmaps) and newly injected flags/sequences—matching native Microsoft emojis (`😀`) pixel-for-pixel and eliminating tight inline spacing in Vivaldi, Chrome, and Edge.
   * Locked all 11 global bounding-box and line-height metrics (`head.xMin/yMin/xMax/yMax`, `hhea.ascent/descent/lineGap`, `OS/2.sTypoAscender/Descender/LineGap`, `usWinAscent/Descent`) with `reorderTables=False` to match stock Microsoft `seguiemj.ttf` 100%.
   * Reduced `PureHybrid` glyph count to **`64,895 / 65,535` (`+12 GIDs` over stock `64,883`)**—down from `65,352` in `v1.0.0`—by protecting `GSUB` targets and composite `glyf` components while preserving **65,077 free `CBDT` slots** for Unicode 19.0+.

2. **Supersampling x2, Dynamic Shadow Padding & Disk Cache (`colr2cbdt_3d_skia.py`):**
   * Added **2x Supersampling (`218px` → `109px` LANCZOS)** with dynamic bounding-box padding (`5.5%`) for smooth anti-aliased edges and zero 3D drop-shadow clipping.
   * Added **multi-process rendering (`ProcessPoolExecutor`)**, **persistent disk caching (`.cbdt_cache`)** for both single glyphs and HarfBuzz ZWJ sequences, **adaptive `pngquant` compression**, and real-time multi-language progress bars with **ETA**.
   * Enforced `CBDT / CBLC` `BearingY` anti-clipping limits below `OS/2.sTypoAscender` (**0 clipped bitmaps**).

3. **1-Click UAC `.bat` & `.reg` Auto-Installer Generation:**
   * `add_emoji_smart_cbdt_pro.py` now automatically generates ready-to-use `Install_<font>.bat` (automatic UAC admin elevation, `%WINDIR%\Fonts` copy, and Registry redirect) alongside `Install_<font>.reg`, `Restore_Stock_SegoeUIEmoji.bat`, and `Restore_Stock_SegoeUIEmoji.reg`.

4. **New 4-Language Quality Assurance & Audit Suite (`EN / VI / ZH / RU`):**
   * **`audit_typographic_metrics.py`:** Automated 4-layer binary auditor verifying `head/hhea/OS/2` global metrics (`11/11 PASS`), native Microsoft emoji `hmtx` integrity (`2,028/2,028 PASS`), 262 flags & U18+ `advanceWidth=2812` (`263/263 PASS`), and `CBDT/CBLC` anti-clipping (`0 clipped`).
   * **`build_vivaldi_qa.py`:** Interactive 1–3 font side-by-side HTML showcase generator (`vivaldi_qa_showcase.html`) featuring a live `14px → 72px` stress test and `Ascender/Descender` guide lines—requiring **zero system font installation or reboot** via local `@font-face` loading.

---

## [v1.0.0] — 2026-12-01 (`Initial Hybrid Architecture Release`)

### 🚀 Core Features
* **Hybrid `COLRv1` + `CBDT` Architecture:** Preserved native Windows 11 `3,487` `COLRv1` vector emojis untouched while injecting an independent `CBDT/CBLC` bitmap layer via Shared-GID slot recycling.
* **Complete Flag & Unicode 17.0 / 18.0 Coverage:** Added all **262 country & subdivision flags** (including England, Scotland, Wales, and Texas), **3,136 multi-person & multi-skin-tone ZWJ sequences** rendered via HarfBuzz + Skia, and full Unicode 17.0 / 18.0 codepoints.
* **Multi-Platform Release Editions:** Introduced `--pc-hybrid` (`13.59 MB`), Full 3D Hybrid (`40.94 MB`), Ultra HD 8-Strike (`20 → 192px` via `make_apple_multistrike.py`), and Honor / Huawei MagicOS `.hwt` theme packaging (`merge_emoji_into_honor_font_pro.py` with `cmap` Format 14 `VS16` sync and system fallback).
