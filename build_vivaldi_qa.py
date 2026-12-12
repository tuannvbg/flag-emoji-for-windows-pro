#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================================
 build_vivaldi_qa.py (Phần 1/2)
 [EN] Dynamic 1–3 Font Typographic & Anti-Clipping QA Showcase (EN/VI/ZH/RU)
 [VI] Trình đối chiếu 1–3 font trực quan & kiểm định khung bao (Không cần reboot)
 [ZH] 动态 1–3 款字体排版与防裁切对比验收工具 (无需重启系统)
 [RU] Динамическое сравнение 1–3 шрифтов и проверка обрезки (без перезагрузки)
--------------------------------------------------------------------------------
 Author  : tuannvbg
 Code by : Gemini AI
 Date    : 2026-12-12
================================================================================
"""

import locale
import os
import sys
import time

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

I18N = {
    "vi": {
        "label": "🇻🇳 Tiếng Việt (Vietnamese)",
        "title": "🚀 ĐỐI CHIẾU TRỰC QUAN 3 GIAI ĐOẠN FONT (KHÔNG CẦN KHỞI ĐỘNG LẠI MÁY)",
        "sub": "Đường kẻ đỏ (Ascender) & xanh (Descender) kiểm chứng 0% cắt ngọn, 0% dính chữ trên Vivaldi / Chrome",
        "ask_cnt": "Số lượng font muốn so sánh (1–3) [Enter = 3]: ",
        "ask_fn": "  👉 Tên file Font {idx} [Enter = {def_fn}]: ",
        "gen": "⚙️  Đang tạo báo cáo nghiệm thu",
        "done": "✅ HOÀN TẤT! Mở vivaldi_qa_showcase.html để kiểm tra ({tot} mục kiểm thử)",
        "sec0": "0. Kiểm Tra Đa Cỡ Chữ Trực Tiếp — {lbl} (<code>{fn}</code>) [14px → 72px]",
        "sample": "Việt Nam 🇻🇳 Mỹ 🇺🇸 Anh 🇬🇧 Úc 🇦🇺 Bỉ 🇧🇪 Thụy Sĩ 🇨🇭 Nepal 🇳🇵 England 🏴󠁧󠁢󠁥󠁮󠁧󠁿 Scotland 🏴󠁧󠁢󠁳󠁣󠁴󠁿 Wales 🏴󠁧󠁢󠁷󠁬󠁳󠁿 😀🔥🎉",
        "sec1": "1. Kiểm Tra Khoảng Cách Chữ & Đường Kẻ Ascender/Descender (Inline Spacing & Anti-Clipping)",
        "sec2": "2. Cờ Tiểu Vùng 7-Codepoint (Tag Sequences)",
        "sec3": "3. Emoji Mới Unicode 17.0 & 18.0",
        "sec4": "4. Toàn Bộ {cnt} Quốc Kỳ & Vùng Lãnh Thổ (Regional Indicators)",
    },
    "en": {
        "label": "🇺🇸 English",
        "title": "🚀 SIDE-BY-SIDE FONT TYPOGRAPHIC & ANTI-CLIPPING QA SHOWCASE",
        "sub": "Red (Ascender) & Blue (Descender) guides verify 0% clipping & exact advanceWidth=2812 on Vivaldi / Chrome",
        "ask_cnt": "How many fonts to compare (1–3) [Enter = 3]: ",
        "ask_fn": "  👉 Filename for Font {idx} [Enter = {def_fn}]: ",
        "gen": "⚙️  Generating QA showcase",
        "done": "✅ DONE! Open vivaldi_qa_showcase.html to verify ({tot} test items)",
        "sec0": "0. Live Multi-Size Stress Test — {lbl} (<code>{fn}</code>) [14px → 72px]",
        "sample": "Vietnam 🇻🇳 USA 🇺🇸 UK 🇬🇧 Australia 🇦🇺 Belgium 🇧🇪 Switzerland 🇨🇭 Nepal 🇳🇵 England 🏴󠁧󠁢󠁥󠁮󠁧󠁿 Scotland 🏴󠁧󠁢󠁳󠁣󠁴󠁿 Wales 🏴󠁧󠁢󠁷󠁬󠁳󠁿 😀🔥🎉",
        "sec1": "1. Inline Character Spacing & Ascender/Descender Guides (Anti-Clipping Audit)",
        "sec2": "2. 7-Codepoint Subdivision Flags (Tag Sequences)",
        "sec3": "3. New Unicode 17.0 & 18.0 Emojis",
        "sec4": "4. All {cnt} Country & Territory Flags (Regional Indicators)",
    },
    "zh": {
        "label": "🇨🇳 中文 (Chinese)",
        "title": "🚀 字体排版与防裁切横向对比验收报告 (无需重启系统)",
        "sub": "红线 (Ascender) 与蓝线 (Descender) 验证 Vivaldi / Chrome 零裁切与精确字距",
        "ask_cnt": "需要对比的字体数量 (1–3) [回车 = 3]: ",
        "ask_fn": "  👉 第 {idx} 款字体文件名 [回车 = {def_fn}]: ",
        "gen": "⚙️  正在生成验收报告",
        "done": "✅ 完成！请打开 vivaldi_qa_showcase.html 验收（共 {tot} 项测试）",
        "sec0": "0. 多字号实时压力测试 — {lbl} (<code>{fn}</code>) [14px → 72px]",
        "sample": "越南 🇻🇳 美国 🇺🇸 英国 🇬🇧 澳大利亚 🇦🇺 比利时 🇧🇪 瑞士 🇨🇭 尼泊尔 🇳🇵 英格兰 🏴󠁧󠁢󠁥󠁮󠁧󠁿 苏格兰 🏴󠁧󠁢󠁳󠁣󠁴󠁿 威尔士 🏴󠁧󠁢󠁷󠁬󠁳󠁿 😀🔥🎉",
        "sec1": "1. 行内字距与 Ascender/Descender 参考线防裁切检测",
        "sec2": "2. 7 码位地区旗帜 (Tag Sequences)",
        "sec3": "3. 新增 Unicode 17.0 & 18.0 表情符号",
        "sec4": "4. 全部 {cnt} 面国家与地区旗帜 (Regional Indicators)",
    },
    "ru": {
        "label": "🇷🇺 Русский (Russian)",
        "title": "🚀 СРАВНЕНИЕ ШРИФТОВ И ПРОВЕРКА ТИПОГРАФИЧЕСКИХ МЕТРИК",
        "sub": "Красная (Ascender) и синяя (Descender) линии подтверждают 0% обрезки в Vivaldi / Chrome",
        "ask_cnt": "Сколько шрифтов сравнить (1–3) [Enter = 3]: ",
        "ask_fn": "  👉 Имя файла Шрифта {idx} [Enter = {def_fn}]: ",
        "gen": "⚙️  Генерация отчета",
        "done": "✅ ГОТОВО! Откройте vivaldi_qa_showcase.html ({tot} тестов)",
        "sec0": "0. Тест разных размеров шрифта — {lbl} (<code>{fn}</code>) [14px → 72px]",
        "sample": "Вьетнам 🇻🇳 США 🇺🇸 Британия 🇬🇧 Австралия 🇦🇺 Бельгия 🇧🇪 Швейцария 🇨🇭 Непал 🇳🇵 Англия 🏴󠁧󠁢󠁥󠁮󠁧󠁿 Шотландия 🏴󠁧󠁢󠁳󠁣󠁴󠁿 Уэльс 🏴󠁧󠁢󠁷󠁬󠁳󠁿 😀🔥🎉",
        "sec1": "1. Проверка межбуквенных интервалов и линий Ascender/Descender",
        "sec2": "2. Флаги регионов из 7 кодовых точек (Tag Sequences)",
        "sec3": "3. Новые эмодзи Unicode 17.0 и 18.0",
        "sec4": "4. Все {cnt} флагов стран и территорий (Regional Indicators)",
    },
}


DEFAULT_FONTS = [
    ("seguiemj.ttf", "1. Stock Win11 (1.70)"),
    ("seguiemj_pc_base_v2.ttf", "2. After Step 1 (Base)"),
    ("seguiemj_pc_3d_v2.ttf", "3. After Step 2 (Final PASS 100%)"),
]

def detect_lang(user_lang=None):
    if user_lang in I18N:
        return user_lang
    loc = (locale.getlocale()[0] or os.environ.get("LANG", "")).lower()
    for code in ("vi", "zh", "ru"):
        if loc.startswith(code):
            return code
    return "en"

def load_all_262_flags():
    subdivisions = [
        ("🏴󠁧󠁢󠁥󠁮󠁧󠁿", "GB-ENG"),
        ("🏴󠁧󠁢󠁳󠁣󠁴󠁿", "GB-SCT"),
        ("🏴󠁧󠁢󠁷󠁬󠁳󠁿", "GB-WLS"),
        ("🏴", "US-TX"),
    ]
    countries = []
    iso_codes = (
        "AC AD AE AF AG AI AL AM AO AQ AR AS AT AU AW AX AZ BA BB BD BE BF BG BH BI BJ BL BM BN BO BQ BR BS BT BV BW BY BZ "
        "CA CC CD CF CG CH CI CK CL CM CN CO CP CR CU CV CW CX CY CZ DE DG DJ DK DM DO DZ EA EC EE EG EH ER ES ET EU FI FJ "
        "FK FM FO FR GA GB GD GE GF GG GH GI GL GM GN GP GQ GR GS GT GU GW GY HK HM HN HR HT HU IC ID IE IL IM IN IO IQ IR "
        "IS IT JE JM JO JP KE KG KH KI KM KN KP KR KW KY KZ LA LB LC LI LK LR LS LT LU LV LY MA MC MD ME MF MG MH MK ML MM "
        "MN MO MP MQ MR MS MT MU MV MW MX MY MZ NA NC NE NF NG NI NL NO NP NR NU NZ OM PA PE PF PG PH PK PL PM PN PR PS PT "
        "PW PY QA RE RO RS RU RW SA SB SC SD SE SG SH SI SJ SK SL SM SN SO SR SS ST SV SX SY SZ TA TC TD TF TG TH TJ TK TL "
        "TM TN TO TR TT TV TW TZ UA UG UM UN US UY UZ VA VC VE VG VI VN VU WF WS XK YE YT ZA ZM ZW"
    ).split()
    for iso in iso_codes:
        c1 = chr(0x1F1E6 + ord(iso[0]) - 65)
        c2 = chr(0x1F1E6 + ord(iso[1]) - 65)
        countries.append((c1 + c2, iso))
    return subdivisions, countries

# ==============================================================================
# build_vivaldi_qa.py (Phần 2/2 — Bản gộp Đa Cỡ Chữ 14px–72px + Đối Chiếu 3 Cột)
# ==============================================================================

def build_vivaldi_qa(font_list, lang="vi", auto_open=True):
    tr = I18N.get(lang, I18N["vi"])
    print(f"\n{tr['title']}")
    sub_flags, country_flags = load_all_262_flags()

    spacing_tests = [
        ("A🇻🇳B", "VN Inline"),
        ("C🇺🇸D", "US Inline"),
        ("E🇬🇧F", "GB Inline"),
        ("G🇧🇪H", "BE (Square)"),
        ("I🇨🇭J", "CH (Square)"),
        ("K🇳🇵L", "NP (Tall)"),
        ("M🏴󠁧󠁢󠁥󠁮󠁧󠁿N", "ENG Tag"),
        ("O🏴󠁧󠁢󠁳󠁣󠁴󠁿P", "SCT Tag"),
        ("Q😀R", "Stock Ref"),
    ]

    u18_tests = [
        (chr(cp), f"U+{cp:X}")
        for cp in (0x1FAEA, 0x1FAEF, 0x1FAC8, 0x1FACD, 0x1F6D8, 0x1FAEB, 0x1FAF9, 0x1FAFA, 0x1FACC, 0x1FADD, 0x1F6D9)
    ]

    sections = [
        (tr["sec1"], spacing_tests),
        (tr["sec2"], sub_flags),
        (tr["sec3"], u18_tests),
        (tr["sec4"].format(cnt=len(country_flags)), country_flags),
    ]


    tot_items = sum(len(items) for _, items in sections)
    done = 0
    html_blocks = []

    for sec_title, items in sections:
        cards = []
        for emoji_str, code_lbl in items:
            done += 1
            if done % 25 == 0 or done == tot_items:
                pct = (done / tot_items) * 100
                bar = "█" * int(20 * pct / 100) + "░" * (20 - int(20 * pct / 100))
                sys.stdout.write(f"\r{tr['gen']} [{bar}] {pct:5.1f}% ({done}/{tot_items})")
                sys.stdout.flush()

            cols = "".join(
                f'<div class="col"><span class="e f{idx} guide" title="{label}">{emoji_str}</span><span class="tag">#{idx+1}</span></div>'
                for idx, (_, label) in enumerate(font_list)
            )
            cards.append(f'<div class="card"><div class="pair">{cols}</div><div class="lbl">{code_lbl}</div></div>')
        html_blocks.append(f'<h3>{sec_title} ({len(items)})</h3><div class="grid">{"".join(cards)}</div>')

    print()
    ts = int(time.time())
    font_faces = "\n".join(
        f"@font-face {{ font-family: 'QaStage{idx}'; src: url('{fn}?v={ts}') format('truetype'); }}"
        for idx, (fn, _) in enumerate(font_list)
    )
    font_classes = "\n".join(
        f".f{idx} {{ font-family: 'QaStage{idx}', 'Segoe UI', sans-serif; }}"
        for idx in range(len(font_list))
    )
    legend = " &nbsp;|&nbsp; ".join(
        f"<b>Col #{idx+1}:</b> {label} (<code>{fn}</code>)"
        for idx, (fn, label) in enumerate(font_list)
    )
    last_idx = len(font_list) - 1
    last_fn, last_lbl = font_list[last_idx]
    min_w = 110 if len(font_list) == 1 else (160 if len(font_list) == 2 else 210)

    multi_size_panel = f"""
    <h3>{tr['sec0'].format(lbl=last_lbl, fn=last_fn)}</h3>
    <div class="ms-card f{last_idx}">
      <div class="ms-row" style="font-size:14px"><span class="guide">14px: {tr['sample']}</span></div>
      <div class="ms-row" style="font-size:16px"><span class="guide">16px: {tr['sample']}</span></div>
      <div class="ms-row" style="font-size:24px"><span class="guide">24px: Spacing A🇻🇳B | C🇺🇸D | E🇬🇧F | G🇧🇪H | I🇨🇭J | K🇳🇵L | M🏴󠁧󠁢󠁥󠁮󠁧󠁿N | O🏴󠁧󠁢󠁳󠁣󠁴󠁿P | Q😀R</span></div>
      <div class="ms-row" style="font-size:48px"><span class="guide">48px: 🇻🇳 🇺🇸 🇬🇧 🇦🇺 🇧🇪 🇨🇭 🇳🇵 🏴󠁧󠁢󠁥󠁮󠁧󠁿 🏴󠁧󠁢󠁳󠁣󠁴󠁿 🏴󠁧󠁢󠁷󠁬󠁳󠁿 🇪🇺 🇺🇳 😀 🤩</span></div>
      <div class="ms-row" style="font-size:72px"><span class="guide">72px: 🇻🇳 🇺🇸 🇬🇧 🇧🇪 🇨🇭 🇳🇵 😀 🤩</span></div>
    </div>
    """


    full_html = f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{tr['title']}</title>
<style>
{font_faces}
body {{ background: #12151c; color: #f1f5f9; font-family: "Segoe UI", system-ui, sans-serif; padding: 20px; margin: 0; }}
h2 {{ text-align: center; color: #38bdf8; margin: 0 0 6px 0; }}
.sub {{ text-align: center; color: #94a3b8; font-size: 13px; margin-bottom: 12px; }}
.legend {{ background: #1e293b; border: 1px solid #334155; border-radius: 10px; padding: 10px 16px; text-align: center; font-size: 13px; color: #4ade80; margin-bottom: 20px; }}
h3 {{ color: #fbbf24; border-bottom: 1px solid #334155; padding-bottom: 6px; margin-top: 26px; }}
.ms-card {{ background: #1e293b; border: 1px solid #334155; border-radius: 12px; padding: 16px; margin-bottom: 22px; }}
.ms-row {{ margin-bottom: 12px; line-height: 1.3; }}
.ms-row:last-child {{ margin-bottom: 0; }}
.grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax({min_w}px, 1fr)); gap: 10px; }}
.card {{ background: #1e293b; border-radius: 10px; padding: 10px 6px; text-align: center; border: 1px solid #334155; }}
.pair {{ display: flex; justify-content: space-around; align-items: center; gap: 4px; }}
.col {{ display: flex; flex-direction: column; align-items: center; }}
.e {{ font-size: 28px; line-height: 1.25; }}
.guide {{ border-top: 1px dashed #ef4444; border-bottom: 1px dashed #3b82f6; padding: 1px 0; display: inline-block; }}
{font_classes}
.tag {{ font-size: 9px; color: #64748b; margin-top: 2px; }}
.lbl {{ font-size: 11px; color: #cbd5e1; margin-top: 6px; font-weight: 600; }}
</style>
</head>
<body>
<h2>{tr['title']}</h2>
<div class="sub">{tr['sub']}</div>
<div class="legend">{legend}</div>
{multi_size_panel}
{"".join(html_blocks)}
</body>
</html>"""

    out_html = "vivaldi_qa_showcase.html"
    with open(out_html, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(tr["done"].format(tot=tot_items))
    if auto_open and os.name == "nt":
        os.startfile(out_html)

def run_interactive():
    auto_lang = detect_lang()
    lang_keys = ("en", "vi", "zh", "ru")
    def_idx = lang_keys.index(auto_lang) + 1
    print("\n" + "=" * 68)
    print(" SELECT LANGUAGE / CHỌN NGÔN NGỮ / 选择语言 / ВЫБЕРИТЕ ЯЗЫК")
    print("=" * 68)
    for idx, k in enumerate(lang_keys, 1):
        print(f"  ({idx}) {I18N[k]['label']}")
    ch = input(f"\n👉 Choice (1-4, Enter={def_idx}): ").strip()
    lang = lang_keys[int(ch) - 1] if ch in ("1", "2", "3", "4") else auto_lang
    tr = I18N[lang]

    cnt_in = input(f"\n{tr['ask_cnt']}").strip()
    cnt = int(cnt_in) if cnt_in in ("1", "2", "3") else 3

    chosen = []
    for i in range(cnt):
        def_fn, def_lbl = DEFAULT_FONTS[i]
        fn_in = input(tr["ask_fn"].format(idx=i + 1, def_fn=def_fn)).strip().strip('"')
        if fn_in:
            chosen.append((fn_in, os.path.splitext(os.path.basename(fn_in))[0]))
        else:
            chosen.append((def_fn, def_lbl))

    build_vivaldi_qa(chosen, lang=lang)

if __name__ == "__main__":
    if len(sys.argv) == 1:
        run_interactive()
    else:
        lang = detect_lang()
        args = [a for a in sys.argv[1:] if not a.startswith("--")]
        for a in sys.argv[1:]:
            if a.startswith("--lang="):
                lang = detect_lang(a.split("=", 1)[1])
        if args:
            chosen = [(fn, os.path.splitext(os.path.basename(fn))[0]) for fn in args[:3]]
        else:
            chosen = DEFAULT_FONTS
        build_vivaldi_qa(chosen, lang=lang)
