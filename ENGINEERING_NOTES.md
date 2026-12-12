# 🛠️ Engineering Notes: Breaking the 65,535 Glyph Limit & Hybrid `COLRv1 + CBDT` Architecture (`v2.0.0`)

**🌐 Language / Ngôn ngữ / 语言 / Язык:**  
🇺🇸 **English** | 🇻🇳 [Tiếng Việt](ENGINEERING_NOTES.vi.md) | 🇨🇳 [中文 (Chinese)](ENGINEERING_NOTES.zh.md) | 🇷🇺 [Русский (Russian)](ENGINEERING_NOTES.ru.md)

⬅️ **[Project Overview (`README.md`)](README.md)** | 📋 **[Full Changelog (`CHANGELOG.md`)](CHANGELOG.md)** | 🌐 **[Live 4-Language Showcase](https://github.io)**

> **Practical Engineering Handbook** for **`flag-emoji-for-windows-pro`** (Generation 2 of the `tuannvbg` Emoji Trilogy alongside [unicode-flags-for-windows](https://github.com) and [universal-emoji-forge](https://github.com)). Documents binary font engineering across Windows 11/10, Chromium browsers, and rootless Honor / Huawei MagicOS `.hwt` themes.

---

## 📌 Table of Contents
1. [Shared-GID Slot Recycling ("Same Street Address, Different Floors")](#1-shared-gid-slot-recycling-same-street-address-different-floors)
2. [Surgical Unicode Filtering vs. Naive `GSUB` Diffing](#2-surgical-unicode-filtering-vs-naive-gsub-diffing)
3. [Optical Aspect-Ratio Locking for Uniform Flags](#3-optical-aspect-ratio-locking-for-uniform-flags)
4. [HarfBuzz + Skia Compositing for 3,136 Multi-Skin ZWJ Sequences](#4-harfbuzz--skia-compositing-for-3136-multi-skin-zwj-sequences)
5. [Windows 11 `GPOS` Compositing vs. MagicOS `VS16` & System Fallback](#5-windows-11-gpos-compositing-vs-magicos-vs16--system-fallback)
6. [v2.0.0 Binary & Benchmark Verification Summary](#6-v200-binary--benchmark-verification-summary)
7. [Supersampling, Adaptive Compression & Persistent Disk Cache](#7-supersampling-adaptive-compression--persistent-disk-cache)
8. [Android 13/14+ Rootless `COLRv1` `.hwt` Rules (`Minikin` + `Skia`)](#8-android-1314-rootless-colrv1-hwt-rules-minikin--skia)
9. [v2.0.0 Typographic Precision & Chromium Anti-Clipping Lock (`PASS 100%`)](#9-v200-typographic-precision--chromium-anti-clipping-lock-pass-100)

---

## 1. Shared-GID Slot Recycling ("Same Street Address, Different Floors")

* **The `65,535` `maxp` Trap:** Stock Windows 11 `seguiemj.ttf` registers **`64,883 / 65,535`** glyphs because over **61,000 GIDs** store internal `COLRv1` vector sub-components (eyes, eyebrows, gradients). Appending new glyphs blindly triggers OpenType's 16-bit (`uint16`) ceiling.
* **Ground Floor (`COLRv1`) vs. Upper Floor (`CBDT`):** Internal `COLRv1` sub-component GIDs are never referenced directly by `cmap` or `GSUB`. By protecting `cmap`, `GSUB` inputs/outputs (`tables=("GSUB",)`), composite `glyf` outlines, `COLR` `BaseGlyph` entries, and existing `CBDT` bitmaps, our engine safely reuses internal `COLR` sub-component GIDs (`recycled_set`) for the `CBDT` bitmap layer:
  * **`Win11 PureHybrid v2.0` (`--pc-hybrid`):** **`64,895 / 65,535`** `maxp` glyphs (**only `+12 GIDs`** over stock), **`458`** `CBDT` bitmaps, **`65,077`** free `CBDT` slots (`13.64 MB`).
  * **`Win11 + Win10 FullHybrid v2.0` (`109px`):** **`65,192 / 65,535`** `maxp` glyphs (**335 GIDs saved** vs. `v1.0`), **`7,079`** `CBDT` bitmaps, **`58,456`** free `CBDT` slots (`41.01 MB`).

  ![v2.0 OpenType Glyph Budget & Typographic PASS 100% Audit](assets/glyph_budget_proof_v2.png)

---

## 2. Surgical Unicode Filtering vs. Naive `GSUB` Diffing

* **The Problem:** Windows 11 positions over **1,600 family and couple sequences** dynamically via **`GPOS` coordinates** rather than single `GSUB` ligatures. Diffing `GSUB` blindly against `NotoColorEmoji.ttf` falsely flags those 1,624 native sequences as missing, bloating output to **1,912 bitmaps**.
* **The Solution (`U17_U18_SEQ_TRIGGERS`):** Filter `NotoColorEmoji.ttf` strictly through new Unicode 17.0/18.0+ codepoints alongside the 262 flags from `Twemoji.Mozilla_cbdt.ttf`, injecting **only 457 targeted bitmaps** (`259` ISO flags + `3` subdivision flags + `186` new ZWJ/skin sequences + `9` standalone U18.0 emojis) in **~35 seconds**.

---

## 3. Optical Aspect-Ratio Locking for Uniform Flags

* Square/tall flags (**Belgium `🇧🇪`**, **Switzerland `🇨🇭`**, **Vatican `🇻🇦`**, **Nepal `🇳🇵`**) appear taller than standard `3:2` flags (`🇻🇳`, `🇺🇸`, `🇬🇧`) under single-axis scaling.
* `build_resized_cbdt_glyph` constrains every flag inside a **`0.92 × ppem`** width by **`0.70 × ppem`** height box (`~100×76px` at `109ppem`) and vertically centers shorter flags relative to the baseline so all **262 flags** align uniformly across chat lines.

---

## 4. HarfBuzz + Skia Compositing for 3,136 Multi-Skin ZWJ Sequences

* Multi-person and dual-skin-tone ZWJ sequences (*Neutrals Holding Hands `🧑🏻‍🤝‍🧑🏼`*, *Fight Cloud `👩🏿‍😶‍🌫️‍👩🏾`*, *Bunny Ears `👩🏿‍🐰‍👩🏾`*, *Wrestling `👩🏿‍🤼‍👩🏾`*, *Ballet Dancers `🧑🏻‍🩰`*) rely on Windows 11 runtime `GPOS` offsets and break on Windows 10 or Android if only static `COLR` `BaseGlyph` entries are exported.
* `render_native_win11_zwj_families` generates all **3,136 combinations**, shapes them via **`uharfbuzz` (`hb.shape`)**, draws positioned glyphs onto **`skia.Surface` (`kGlyphID`)**, trims transparent margins, and compiles longest-first `LookupType 4` ligatures into `ccmp`/`liga`/`rlig`—fully solving **[Chasmical/flag-emojis-for-windows#3](https://github.com/Chasmical/flag-emojis-for-windows/issues/3)**.

---

## 5. Windows 11 `GPOS` Compositing vs. MagicOS `VS16` & System Fallback

* **Windows 11 (`CBLC` Subtable Sorting):** Because scattered GID recycling creates non-contiguous glyph indices, `dest_strike.indexSubTables` must stay sorted by `firstGlyphIndex` so DirectWrite's binary search locates every `GPOS` composite piece.
* **Honor / Huawei MagicOS (`merge_emoji_into_honor_font_pro.py`):**
  1. Syncs `VS16` (`U+FE0F`) into **`cmap` Format 14 (UVS)** and maps bare `Text-Default` emojis directly to bitmaps.
  2. Strips text arrows (`→`, `➔`, `➜`, `⇒`) and dashes (`—`, `–`, `―`) via `FALLBACK_CHARS` so Android's system font renders punctuation cleanly.
  3. Splits `GSUB` `LigatureSubst` subtables into **800-rule chunks** to prevent 16-bit offset overflows on mobile shapers.

---

## 6. `v2.0.0` Binary & Benchmark Verification Summary

* **Microsoft Stock (`seguiemj.ttf`):** `64,883 / 65,535` `maxp` glyphs | `3,487` `COLR` vectors | `0` `CBDT` bitmaps | `65,535` free slots (`~12.10 MB`).
* **Win11 PureHybrid `v2.0` (`--pc-hybrid`):** **`64,895 / 65,535`** `maxp` glyphs (`+12 GIDs`) | `3,487` `COLR` vectors | **`458`** `CBDT` bitmaps | **`65,077`** free slots (`~35s`, **`13.64 MB`**).
* **Win11 + Win10 FullHybrid `v2.0` (`109px`):** **`65,192 / 65,535`** `maxp` glyphs | `3,487` `COLR` vectors | **`7,079`** `CBDT` bitmaps | **`58,456`** free slots (`~3m`, **`41.01 MB`**).
* **Honor / Huawei `.hwt` (MagicOS):** **`18,412 / 65,535`** `maxp` glyphs | `0` `COLR` (stripped) | **`7,079`** `CBDT` bitmaps | **`58,456`** free slots (`~5s`, **`31.94 MB`**).

---

## 7. Supersampling, Adaptive Compression & Persistent Disk Cache

1. **2× Supersampling + Dynamic Shadow Padding:** Rasterizes `COLRv1` vectors at `2× ppem` (`218px` for `109px`), expands alpha bounds by `max(5, round(ppem * 0.055))` px, and downscales via `LANCZOS`—eliminating jagged edges and 3D shadow clipping.
2. **Complexity-Adaptive `pngquant`:** Adjusts compression quality (`q ≈ 62` for flat icons vs. `q ≈ 90` for multi-gradient 3D glyphs) based on unique color density and alpha variance.
3. **Multi-Process Workers + SHA-1 `.cbdt_cache`:** Caches standalone glyphs and all 3,136 HarfBuzz ZWJ sequences across `ProcessPoolExecutor` workers, cutting repeat builds from minutes to seconds.
4. **Existing `CBDT` Strike Reuse (`load_reusable_cbdt`):** Reuses matching-`ppem` bitmaps already present in the base font unless `--force-rerender` is passed.

---

## 8. Android 13/14+ Rootless `COLRv1` `.hwt` Rules (`Minikin` + `Skia`)

1. **Zero `CBDT/CBLC` Shadowing:** Android `Minikin` prioritizes `CBDT > sbix > COLR`; both `CBDT` and `CBLC` must be stripped for `COLRv1` vectors to render.
2. **Static `COLRv1` Sanitization:** Convert Windows 11 `PaintVar*` / `VarColorLine` nodes into static `Paint*` equivalents and strip `VarIndexMap` / `ItemVariationStore` so Android `Skia` accepts fonts without an `fvar` table.
3. **Native-First `GSUB` / `GPOS` / `GDEF` Preservation:** Use the emoji font as the base and copy only `name` + `OS/2` metadata from `template.hwt` to keep `MarkGlyphSetsDef` intact without black-dot artifacts.
4. **Space Advance Normalization (`0.25 * UPM`):** Reset `U+0020`/`U+00A0` advance widths and strip `< U+2000` Latin glyphs so UI text falls back cleanly to system Roboto.

---

## 9. `v2.0.0` Typographic Precision & Chromium Anti-Clipping Lock (`PASS 100%`)

1. **Shared-GID `hmtx` Normalization (`advanceWidth = 2812`, `lsb = 0`):** Forces every recycled `COLR` sub-component GID (`457` bitmaps) and newly injected flag/sequence GID to match the exact horizontal advance width of stock `U+1F600` (`😀`), eliminating tight inline character spacing (`A🇻🇳B`) in Vivaldi, Chrome, and Edge.
2. **Strict Global Metrics Lock (`head` / `hhea` / `OS/2` + `reorderTables=False`):** Copies all 11 global bounding-box and vertical line metrics directly from stock `seguiemj.ttf`, preserving native Windows line heights.
3. **Bitmap `BearingY` Ceiling Clamp:** Enforces `horiBearingY <= round(ppem * (sTypoAscender / UPEM)) + 1`, achieving **0 clipped bitmaps** across `14px → 72px` and a **100% PASS** verdict in `audit_typographic_metrics.py` & `build_vivaldi_qa.py`.

   ![v1.0 vs v2.0 Typographic & Anti-Clipping QA](assets/v1_vs_v2_qa.png)

---

*Return to **[README.md](README.md)** or view the **[CHANGELOG.md](CHANGELOG.md)**.*
