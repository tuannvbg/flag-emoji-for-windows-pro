#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================================
 audit_typographic_metrics.py (Phần 1/2)
 [EN] Typographic Metrics & Shared-GID Auditor (EN / VI / ZH / RU)
 [VI] Công cụ kiểm định thông số Typographic & Shared-GID (Anh/Việt/Trung/Nga)
 [ZH] 排版度量与 Shared-GID 审计工具 (英/越/中/俄)
 [RU] Аудитор типографических метрик и Shared-GID (EN/VI/ZH/RU)
--------------------------------------------------------------------------------
 Author  : tuannvbg
 Code by : Gemini AI
 Date    : 2026-12-12
================================================================================
"""

import sys
import argparse
from fontTools.ttLib import TTFont

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

LANG_PACK = {
    "en": {
        "label": "🇺🇸 English",
        "title": "TYPOGRAPHIC METRICS & SHARED-GID AUDITOR (EN / VI / ZH / RU)",
        "stock": "Stock Font   : {path} (UPEM={upem}, Glyphs={glyphs})",
        "patched": "Patched Font : {path} (UPEM={upem}, Glyphs={glyphs})",
        "s1": "[1] GLOBAL BBOX & LINE-HEIGHT (head / hhea / OS/2):",
        "s2": "[2] NATIVE MICROSOFT EMOJIS hmtx -> {status}",
        "s3": "[3] 262 FLAGS & U18+ hmtx ({adv})   -> {status}",
        "s4": "[4] CBDT / CBLC ANTI-CLIPPING   -> {status}",
        "pass_g": "PASS 100%",
        "diff_g": "DIFF ({v1} -> {v2})",
        "pass_all": "🎉 RESULT: PASS 100% — All typographic metrics match stock Microsoft font!",
        "fail_all": "🛠 RESULT: FIX REQUIRED — Some metrics differ from stock font.",
        "p_stock": "Enter stock font path [default=seguiemj.ttf]: ",
        "p_mod": "Enter patched font path [default=seguiemj_pc_3d_v2.ttf]: ",
    },
    "vi": {
        "label": "🇻🇳 Tiếng Việt (Vietnamese)",
        "title": "KIỂM ĐỊNH THÔNG SỐ TYPOGRAPHIC & SHARED-GID (EN / VI / ZH / RU)",
        "stock": "Font gốc : {path} (UPEM={upem}, Glyphs={glyphs})",
        "patched": "Font mod : {path} (UPEM={upem}, Glyphs={glyphs})",
        "s1": "[1] KHUNG BAO TOÀN CỤC & ĐỘ CAO DÒNG (head / hhea / OS/2):",
        "s2": "[2] EMOJI GỐC MICROSOFT hmtx -> {status}",
        "s3": "[3] 262 CỜ & CHUỖI U18+ hmtx ({adv}) -> {status}",
        "s4": "[4] CHỐNG CẮT NGỌN CBDT/CBLC     -> {status}",
        "pass_g": "KHỚP 100%",
        "diff_g": "LỆCH ({v1} -> {v2})",
        "pass_all": "🎉 KẾT LUẬN: PASS 100% — Toàn bộ thông số typographic nguyên vẹn như font gốc Microsoft!",
        "fail_all": "🛠 KẾT LUẬN: CẦN KIỂM TRA LẠI — Có chỉ số bị lệch so với font gốc.",
        "p_stock": "Nhập đường dẫn font gốc [mặc định=seguiemj.ttf]: ",
        "p_mod": "Nhập đường dẫn font mod [mặc định=seguiemj_pc_3d_v2.ttf]: ",
    },
    "zh": {
        "label": "🇨🇳 中文 (Chinese)",
        "title": "TYPOGRAPHIC METRICS & SHARED-GID AUDITOR (EN / VI / ZH / RU)",
        "stock": "原始字体 : {path} (UPEM={upem}, Glyphs={glyphs})",
        "patched": "修改字体 : {path} (UPEM={upem}, Glyphs={glyphs})",
        "s1": "[1] 全局边界框与行高 (head / hhea / OS/2):",
        "s2": "[2] 微软原生表情 hmtx -> {status}",
        "s3": "[3] 262国旗与 U18+ hmtx ({adv}) -> {status}",
        "s4": "[4] CBDT / CBLC 防裁切检查 -> {status}",
        "pass_g": "通过 100%",
        "diff_g": "差异 ({v1} -> {v2})",
        "pass_all": "🎉 结论: PASS 100% — 所有排版参数与微软原版字体完全一致！",
        "fail_all": "🛠 结论: 需要修复 — 部分参数与原版字体不一致。",
        "p_stock": "请输入原始字体路径 [默认=seguiemj.ttf]: ",
        "p_mod": "请输入修改字体路径 [默认=seguiemj_pc_3d_v2.ttf]: ",
    },
    "ru": {
        "label": "🇷🇺 Русский (Russian)",
        "title": "АУДИТОР ТИПОГРАФИЧЕСКИХ МЕТРИК & SHARED-GID (EN / VI / ZH / RU)",
        "stock": "Исходный шрифт : {path} (UPEM={upem}, Glyphs={glyphs})",
        "patched": "Модифицирован. : {path} (UPEM={upem}, Glyphs={glyphs})",
        "s1": "[1] ГЛОБАЛЬНЫЕ МЕТРИКИ И ВЫСОТА СТРОКИ (head / hhea / OS/2):",
        "s2": "[2] ИСХОДНЫЕ ЭМОДЗИ MICROSOFT hmtx -> {status}",
        "s3": "[3] 262 ФЛАГА И U18+ hmtx ({adv}) -> {status}",
        "s4": "[4] CBDT / CBLC ЗАЩИТА ОТ ОБРЕЗКИ -> {status}",
        "pass_g": "СОВПАДАЕТ 100%",
        "diff_g": "ОТЛИЧИЕ ({v1} -> {v2})",
        "pass_all": "🎉 ИТОГ: PASS 100% — Все типографические метрики совпадают с оригиналом на 100%!",
        "fail_all": "🛠 ИТОГ: ТРЕБУЕТСЯ ПРОВЕРКА — Обнаружены отклонения от оригинала.",
        "p_stock": "Путь к исходному шрифту [seguiemj.ttf]: ",
        "p_mod": "Путь к модифицированному [seguiemj_pc_3d_v2.ttf]: ",
    },
}
# ==============================================================================
# audit_typographic_metrics.py (Phần 2/2)
# Core 4-Layer OpenType Metric Auditor + Interactive 4-Language CLI Menu
# ==============================================================================

def audit_fonts(stock_path: str, patched_path: str, lang: str = "en") -> bool:
    t = LANG_PACK.get(lang, LANG_PACK["en"])
    stock = TTFont(stock_path)
    patched = TTFont(patched_path)

    print("=" * 72)
    print(f"🔍 {t['title']}")
    print("=" * 72)
    print(f"  • {t['stock'].format(path=stock_path, upem=stock['head'].unitsPerEm, glyphs=stock['maxp'].numGlyphs)}")
    print(f"  • {t['patched'].format(path=patched_path, upem=patched['head'].unitsPerEm, glyphs=patched['maxp'].numGlyphs)}")

    # 1. Line-Height & Global Bounding Box (head / hhea / OS/2)
    print(f"\n{t['s1']}")
    checks = [
        ("head.xMin", stock["head"].xMin, patched["head"].xMin),
        ("head.yMin", stock["head"].yMin, patched["head"].yMin),
        ("head.xMax", stock["head"].xMax, patched["head"].xMax),
        ("head.yMax", stock["head"].yMax, patched["head"].yMax),
        ("hhea.ascent", stock["hhea"].ascent, patched["hhea"].ascent),
        ("hhea.descent", stock["hhea"].descent, patched["hhea"].descent),
        ("hhea.lineGap", stock["hhea"].lineGap, patched["hhea"].lineGap),
        ("OS/2.sTypoAscender", stock["OS/2"].sTypoAscender, patched["OS/2"].sTypoAscender),
        ("OS/2.sTypoDescender", stock["OS/2"].sTypoDescender, patched["OS/2"].sTypoDescender),
        ("OS/2.usWinAscent", stock["OS/2"].usWinAscent, patched["OS/2"].usWinAscent),
        ("OS/2.usWinDescent", stock["OS/2"].usWinDescent, patched["OS/2"].usWinDescent),
    ]
    all_ok = True
    for name, v1, v2 in checks:
        ok = (v1 == v2)
        all_ok = all_ok and ok
        st = f"✅ {t['pass_g']}" if ok else f"⚠️ {t['diff_g'].format(v1=v1, v2=v2)}"
        print(f"  - {name:<22}: {st}")

    # 2. Native Microsoft Emojis Integrity (hmtx & cmap)
    stock_cmap = stock.getBestCmap() or {}
    stock_hmtx = stock["hmtx"].metrics
    patched_hmtx = patched["hmtx"].metrics
    bad_orig = [
        cp for cp, gn in stock_cmap.items()
        if gn not in patched_hmtx or stock_hmtx[gn] != patched_hmtx[gn]
    ]
    s2_st = f"✅ PASS 100% ({len(stock_cmap)}/{len(stock_cmap)})" if not bad_orig else f"⚠️ DIFF ({len(bad_orig)})"
    print(f"\n{t['s2'].format(status=s2_st)}")

    # 3. New Flags & U18+ Ligatures Spacing (hmtx advanceWidth & lsb)
    ref_g = stock_cmap.get(0x1F600)
    std_adv = stock_hmtx[ref_g][0] if ref_g in stock_hmtx else 2812
    ri_g = {stock_cmap[c] for c in range(0x1F1E6, 0x1F200) if c in stock_cmap}
    if 0x1F3F4 in stock_cmap:
        ri_g.add(stock_cmap[0x1F3F4])

    flag_gids = set()
    if "GSUB" in patched and patched["GSUB"].table.LookupList:
        for lk in patched["GSUB"].table.LookupList.Lookup:
            for st in lk.SubTable:
                for fg, ligs in (getattr(st, "ligatures", None) or {}).items():
                    if fg in ri_g or fg.startswith(("u1F1E", "u1F1F", "u1F3F4")):
                        for lg in ligs:
                            flag_gids.add(lg.LigGlyph)

    bad_flg = [
        g for g in flag_gids
        if g in patched_hmtx and (patched_hmtx[g][0] != std_adv or patched_hmtx[g][1] < 0)
    ]
    s3_st = f"✅ PASS 100% ({len(flag_gids)}/{len(flag_gids)})" if not bad_flg else f"⚠️ DIFF ({len(bad_flg)})"
    print(t["s3"].format(adv=std_adv, status=s3_st))

    # 4. CBDT / CBLC Bitmap Anti-Clipping Check
    clipped = 0
    if "CBLC" in patched and "CBDT" in patched:
        ratio = patched["OS/2"].sTypoAscender / float(patched["head"].unitsPerEm)
        for s in patched["CBLC"].strikes:
            lim = round(s.bitmapSizeTable.ppemY * ratio) + 2
            for sub in s.indexSubTables:
                if hasattr(sub, "metrics") and sub.metrics.horiBearingY > lim:
                    clipped += 1
        s4_st = "✅ PASS 100% (0 clipped)" if clipped == 0 else f"⚠️ DIFF ({clipped} clipped)"
        print(t["s4"].format(status=s4_st))

    passed = all_ok and not bad_orig and not bad_flg and clipped == 0
    print("=" * 72)
    print(t["pass_all"] if passed else t["fail_all"])
    print("=" * 72)

    stock.close()
    patched.close()
    return passed


def run_interactive_menu():
    lang_keys = ("en", "vi", "zh", "ru")
    print("=" * 72)
    print(" SELECT LANGUAGE / CHỌN NGÔN NGỮ / 选择语言 / ВЫБЕРИТЕ ЯЗЫК")
    print("=" * 72)
    for idx, k in enumerate(lang_keys, 1):
        print(f"  [{idx}] {LANG_PACK[k]['label']}")
    choice = input("\n👉 Choice [1-4, default=1]: ").strip()
    lang = lang_keys[int(choice) - 1] if choice in ("1", "2", "3", "4") else "en"
    t = LANG_PACK[lang]

    stock_p = input(t["p_stock"]).strip().strip('"') or "seguiemj.ttf"
    mod_p = input(t["p_mod"]).strip().strip('"') or "seguiemj_pc_3d_v2.ttf"
    print()
    sys.exit(0 if audit_fonts(stock_p, mod_p, lang) else 1)


if __name__ == "__main__":
    if len(sys.argv) == 1:
        run_interactive_menu()
    else:
        parser = argparse.ArgumentParser(description="Typographic Metrics & Shared-GID Auditor (EN/VI/ZH/RU)")
        parser.add_argument("stock", help="Stock Microsoft seguiemj.ttf path")
        parser.add_argument("patched", help="Patched font path")
        parser.add_argument("--lang", choices=["en", "vi", "zh", "ru"], default="en", help="Console UI language")
        args = parser.parse_args()
        sys.exit(0 if audit_fonts(args.stock, args.patched, args.lang) else 1)
