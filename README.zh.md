# 🚀 Flag Emoji for Windows Pro (`COLRv1` + `CBDT` 混合表情引擎)

**🌐 语言 / Language / Ngôn ngữ / Язык:**  
🇺🇸 [English](README.md) | 🇻🇳 [Tiếng Việt (Vietnamese)](README.vi.md) | 🇨🇳 **中文 (Chinese)** | 🇷🇺 [Русский (Russian)](README.ru.md)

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

> 🌐 **[四语言在线演示](https://tuannvbg.github.io/flag-emoji-for-windows-pro)** • 📋 **[更新日志 (`v2.0.0`)](CHANGELOG.zh.md)** • 🛠️ **[技术手册](ENGINEERING_NOTES.zh.md)** • 🔤 **Unicode 1.0 → 18.0** • 🪟 **Win11 Pure Hybrid (`13.64 MB`)** • 🖥️ **Ultra HD 8 级分辨率 (`20→192px`)** • 📱 **荣耀 / 华为 `.hwt` 主题就绪** • ✅ **完美解决 Issue #3**


**专为 Windows 11、Windows 10 及荣耀 / 华为 MagicOS 打造的全能型混合表情引擎。**  
在纯净、模块化的二进制流水线中，将微软原生的 **3D `COLRv1`** 矢量图层与 **7,079+ 张高清 `CBDT/CBLC` 位图**、**全部 262 面国家与地区旗帜**、**3,136 个原生多肤色 ZWJ 序列**以及 **完整 Unicode 17.0 & 18.0** 无缝融合。

👉 **[访问四语言交互式在线演示与调试画廊](https://tuannvbg.github.io/flag-emoji-for-windows-pro)**

---

📋 **[完整更新日志 (`v1.0.0` → `v2.0.0`)](CHANGELOG.zh.md)** | 🌐 **生态三部曲：** [第一代 (`unicode-flags-for-windows`)](https://github.com/tuannvbg/unicode-flags-for-windows) • **第二代 (`flag-emoji-for-windows-pro`)** • [第三代 (`universal-emoji-forge`)](https://github.com/tuannvbg/universal-emoji-forge)

---


## 🆕 `v2.0.0` 核心升级 (`Typographic Precision 排版精确版` — `PASS 100%`)

在下方 **`v1.0.0` 混合 `COLRv1` + `CBDT` 架构**的基础上，**`v2.0.0`** 引入了完整的 OpenType 排版度量标准化、更紧凑的 Shared-GID 槽位回收、2 倍超采样及一键自动安装器：

1. **精确 `hmtx` 字距与行高锁定 (`add_emoji_smart_cbdt_pro.py`)：**
   * 将 **100% 复用 `COLR` 槽位**（`457` 张位图）及所有新增国旗/序列的水平步进宽度统一锁定为 `advanceWidth = 2812`、左侧边距 `lsb = 0`——彻底消除 Vivaldi、Chrome 和 Edge 等 Chromium 浏览器中的行内字符紧贴问题（`A🇻🇳B`）。
   * 使用 `reorderTables=False` 锁定全部 11 项全局边界框与行高指标（`head`、`hhea`、`OS/2`），与微软原版 `seguiemj.ttf` 100% 保持一致；将 `PureHybrid` 总字形数从 `65,352`（`v1.0`）进一步优化降至 **`64,895 / 65,535`（仅 `+12 GID`）**，`FullHybrid` 从 `65,527` 降至 **`65,192 / 65,535`**——同时为 Unicode 19.0+ 预留 **65,077** 至 **58,456 个空闲 `CBDT` 槽位**。
2. **2 倍超采样、动态阴影边距与磁盘缓存 (`colr2cbdt_3d_skia.py`)：**
   * 先以 `218px`（`2x`）高清渲染，再通过 `LANCZOS` 降采样至 `109px` 并附带 `5.5%` 动态阴影内边距，结合多进程并行、持久化 `.cbdt_cache` 磁盘缓存以及 `BearingY <= sTypoAscender` 防裁切限制（**0 裁切位图**）。
3. **一键提权 `.bat` 与 `.reg` 自动安装器 + 四语言 QA 审计套件 (`EN / VI / ZH / RU`)：**
   * 自动生成带 UAC 管理员提权的 `Install_<font>.bat` 与 UTF-16 LE 编码 `Install_<font>.reg` 脚本（`Restore_Stock_SegoeUIEmoji.bat` 可一键还原微软原版字体），配套 `audit_typographic_metrics.py`（`PASS 100%`）和免重启浏览器横向对比工具 `build_vivaldi_qa.py`。

   ![v1.0 与 v2.0 排版字距与防裁切对比](assets/v1_vs_v2_qa.png)  
   *Chromium / Vivaldi 多字号实测对比（`14px → 72px`）：微软原版 `seguiemj.ttf`（第 #1 列）、`v1.0`（第 #2 列）与 `v2.0`（`PASS 100%`，第 #3 列）。*

   ![v2.0 OpenType 字形预算与排版 PASS 100% 审计](assets/glyph_budget_proof_v2.png)  
   *`v2.0` 二进制审计（`fontTools`）：`PureHybrid` 精简至 `64,895 / 65,535`（`+12 GID`），`FullHybrid` 精简至 `65,192 / 65,535`，全部 4 项排版检查均获 `PASS 100%`。*

### ⚡ `v2.0.0` 一键安装、构建与开发者基准测试命令

* **一键安装（Windows 11 / 10）：**  
  双击自动生成的 `Install_<font_name>.bat`（自动申请 UAC 管理员权限、复制字体至 `C:\Windows\Fonts\` 并导入 `Install_<font_name>.reg`），随后重启浏览器即可生效。
* **构建全量 3D 混合版（`Win11 + Win10` — `65,192 / 65,535` GID）：**
  ```bash
  python colr2cbdt_3d_skia.py seguiemj.ttf seguiemj_full_base_v2.ttf --lang zh && python add_emoji_smart_cbdt_pro.py seguiemj_full_base_v2.ttf NotoColorEmoji.ttf Twemoji.Mozilla_cbdt.ttf seguiemj_full_3d_v2.ttf --lang zh
  ```
* **复现 OpenType 字形与 `CBDT` 槽位预算审计 + `PASS 100%` 验证：**
  ```bash
  python -c "from fontTools.ttLib import TTFont; files=[('Microsoft Stock (seguiemj.ttf)', 'seguiemj.ttf'), ('Win11 PureHybrid v2.0 (13.64 MB)', 'seguiemj_pc_3d_v2.ttf'), ('Win11+Win10 FullHybrid v2.0', 'seguiemj_full_3d_v2.ttf')]; print(f'{\"Font Edition\":<38} | {\"Total GID\":<14} | {\"COLR Vectors\":<12} | {\"CBDT Bitmaps\":<14} | {\"Free CBDT Slots\"}'); print('-'*98); [print(f'{n:<38} | {len(TTFont(p).getGlyphOrder()):>6}/65535   | {len(TTFont(p)[\"COLR\"].table.BaseGlyphRecordArray.BaseGlyphRecord) if \"COLR\" in TTFont(p) else 0:>12} | {len(next(iter(TTFont(p)[\"CBDT\"].strikeData))) if \"CBDT\" in TTFont(p) else 0:>6}/65535   | {(65535 - (len(next(iter(TTFont(p)[\"CBDT\"].strikeData))) if \"CBDT\" in TTFont(p) else 0)):>15}') for n,p in files]" && python audit_typographic_metrics.py seguiemj.ttf seguiemj_full_3d_v2.ttf --lang zh
  ```
* **免重启浏览器多字号横向对比验收（`14px → 72px`）：**
  ```bash
  python build_vivaldi_qa.py seguiemj.ttf seguiemj_pc_base_v2.ttf seguiemj_pc_3d_v2.ttf --lang=zh
  ```

---
## ✨ 核心架构突破

1. **纯净 PC 混合模式 (`--pc-hybrid` — `13.59 MB`)：**  
   `--pc-hybrid` 模式不会用冗余位图使 Windows 11 字体变得臃肿，而是构建一个极简的单字形 `CBDT` 外壳（`12.34 MB`），仅注入缺失的 **262 面国旗 + 完整 Unicode 18.0**（最终体积 `13.59 MB`）——同时为所有 Windows 11 内置表情符号与 ZWJ 序列保留 **100% 无损原生 `COLRv1` 矢量图层**。
2. **独立的 `COLRv1` 与 `CBDT` 双层架构 + 百年级扩展容量（槽位回收机制）：**  
   微软原生的 `COLRv1` 矢量表保持 **100% 原封不动**（`3,487` 个基础矢量，新增 `0` 个——因此 Windows 系统更新时仍由微软自主管理其矢量预算）。与此同时，我们独立的 `CBDT` 位图层通过回收内部冗余的 `COLR` 组件槽位（`recyclable_step1`），仅占用 **`458` 个槽位**（`PureHybrid` 版，总计 `65,352 / 65,535`）或 **`7,079` 个槽位**（`FullHybrid` 版，总计 `65,527 / 65,535`）。这在当今即可完整容纳 **3,136 个动态多人及多肤色 ZWJ 序列**（*中性人物手拉手 `🧑🏻‍🤝‍🧑🏼`*、*打斗烟云 `👩🏿‍😶‍🌫️‍👩🏾`*、*兔耳朵 `👩🏿‍🐰‍👩🏾`*、*摔跤 `👩🏿‍🤼‍👩🏾`*、*芭蕾舞者 `🧑🏻‍🩰`*）+ **262 面旗帜** + **Unicode 18.0**——同时仍留有 **`65,077`（`PureHybrid`）至 `58,456`（`FullHybrid`）个空闲 `CBDT` 槽位**，足以从容应对未来数百年 **Unicode 19.0、20.0+** 的扩展需求。

   ![OpenType 字形与 CBDT 预算验证](assets/glyph_budget_proof.png)  
   *二进制审计（`fontTools`）对比 Windows 11 原版 `seguiemj.ttf`（`3,487` 个 COLR 矢量）与 `PureHybrid`（`65,077` 个空闲 CBDT 槽位）及 `FullHybrid`（`58,456` 个空闲 CBDT 槽位）。*

> **💡 技术说明：为什么 `maxp` 表中的 `65,180 – 65,192 / 65,535` 并不代表 Unicode 19.0+ 即将耗尽空间？**
>
> 乍一看 `maxp` 表中的 `65,180+ / 65,535` 个字形，许多开发者（甚至顶尖 AI 模型！）会误以为字体在触及 OpenType 16 位（`uint16`）上限前只剩几百个可用槽位。**实际上，仍有超过 58,456+ 个位图槽位完全空闲！**
>
> * **“同一门牌号，不同楼层”的比喻：** 将每个 `GlyphID` 想象为字体内部的一个**门牌地址**。微软原版 `seguiemj.ttf` 已经注册了超过 61,000 个地址，专门用于在**一楼（`COLRv1`）**存放微小的内部矢量组件（眼睛、眉毛、渐变阴影）。这些内部组件地址*永远不会*被键盘映射（`cmap`）或连字规则（`GSUB`）直接调用。
> * **零冲突槽位回收（Zero-Collision Slot Recycling）：** 我们的引擎不会在街道尽头新建房屋（导致 `maxp` 膨胀逼近 65,535），而是锁定所有活跃地址（`protected_glyphs`：系统字形、`cmap`、`GSUB` 序列及 `COLR` 的 `BaseGlyph` 入口），并**复用这些安全 `COLR` 子组件地址空置的二楼（`CBDT` 位图层）**。
> * **100% 双层完全独立：** Windows 11 的 `COLRv1` 渲染器仅进入一楼合成原生矢量图形，而 `CBDT` 位图渲染器仅访问二楼读取国旗与 Unicode 18.0/19.0+ 表情——**绝不会发生冲突或相互覆盖**。
> * **百年级扩展余量：** 即使未来 Unicode 19.0、20.0 或 25.0 新增数千个表情符号，`maxp` 地址总数依然几乎保持不变，同时充分利用高达 **58,456+ 个空闲 `CBDT` 槽位**。

3. **Apple + Noto 超清 8 级分辨率（`20 → 192px`）：**  
   `make_apple_multistrike.py` 剥离 `COLR/CPAL` 表，并将 `192px` 母版字体并行下采样为 **8 级清晰 PPEM 分辨率（`20, 32, 40, 48, 64, 96, 160, 192 px`）**——超越 Apple Color Emoji 的 7 级上限，专为 2K/4K 高分屏打造。
4. **MagicOS / Android 系统字体回退精通（`FALLBACK_CHARS`）：**  
   在将 `VS16`（`U+FE0F`）同步至 **`cmap` Format 14 (UVS)** 以适配手机键盘的同时，从 `cmap` 中剥离文本箭头（`→`、`➔`、`➜`、`⇒`）与破折号（`—`、`–`、`―`）——触发 Android 原生系统字体回退机制，确保聊天标点符号永不显示为空白。

> **100% 解决 [Chasmical/flag-emojis-for-windows#3](https://github.com/Chasmical/flag-emojis-for-windows/issues/3)：** 通过 HarfBuzz + Skia 完整光栅化渲染 Windows 11 中的每一个动态多肤色 ZWJ 序列！


---
## 💡 未来路线图与社区构想

* **跨表多系统通用混合架构（`COLRv1 + sbix + CBDT` 共享 `GID` 技术）：**  
  由于本引擎已通过 **共享字形 ID（`Shared GID`）** 成功融合原生 `COLRv1` 与 `CBDT`，并具备多分辨率 `sbix` 生成模块（`make_apple_multistrike.py`），下一步架构演进是将 **`COLRv1 + sbix + CBDT`**（或 **`sbix + CBDT`**）封装进同一个 `.ttf` 字体文件中——在不增加 `GID` 体积的前提下，实现 **Windows 10/11**（`COLRv1`/`CBDT`）、**Android**（`CBDT`）以及 **macOS / iOS / Adobe 设计套件**（`sbix`）全平台原生渲染。*（欢迎拥有 macOS/iOS 设备的社区开发者共同测试与贡献代码！）*

## 📦 四大优化发行版本

| 版本名称 | 适用平台 | 构建耗时 | 文件大小 | 技术架构亮点 |
| :--- | :--- | :---: | :---: | :--- |
| **Win11 纯净混合版** (`--pc-hybrid`) | **Windows 11 PC** | ~60 秒 | **13.59 MB** | Win11 原生表情/ZWJ 保留 100% `COLRv1` 矢量 + `CBDT` 承载 262 旗帜与 Unicode 18.0 |
| **Win10 / 完整混合版** (`109px`) | **Windows 10 与传统软件** | ~5 分钟 | **40.94 MB** | 完整 `COLRv1` + **7,079** 张 `109px` 3D 位图（3,136 组 ZWJ + 262 旗帜 + U18.0） |
| **超清 8 级分辨率版** (`20 → 192px`) | **2K/4K 高分屏 (仿 Apple)** | ~7 分钟 | **~110 MB** | 纯位图 3D 覆盖 **8 个尺寸（`20, 32, 40, 48, 64, 96, 160, 192 px`）**，零 `COLR` 表 |
| **荣耀 / 华为 `.hwt`** | **MagicOS / EMUI (Android)** | ~5 秒 | **31.94 MB** | **7,079** 张 3D 位图 + **342 `VS16`** Format 14 + **6,144 `GSUB`** 规则 + 系统原生回退 |

---

## 🚀 快速开始与命令行用法

### 1. 安装依赖库
将 `seguiemj.ttf` (Windows 11)、`NotoColorEmoji.ttf` (CBDT U18.0)、`Twemoji.Mozilla_cbdt.ttf` (262 面旗帜) 以及 `template.hwt` (制作荣耀主题需要) 放入项目目录：
```bash
pip install -r requirements.txt
```

### 2. 构建 Windows 11 纯净混合版 (`--pc-hybrid` — 推荐，`13.59 MB`)
```bash
python colr2cbdt_3d_skia.py seguiemj.ttf seguiemj_pc_base.ttf --pc-hybrid
python add_emoji_smart_cbdt_pro.py seguiemj_pc_base.ttf NotoColorEmoji.ttf Twemoji.Mozilla_cbdt.ttf seguiemj_win11_hybrid.ttf
```

### 3. 构建完整 3D 版与荣耀 / 华为 `.hwt` 主题
```bash
python colr2cbdt_3d_skia.py seguiemj.ttf seguiemj_3d_pro.ttf
python add_emoji_smart_cbdt_pro.py seguiemj_3d_pro.ttf NotoColorEmoji.ttf Twemoji.Mozilla_cbdt.ttf seguiemj_3d_pro_final.ttf
python merge_emoji_into_honor_font_pro.py template.hwt seguiemj_3d_pro_final.ttf Win11_3D_Honor.hwt
```

### 4. 构建 Apple + Noto 超清 8 级分辨率版 (`20, 32, 40, 48, 64, 96, 160, 192 px`)
```bash
python colr2cbdt_3d_skia.py seguiemj.ttf seguiemj_192_base.ttf --ppem 192 --strip-colr
python add_emoji_smart_cbdt_pro.py seguiemj_192_base.ttf NotoColorEmoji.ttf Twemoji.Mozilla_cbdt.ttf seguiemj_192_final.ttf
python make_apple_multistrike.py seguiemj_192_final.ttf Win11_Ultra8Strikes_3D.ttf
```

---

## 💻 安装指南

* **Windows 11 / 10（安全 `.reg` 注册表方式 — 推荐）：**
  1. 右键点击所选字体（`seguiemj_win11_hybrid.ttf`、`seguiemj_3d_pro_final.ttf` 或 `Win11_Ultra8Strikes_3D.ttf`）→ 选择 **为所有用户安装 (Install for all users)**（将其复制到 `C:\Windows\Fonts\`）。
  2. 双击运行 `Install_Win11_Hybrid_Emoji.reg`（将注册表 `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Fonts` 中的 `"Segoe UI Emoji (TrueType)"` 指向新字体，无需覆盖微软受保护的系统文件），然后重启电脑或浏览器即可生效。
  3. 如需恢复默认字体，只需双击运行 `Restore_Default_SegoeUIEmoji.reg`。
* **荣耀 / 华为 (MagicOS / EMUI)：**  
  将 `Win11_3D_Honor.hwt` 复制到手机 `内部存储/Honor/Themes/`（或 `Huawei/Themes/`），打开 **主题 (Themes)** 应用 → **我的 (Me)** → **主题 (Themes)** 并点击 **应用 (Apply)**。

---

## 🙏 致谢与支持工具

本项目的顺利完成离不开以下优秀的开源库、开发工具以及 AI 助手的支持：

### 1. 核心开源库与项目
* **[FontTools](https://github.com)** — 由 **Just van Rossum** 创建，**Behdad Esfahbod** 与 **Google Fonts** 团队维护；用于对 OpenType/TrueType 二进制表（`COLR`、`CPAL`、`CBDT`、`CBLC`、`GSUB`、`cmap`）进行底层操作。
* **[Skia](https://skia.org) & [skia-python](https://github.com)** — **Google** 开源 2D 图形引擎（Python 绑定由 **Kota Yamaguchi** 开发）；用于将 `COLRv1` / `COLRv0` 矢量字形光栅化为高分辨率位图。
* **[HarfBuzz](https://github.io) & [uHarfBuzz](https://github.com)** — 由 **Behdad Esfahbod** 创建；OpenType 文本塑形引擎，用于解析复杂的多人及多肤色 ZWJ 组合序列。
* **[pngquant](https://pngquant.org)** — 由 **Kornel Lesiński (PorneL)** 创建；有损 PNG 压缩器，在保留完整 Alpha 透明通道的同时将 `CBDT` 表体积减少高达 75%。
* **[Pillow (PIL Fork)](https://python-pillow.org)** — 最初由 **Fredrik Lundh** (`PIL`) 创建，现由 **Jeffrey A. Clark (aclark4life)** 及社区维护；用于像素级边界裁剪、`LANCZOS` 重采样及移动端 `FASTOCTREE` 量化。
* **[Chasmical/flag-emojis-for-windows](https://github.com)** — 由 **Chasmical** 创建；为 Windows 带来完整国旗表情支持的最初灵感来源。

### 2. 开发环境与输入法（PC 与移动端）
* **Windows PC：** **Notepad++**（高速源码编辑）与 **UniKey**（标准越南语输入法）。
* **Android 移动端：** **Termux** 与 **Pydroid 3**（手机端命令行与 Python 运行环境，实现即时调试），以及 **Vikey** 与 **Laban Key**（全程提供流畅的移动端输入支持）。

### 3. AI 助手
* **Google Gemini**、**xAI Grok**、**OpenAI ChatGPT**、**ByteDance Dola AI** 以及 **Microsoft Copilot** —— 在 OpenType 二进制结构分析、多线程算法优化以及 Windows 与 Android 跨平台实机测试中提供了强有力的协助。

## ⚖️ 图像版权与学术研究声明

* **工具源代码 (`MIT License`)：** 本仓库中的所有 Python 构建脚本、OpenType 二进制表处理程序及网页展示代码均采用 **MIT License** 开源许可。
* **原始表情图形版权归属：**
  * **Windows 11 Fluent 3D Emoji** (`Segoe UI Emoji`) 图形版权归 **Microsoft Corporation** 所有。
  * **Noto Color Emoji** 与 **Blobmoji** 图形版权归 **Google LLC** 所有（Apache 2.0 / SIL OFL）。
  * **Twemoji** 图形版权归 **Twitter / X Corp** 及 **jdecked/twemoji** 贡献者所有（CC-BY 4.0）。
  * **OpenMoji** 图形版权归 **OpenMoji** 所有（CC-BY-SA 4.0）。
  * **闭源商业表情包（未来学习与技术研究兼容方向）：** 未来任何涉及兼容 **Apple Color Emoji** (Apple Inc.)、**JoyPixels** (JoyPixels Inc.)、**Samsung One UI Emoji** (Samsung Electronics)、**WhatsApp Emoji** 或 **Facebook Emoji** 的实验性工具，均**仅限用于个人学习、跨平台兼容性测试及字体工程技术研究**。所有相关商标与原始美术版权均归其各自所有者独家享有。
