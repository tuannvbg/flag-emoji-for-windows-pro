# 📋 更新日志 — Flag Emoji for Windows Pro (`COLRv1` + `CBDT` 混合引擎)

**🌐 Language / Ngôn ngữ / 语言 / Язык:**  
🇺🇸 [English](CHANGELOG.md) | 🇻🇳 [Tiếng Việt](CHANGELOG.vi.md) | 🇨🇳 **中文 (Chinese)** | 🇷🇺 [Русский (Russian)](CHANGELOG.ru.md)

⬅️ **[返回项目主页 (`README.zh.md`)](README.zh.md)** | 🌐 **[四语言在线演示画廊](https://github.io)**

本文档详细记录了 **`flag-emoji-for-windows-pro`** 的核心架构升级、排版度量精确修复及自动化质量审计工具。

---

## [v2.0.0] — 2026-12-12 (`Typographic Precision 排版精确版`)

### 🔍 `v1.0` 与 `v2.0` 视觉横向对比（Chromium / Vivaldi 实测）


| 版本 | 行内字距与防裁切审计 (`Vivaldi / Chrome`) | `audit_typographic_metrics.py` 审计结果 |
| :---: | :---: | :--- |
| **`v1.0.0`（修复前）** | ![v1.0 Before QA](assets/v1_before_qa.png)<br>*`v1.0` (`seguiemj_pc_3d_final.ttf`)：复用的 `COLR` 槽位保留了旧 `hmtx` 宽度，导致右侧字母紧贴国旗 (`A🇻🇳B`) 且高度略有偏差。* | ⚠️ `New Flags hmtx (2812): DIFF (262)` |
| **`v2.0.0`（修复后）** | ![v1.0 vs v2.0 QA](assets/v1_vs_v2_qa.png)<br>*`v2.0` (`seguiemj_pc_3d_v2.ttf`，第 #3 列)：全部 262 面国旗与新序列锁定 `advanceWidth = 2812`、`lsb = 0` 及 `BearingY <= sTypoAscender` (`14px → 72px`)。* | 🎉 **`PASS 100%`（全部 4 项审计通过）** |


---

### ✨ `v2.0.0` 核心新增与修复内容

1. **Shared-GID 槽位 `hmtx` 精确同步 (`add_emoji_smart_cbdt_pro.py`)：**
   * 修复了 **100% 复用 `COLR` 槽位**（`457` 张位图）及所有新增国旗/序列的水平步进宽度（`advanceWidth = 2812`）与左侧边距（`lsb = 0`），与微软原生表情（`😀`）像素级一致，彻底消除 Vivaldi、Chrome 和 Edge 中的字符紧贴重叠问题。
   * 使用 `reorderTables=False` 锁定全部 11 项全局边界框与行高指标（`head.xMin/yMin/xMax/yMax`、`hhea.ascent/descent/lineGap`、`OS/2.sTypoAscender/Descender/LineGap`、`usWinAscent/Descent`），与微软原版 `seguiemj.ttf` 100% 保持一致。
   * 通过精准保护 `GSUB` 目标及 `glyf` 复合组件，将 `PureHybrid` 版本的字形增量降至仅 **`+12 GID`（`64,895 / 65,535`，原版为 `64,883`）**— 较 `v1.0.0` 的 `65,352` 更加精简，为 Unicode 19.0+ 预留高达 **65,077 个空闲 `CBDT` 槽位**。

2. **2 倍超采样、动态阴影边距与磁盘缓存 (`colr2cbdt_3d_skia.py`)：**
   * 新增 **2x 超采样（`218px` → `109px` LANCZOS）**与动态边界框内边距（`5.5%`），边缘更平滑且零 3D 阴影裁切。
   * 集成**多进程并行渲染（`ProcessPoolExecutor`）**、单字形与 HarfBuzz ZWJ 序列**持久化磁盘缓存（`.cbdt_cache`）**、**自适应 `pngquant` 压缩**以及带 **ETA 剩余时间预估**的多语言进度条。
   * 强制限制 `CBDT / CBLC` 的 `BearingY` 不超过 `OS/2.sTypoAscender`（**0 裁切位图**）。

3. **一键提权 `.bat` 与 `.reg` 自动安装器生成：**
   * `add_emoji_smart_cbdt_pro.py` 现在会在生成字体后自动输出即用型 `Install_<font>.bat`（自动请求 UAC 管理员权限、复制到 `%WINDIR%\Fonts` 并导入注册表重定向）以及 `Install_<font>.reg`、`Restore_Stock_SegoeUIEmoji.bat` 和 `Restore_Stock_SegoeUIEmoji.reg`。

4. **全新四语言质量审计套件 (`EN / VI / ZH / RU`)：**
   * **`audit_typographic_metrics.py`：** 四层二进制自动化审计工具，验证 `head/hhea/OS/2` 全局指标（`11/11 PASS`）、微软原生表情 `hmtx` 完整性（`2,028/2,028 PASS`）、262 面国旗与 U18+ `advanceWidth=2812`（`263/263 PASS`）以及 `CBDT/CBLC` 防裁切（`0 clipped`）。
   * **`build_vivaldi_qa.py`：** 交互式 1–3 款字体横向对比网页生成器（`vivaldi_qa_showcase.html`），内置 `14px → 72px` 多字号压力测试与 `Ascender/Descender` 参考线 — 通过本地 `@font-face` 加载，**无需安装系统字体或重启电脑**。

---

## [v1.0.0] — 2026-12-01 (`初始混合引擎架构发布`)

### 🚀 核心特性
* **`COLRv1` + `CBDT` 混合双层架构：** 100% 完整保留 Windows 11 原生 `3,487` 个 `COLRv1` 3D 矢量表情，并通过 Shared-GID 槽位回收技术注入独立的 `CBDT/CBLC` 位图层。
* **完整 262 面国旗与 Unicode 17.0 / 18.0 支持：** 涵盖全部 **262 面国家与地区旗帜**（含英格兰、苏格兰、威尔士、得克萨斯州旗）、通过 HarfBuzz + Skia 渲染的 **3,136 个多人多肤色 ZWJ 序列**以及完整 Unicode 17.0 / 18.0 码位。
* **四大平台优化版本：** 推出 `--pc-hybrid`（`13.59 MB`）、全量 3D 混合版（`40.94 MB`）、超清 8 级分辨率版（`20 → 192px`，`make_apple_multistrike.py`）以及荣耀 / 华为 MagicOS `.hwt` 主题包（`merge_emoji_into_honor_font_pro.py`，支持 `cmap` Format 14 `VS16` 同步与系统字体回退）。
