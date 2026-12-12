# 🛠️ 技术手册：突破 65,535 字形上限与 `COLRv1 + CBDT` 混合架构 (`v2.0.0`)

**🌐 语言 / Language / Ngôn ngữ / Язык:**  
🇺🇸 [English](ENGINEERING_NOTES.md) | 🇻🇳 [Tiếng Việt](ENGINEERING_NOTES.vi.md) | 🇨🇳 **中文 (Chinese)** | 🇷🇺 [Русский (Russian)](ENGINEERING_NOTES.ru.md)

⬅️ **[返回项目主页 (`README.zh.md`)](README.zh.md)** | 📋 **[完整更新日志 (`CHANGELOG.zh.md`)](CHANGELOG.zh.md)** | 🌐 **[四语言在线演示画廊](https://tuannvbg.github.io/flag-emoji-for-windows-pro)**

> **深度技术手册**：记录 **`flag-emoji-for-windows-pro`**（`tuannvbg` 开源表情生态系统三部曲第二代，与 [unicode-flags-for-windows](https://github.com/tuannvbg/unicode-flags-for-windows) 和 [universal-emoji-forge](https://github.com/tuannvbg/universal-emoji-forge) 并列）在 Windows 11/10、Chromium 浏览器及荣耀/华为 MagicOS 免 Root `.hwt` 主题中的二进制字体工程突破。

---

## 📌 目录
1. [Shared-GID 槽位回收（“同一门牌号，不同楼层”）](#1-shared-gid-槽位回收同一门牌号不同楼层)
2. [精准 Unicode 层过滤 vs. 粗略 `GSUB` 差异对比](#2-精准-unicode-层过滤-vs-粗略-gsub-差异对比)
3. [正方形与高长宽比国旗的光学比例锁定](#3-正方形与高长宽比国旗的光学比例锁定)
4. [HarfBuzz + Skia 动态合成 3,136 个多肤色 ZWJ 序列](#4-harfbuzz--skia-动态合成-3136-个多肤色-zwj-序列)
5. [Windows 11 `GPOS` 多部件合成 vs. MagicOS `VS16` 与系统回退](#5-windows-11-gpos-多部件合成-vs-magicos-vs16-与系统回退)
6. [`v2.0.0` 二进制与基准测试验证汇总](#6-v200-二进制与基准测试验证汇总)
7. [2 倍超采样、复杂度自适应压缩与持久化磁盘缓存](#7-2-倍超采样复杂度自适应压缩与持久化磁盘缓存)
8. [Android 13/14+ 免 Root `COLRv1` `.hwt` 主题 4 大铁律 (`Minikin` + `Skia`)](#8-android-1314-免-root-colrv1-hwt-主题-4-大铁律-minikin--skia)
9. [`v2.0.0` 排版精确度与 Chromium 防裁切锁定 (`PASS 100%`)](#9-v200-排版精确度与-chromium-防裁切锁定-pass-100)

---

## 1. Shared-GID 槽位回收（“同一门牌号，不同楼层”）

* **`65,535` `maxp` 上限陷阱：** 微软原版 Windows 11 `seguiemj.ttf` 已注册 **`64,883 / 65,535`** 个字形，其中超过 **61,000 个 GID** 用于存放内部 `COLRv1` 矢量子组件（眼睛、眉毛、渐变阴影）。若直接追加新字形，会立即触及 OpenType 16 位（`uint16`）上限。
* **一楼 (`COLRv1`) vs. 二楼 (`CBDT`)：** 内部 `COLRv1` 子组件 GID 从不被 `cmap` 或 `GSUB` 直接调用。通过锁定 `cmap`、`GSUB` 输入/输出（`tables=("GSUB",)`）、`glyf` 复合轮廓、`COLR` 的 `BaseGlyph` 入口及现有 `CBDT` 位图，引擎可安全复用内部 `COLR` 子组件 GID（`recycled_set`）供 `CBDT` 位图层使用：
  * **`Win11 PureHybrid v2.0` (`--pc-hybrid`)：** **`64,895 / 65,535`** `maxp` 字形（较原版**仅增加 `+12 GID`**），**`458`** 张 `CBDT` 位图，剩余 **`65,077`** 个空闲 `CBDT` 槽位（`13.64 MB`）。
  * **`Win11 + Win10 FullHybrid v2.0` (`109px`)：** **`65,192 / 65,535`** `maxp` 字形（较 `v1.0` **节省 335 个 GID**），**`7,079`** 张 `CBDT` 位图，剩余 **`58,456`** 个空闲 `CBDT` 槽位（`41.01 MB`）。

  ![v2.0 OpenType 字形预算与排版 PASS 100% 审计](assets/glyph_budget_proof_v2.png)

---

## 2. 精准 Unicode 层过滤 vs. 粗略 `GSUB` 差异对比

* **问题：** Windows 11 通过 **`GPOS` 坐标**动态定位超过 **1,600 个家庭与情侣序列**，而非单一 `GSUB` 连字。若直接将 `GSUB` 与 `NotoColorEmoji.ttf` 做差集，会把这 1,624 个原生序列误判为“缺失”，导致注入 **1,912 张位图**使体积膨胀。
* **解决方案 (`U17_U18_SEQ_TRIGGERS`)：** 仅从 `NotoColorEmoji.ttf` 筛选真正新增的 Unicode 17.0/18.0+ 触发码位，结合 `Twemoji.Mozilla_cbdt.ttf` 的 262 面旗帜，**仅注入 457 张精准位图**（`259` 面 ISO 国旗 + `3` 面地区旗 + `186` 个新 ZWJ/肤色序列 + `9` 个独立 U18.0 表情），耗时仅 **~35 秒**。

---

## 3. 正方形与高长宽比国旗的光学比例锁定

* 正方形或高比例旗帜（**比利时 `🇧🇪`**、**瑞士 `🇨🇭`**、**梵蒂冈 `🇻🇦`**、**尼泊尔 `🇳🇵`**）在单轴缩放下会明显高于标准 `3:2` 国旗（`🇻🇳`、`🇺🇸`、`🇬🇧`）。
* `build_resized_cbdt_glyph` 将每面旗帜限制在 **`0.92 × ppem`** 宽、**`0.70 × ppem`** 高的标准框内（`109ppem` 下约 `100×76px`），并相对基线垂直居中，使全部 **262 面旗帜**在聊天行内保持高度一致的视觉对齐。

---

## 4. HarfBuzz + Skia 动态合成 3,136 个多肤色 ZWJ 序列

* 多人及双肤色 ZWJ 序列（*中性人物手拉手 `🧑🏻‍🤝‍🧑🏼`*、*打斗烟云 `👩🏿‍😶‍🌫️‍👩🏾`*、*兔耳朵 `👩🏿‍🐰‍👩🏾`*、*摔跤 `👩🏿‍🤼‍👩🏾`*、*芭蕾舞者 `🧑🏻‍🩰`*）依赖 Windows 11 运行时 `GPOS` 偏移定位，若仅导出静态 `COLR` `BaseGlyph` 入口，在 Windows 10 或 Android 上会碎裂为单个小人。
* `render_native_win11_zwj_families` 生成全部 **3,136 种组合**，通过 **`uharfbuzz` (`hb.shape`)** 塑形并绘制到 **`skia.Surface` (`kGlyphID`)** 画布，裁切透明边距后按最长优先顺序编译为 `LookupType 4` 连字规则写入 `ccmp`/`liga`/`rlig`——彻底解决 **[Chasmical/flag-emojis-for-windows#3](https://github.com/Chasmical/flag-emojis-for-windows/issues/3)**。
---

## 5. Windows 11 `GPOS` 多部件合成 vs. MagicOS `VS16` 与系统回退

* **Windows 11 (`CBLC` 子表排序)：** 由于离散 GID 回收会产生非连续字形索引，`dest_strike.indexSubTables` 必须按 `firstGlyphIndex` 升序排列，确保 DirectWrite 二分查找能精准定位每一个 `GPOS` 组合部件。
* **荣耀 / 华为 MagicOS (`merge_emoji_into_honor_font_pro.py`)：**
  1. 将 `VS16`（`U+FE0F`）同步写入 **`cmap` Format 14 (UVS)**，并将裸 `Text-Default` 表情直接映射至彩色位图。
  2. 通过 `FALLBACK_CHARS` 剥离文本箭头（`→`、`➔`、`➜`、`⇒`）和破折号（`—`、`–`、`―`），交由 Android 系统字体流畅渲染标点符号。
  3. 将 `GSUB` 的 `LigatureSubst` 子表按每组 **800 条规则**分块，防止移动端文本引擎发生 16 位偏移溢出。

---

## 6. `v2.0.0` 二进制与基准测试验证汇总

* **微软原版 (`seguiemj.ttf`)：** `64,883 / 65,535` `maxp` 字形 | `3,487` 个 `COLR` 矢量 | `0` 张 `CBDT` 位图 | `65,535` 空闲槽位（`~12.10 MB`）。
* **Win11 PureHybrid `v2.0` (`--pc-hybrid`)：** **`64,895 / 65,535`** `maxp` 字形（`+12 GID`） | `3,487` 个 `COLR` 矢量 | **`458`** 张 `CBDT` 位图 | **`65,077`** 空闲槽位（`~35 秒`，**`13.64 MB`**）。
* **Win11 + Win10 FullHybrid `v2.0` (`109px`)：** **`65,192 / 65,535`** `maxp` 字形 | `3,487` 个 `COLR` 矢量 | **`7,079`** 张 `CBDT` 位图 | **`58,456`** 空闲槽位（`~3 分钟`，**`41.01 MB`**）。
* **荣耀 / 华为 `.hwt` (MagicOS)：** **`18,412 / 65,535`** `maxp` 字形 | `0` 个 `COLR`（已剥离） | **`7,079`** 张 `CBDT` 位图 | **`58,456`** 空闲槽位（`~5 秒`，**`31.94 MB`**）。

---

## 7. 2 倍超采样、复杂度自适应压缩与持久化磁盘缓存

1. **2 倍超采样 + 动态阴影边距：** 以 `2× ppem`（`109px` 输出对应 `218px`）光栅化 `COLRv1` 矢量，将 Alpha 边界向外扩展 `max(5, round(ppem * 0.055))` 像素后再通过 `LANCZOS` 降采样——消除斜边锯齿并完整保留 3D 立体阴影。
2. **复杂度自适应 `pngquant` 压缩：** 根据唯一颜色密度与 Alpha 通道方差自动调节压缩质量（扁平图标 `q ≈ 62`，复杂多渐变 3D 字形 `q ≈ 90`）。
3. **多进程并行 + SHA-1 磁盘缓存 (`.cbdt_cache`)：** 在 `ProcessPoolExecutor` 工作进程间缓存独立字形及全部 3,136 个 HarfBuzz ZWJ 序列，将二次构建耗时从数分钟缩短至数十秒。
4. **复用现有 `CBDT` 分辨率层 (`load_reusable_cbdt`)：** 除非传入 `--force-rerender`，否则直接复用基础字体中已存在的同规格 `ppem` 位图。

---

## 8. Android 13/14+ 免 Root `COLRv1` `.hwt` 主题 4 大铁律 (`Minikin` + `Skia`)

1. **零 `CBDT/CBLC` 遮蔽：** Android `Minikin` 按 `CBDT > sbix > COLR` 优先级加载彩字表；必须彻底移除 `CBDT` 与 `CBLC`，`COLRv1` 矢量图层才会生效。
2. **静态 `COLRv1` 净化：** 将 Windows 11 的 `PaintVar*` / `VarColorLine` 节点转换为静态 `Paint*` 等效节点，并移除 `VarIndexMap` / `ItemVariationStore`，使 Android `Skia` 兼容不含 `fvar` 轴表的字体。
3. **原生优先保留 `GSUB` / `GPOS` / `GDEF`：** 以表情字体本身为基底，仅从 `template.hwt` 复制 `name` 与 `OS/2` 元数据，保持 `MarkGlyphSetsDef` 完好无损，避免 `ZWJ`/`VS16` 旁出现黑点（`..`）伪影。
4. **空格步进宽度归一化 (`0.25 * UPM`)：** 重置 `U+0020`/`U+00A0` 步进宽度并移除 `< U+2000` 拉丁字形，使系统界面文字平滑回退至系统 Roboto 字体。

---

## 9. `v2.0.0` 排版精确度与 Chromium 防裁切锁定 (`PASS 100%`)

1. **Shared-GID `hmtx` 归一化 (`advanceWidth = 2812`, `lsb = 0`)：** 强制所有复用的 `COLR` 子组件 GID（`457` 张位图）及新增国旗/序列 GID 与微软原版 `U+1F600`（`😀`）保持完全一致的水平步进宽度，彻底消除 Vivaldi、Chrome 和 Edge 中的行内字符紧贴问题（`A🇻🇳B`）。
2. **严格锁定全局度量 (`head` / `hhea` / `OS/2` + `reorderTables=False`)：** 直接从微软原版 `seguiemj.ttf` 复制全部 11 项全局边界框与垂直行高参数，原汁原味保留系统默认行距。
3. **位图 `BearingY` 顶部上限钳制：** 强制限制 `horiBearingY <= round(ppem * (sTypoAscender / UPEM)) + 1`，在 `14px → 72px` 全字号下实现 **0 裁切位图**，并在 `audit_typographic_metrics.py` 与 `build_vivaldi_qa.py` 中获得 **`PASS 100%`** 认证。

   ![v1.0 与 v2.0 排版字距与防裁切对比](assets/v1_vs_v2_qa.png)

---

*返回 **[项目主页 (`README.zh.md`)](README.zh.md)** 或查看 **[完整更新日志 (`CHANGELOG.zh.md`)](CHANGELOG.zh.md)**。*
