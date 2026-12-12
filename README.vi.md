# 🚀 Flag Emoji for Windows Pro (`COLRv1` + `CBDT` Hybrid Engine)

**🌐 Ngôn ngữ / Language / 语言 / Язык:**  
🇺🇸 [English](README.md) | 🇻🇳 **Tiếng Việt** | 🇨🇳 [中文 (Chinese)](README.zh.md) | 🇷🇺 [Русский (Russian)](README.ru.md)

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

> 🌐 **[Trang Minh Họa (4 Ngôn Ngữ)](https://tuannvbg.github.io/flag-emoji-for-windows-pro)** • 📋 **[Nhật Ký Phiên Bản (`v2.0.0`)](CHANGELOG.vi.md)** • 🛠️ **[Sổ Tay Kỹ Thuật](ENGINEERING_NOTES.vi.md)** • 🔤 **Unicode 1.0 → 18.0** • 🪟 **Win11 Pure Hybrid (`13.64 MB`)** • 🖥️ **Ultra HD 8-Strike (`20→192px`)** • 📱 **Honor / Huawei `.hwt` Sẵn Sàng** • ✅ **Giải Quyết Issue #3**


**Bộ công cụ toàn diện giúp mang trọn bộ 262 quốc kỳ, hiệu ứng Fluent 3D của Windows 11 và chuẩn Unicode 17.0 / 18.0 lên Windows 11, Windows 10 và điện thoại Honor / Huawei (MagicOS / EMUI).**  
Kết hợp giữa vector **3D `COLRv1`** nguyên bản của Microsoft với **7.079+ ảnh bitmap `CBDT/CBLC`** sắc nét, **3.136 tổ hợp gia đình/cặp đôi ZWJ đa tông da**, trong một quy trình xử lý nhị phân gọn gàng, sạch sẽ.

👉 **[Khám Phá Trang Minh Họa Tương Tác & Thư Viện Kiểm Thử 4 Ngôn Ngữ](https://tuannvbg.github.io/flag-emoji-for-windows-pro)**

---

📋 **[Nhật Ký Phiên Bản Đầy Đủ (`v1.0.0` → `v2.0.0`)](CHANGELOG.vi.md)** | 🌐 **Bộ Ba Hệ Sinh Thái:** [Thế Hệ 1 (`unicode-flags-for-windows`)](https://github.com/tuannvbg/unicode-flags-for-windows) • **Thế Hệ 2 (`flag-emoji-for-windows-pro`)** • [Thế Hệ 3 (`universal-emoji-forge`)](https://github.com/tuannvbg/universal-emoji-forge)

---


## 🆕 Điểm Mới Trong `v2.0.0` (`Phiên Bản Chuẩn Hóa Typographic Precision` — `PASS 100%`)

Kế thừa kiến trúc lai **`COLRv1` + `CBDT` của `v1.0.0`** bên dưới, phiên bản **`v2.0.0`** chuẩn hóa toàn diện thông số kiểu chữ OpenType, tối ưu tái chế Shared-GID, bổ sung Supersampling x2 và bộ cài đặt tự động 1-Click:

1. **Đồng Bộ Chính Xác `hmtx` & Khóa Chiều Cao Dòng (`add_emoji_smart_cbdt_pro.py`):**
   * Chuẩn hóa độ rộng tiến `advanceWidth = 2812` và lề trái `lsb = 0` trên **100% slot `COLR` tái chế** (`457` bitmap) cùng toàn bộ cờ và chuỗi mới thêm—loại bỏ hoàn toàn lỗi dính chữ (`A🇻🇳B`) trên các trình duyệt nhân Chromium (Vivaldi, Chrome, Edge).
   * Khóa cứng toàn bộ 11 chỉ số khung bao toàn cục và độ cao dòng (`head`, `hhea`, `OS/2`) với `reorderTables=False` khớp 100% với `seguiemj.ttf` gốc của Microsoft, giúp giảm tổng số glyph của bản `PureHybrid` từ `65,352` (`v1.0`) xuống chỉ còn **`64,895 / 65,535` (`+12 GID`)** và bản `FullHybrid` từ `65,527` xuống còn **`65,192 / 65,535`**—đồng thời chừa trống từ **65,077** đến **58,456 slot `CBDT`** cho Unicode 19.0+.
2. **Supersampling x2, Viền Đệm Bóng Đổ Động & Cache Đĩa (`colr2cbdt_3d_skia.py`):**
   * Render ở độ phân giải gấp đôi `218px` (`2x`) trước khi thu nhỏ `LANCZOS` về `109px` kèm viền đệm động `5.5%`, xử lý đa tiến trình, lưu bộ nhớ đệm đĩa `.cbdt_cache` và khóa trần `BearingY <= sTypoAscender` chống cắt ngọn (**0 bitmap bị cắt**).
3. **Bộ Cài Đặt 1-Click UAC `.bat` & `.reg` + Bộ Kiểm Định QA 4 Ngôn Ngữ (`EN / VI / ZH / RU`):**
   * Tự động xuất tệp `Install_<font>.bat` (tự xin quyền Admin UAC) + `Install_<font>.reg` chuẩn UTF-16 LE (`Restore_Stock_SegoeUIEmoji.bat` để khôi phục font gốc), đi kèm công cụ kiểm định `audit_typographic_metrics.py` (`PASS 100%`) và trình đối chiếu trình duyệt không cần khởi động lại máy `build_vivaldi_qa.py`.

   ![Đối Chiếu Typographic & Chống Cắt Ngọn v1.0 vs v2.0](assets/v1_vs_v2_qa.png)  
   *Kiểm định song song trên Chromium/Vivaldi (`14px → 72px`): `seguiemj.ttf` gốc (Cột #1), `v1.0` (Cột #2) và `v2.0` (`PASS 100%`, Cột #3).*

   ![Kiểm Định Ngân Sách Glyph OpenType & Typographic PASS 100% v2.0](assets/glyph_budget_proof_v2.png)  
   *Kiểm định nhị phân `v2.0` (`fontTools`): `PureHybrid` rút gọn xuống `64,895 / 65,535` (`+12 GID`) và `FullHybrid` rút gọn xuống `65,192 / 65,535`, đạt `PASS 100%` trên cả 4 hạng mục.*

### ⚡ Lệnh Cài Đặt Nhanh, Đóng Gói & Kiểm Định Dành Cho Developer (`v2.0.0`)

* **Cài Đặt 1-Click (Windows 11 / 10):**  
  Nhấp đúp tệp `Install_<tên_font>.bat` được tự động sinh ra (tự xin quyền Admin UAC, chép font vào `C:\Windows\Fonts\` và nạp `Install_<tên_font>.reg`), sau đó khởi động lại trình duyệt.
* **Đóng Gói Bản Full 3D Hybrid (`Win11 + Win10` — `65,192 / 65,535` GID):**
  ```bash
  python colr2cbdt_3d_skia.py seguiemj.ttf seguiemj_full_base_v2.ttf --lang vi && python add_emoji_smart_cbdt_pro.py seguiemj_full_base_v2.ttf NotoColorEmoji.ttf Twemoji.Mozilla_cbdt.ttf seguiemj_full_3d_v2.ttf --lang vi
  ```
* **Chạy Kiểm Định Ngân Sách Glyph OpenType, Slot `CBDT` & Chứng Nhận `PASS 100%`:**
  ```bash
  python -c "from fontTools.ttLib import TTFont; files=[('Microsoft Stock (seguiemj.ttf)', 'seguiemj.ttf'), ('Win11 PureHybrid v2.0 (13.64 MB)', 'seguiemj_pc_3d_v2.ttf'), ('Win11+Win10 FullHybrid v2.0', 'seguiemj_full_3d_v2.ttf')]; print(f'{\"Font Edition\":<38} | {\"Total GID\":<14} | {\"COLR Vectors\":<12} | {\"CBDT Bitmaps\":<14} | {\"Free CBDT Slots\"}'); print('-'*98); [print(f'{n:<38} | {len(TTFont(p).getGlyphOrder()):>6}/65535   | {len(TTFont(p)[\"COLR\"].table.BaseGlyphRecordArray.BaseGlyphRecord) if \"COLR\" in TTFont(p) else 0:>12} | {len(next(iter(TTFont(p)[\"CBDT\"].strikeData))) if \"CBDT\" in TTFont(p) else 0:>6}/65535   | {(65535 - (len(next(iter(TTFont(p)[\"CBDT\"].strikeData))) if \"CBDT\" in TTFont(p) else 0)):>15}') for n,p in files]" && python audit_typographic_metrics.py seguiemj.ttf seguiemj_full_3d_v2.ttf --lang vi
  ```
* **Đối Chiếu Trực Quan Trên Trình Duyệt Không Cần Reboot (`14px → 72px`):**
  ```bash
  python build_vivaldi_qa.py seguiemj.ttf seguiemj_pc_base_v2.ttf seguiemj_pc_3d_v2.ttf --lang=vi
  ```

## ✨ Những Đột Phá Kiến Trúc Cốt Lõi

1. **Chế Độ Pure PC Hybrid (`--pc-hybrid` — `13.59 MB`):**  
   Thay vì làm phình dung lượng font trên Windows 11 bằng hàng nghìn ảnh thừa, `--pc-hybrid` chỉ tạo một vỏ bảng `CBDT` tối giản từ 1 glyph mẫu (`12.34 MB`) và cấy đúng phần còn thiếu là **262 quốc kỳ + Full Unicode 18.0** (`13.59 MB` thành phẩm) — giữ nguyên **100% vector `COLRv1` gốc** cho mọi emoji và tổ hợp ZWJ có sẵn của Windows 11.
2. **Hai Lớp `COLRv1` & `CBDT` Độc Lập + Sức Chứa Hàng Trăm Năm (Tái Chế Slot):**  
   Bảng vector `COLRv1` nguyên bản của Microsoft được giữ nguyên **100%** (`3.487` vector gốc, thêm `0`), trong khi lớp bitmap `CBDT` độc lập chỉ sử dụng **`458` slot** (bản `PureHybrid`, tổng `65.352 / 65.535`) hoặc **`7.079` slot** (bản `FullHybrid`, tổng `65.527 / 65.535`) nhờ cơ chế tái chế slot (`recyclable_step1`). Giải pháp này hỗ trợ hàng nghìn chuỗi ZWJ đa người động, đầy đủ các lá cờ và chuẩn Unicode 18.0, đồng thời bảo toàn **`65.077` đến `58.456` slot `CBDT` trống** cho hàng trăm năm cập nhật Unicode tương lai.

   ![Kiểm Chứng Ngân Sách Glyph OpenType & Bảng CBDT](assets/glyph_budget_proof.png)  
   *Kiểm định nhị phân qua `fontTools` đối chiếu `seguiemj.ttf` gốc của Windows 11 với hai bản `PureHybrid` và `FullHybrid`.*
> **💡 Ghi Chú Kỹ Thuật: Vì Sao `64,895 – 65,192 / 65,535` Trong Bảng `maxp` KHÔNG Phải Là Sắp Hết Chỗ Cho Unicode 19.0+?**
>
> Thoạt nhìn thấy con số `64,895+ / 65,535` glyph trong bảng `maxp`, nhiều lập trình viên (thậm chí cả các mô hình AI hàng đầu!) dễ lầm tưởng font chỉ còn vài trăm ô trống trước khi chạm trần 16-bit (`uint16`) của chuẩn OpenType. **Trên thực tế, vẫn còn hơn 58,456 đến 65,077 ô bitmap hoàn toàn trống!**
>
> * **Ví Von "Cùng Một Địa Chỉ Nhà, Khác Tầng Lầu":** Hãy hình dung mỗi `GlyphID` giống như một **số nhà** bên trong tệp font. Tệp `seguiemj.ttf` gốc của Microsoft đã đăng ký sẵn hơn 61,000 số nhà chỉ để chứa các thành phần vector nhỏ bên trong (mắt, lông mày, dải chuyển sắc bóng đổ) ở **Tầng Trệt (`COLRv1`)**. Các số nhà thành phần phụ này *không bao giờ* được gọi trực tiếp bởi bảng phím (`cmap`) hay quy tắc ghép chữ (`GSUB`).
> * **Tái Chế Slot Không Xung Đột (Zero-Collision Slot Recycling):** Thay vì xây thêm nhà mới ở cuối đường (làm phình `maxp` chạm ngưỡng 65,535), bộ công cụ của chúng tôi khóa chặt toàn bộ số nhà đang hoạt động (`protected_glyphs`: ký tự hệ thống, `cmap`, chuỗi `GSUB` và mục gốc `BaseGlyph` của `COLR`), sau đó **tái sử dụng phần Tầng Lầu còn bỏ trống (`CBDT` bitmap)** của chính các số nhà thành phần phụ `COLR` an toàn đó.
> * **Độc Lập Tuyệt Đối 100% Giữa Hai Tầng:** Bộ dựng hình `COLRv1` của Windows 11 chỉ đi vào Tầng Trệt để ghép các vector gốc, trong khi bộ dựng hình bitmap `CBDT` chỉ lên Tầng Lầu để lấy cờ quốc gia và emoji Unicode 18.0/19.0+ — **không bao giờ va chạm hay ghi đè lẫn nhau**.
> * **Dư Địa Hàng Thế Kỷ:** Ngay cả khi Unicode 19.0, 20.0 hay 25.0 bổ sung thêm hàng nghìn emoji mới, tổng số địa chỉ `maxp` vẫn gần như đứng yên trong khi tận dụng tới **58,456 – 65,077 slot `CBDT` trống**.

3. **Bản Ultra HD 8 Mức Chuẩn Apple + Noto (`20 → 192px`):**  
   Công cụ `make_apple_multistrike.py` xóa sạch bảng `COLR/CPAL` và nội suy đa luồng từ bản gốc `192px` ra đủ **8 mức độ phân giải (`20, 32, 40, 48, 64, 96, 160, 192 px`)** — vượt qua giới hạn 7 mức của Apple Color Emoji để hiển thị sắc nét tuyệt đối trên màn hình 2K/4K.
4. **Bí Quyết System Fallback Trên Honor MagicOS / Android (`FALLBACK_CHARS`):**  
   Đồng bộ `VS16` (`U+FE0F`) vào bảng **`cmap` Format 14 (UVS)** giúp bàn phím di động không bị thiếu icon, đồng thời gỡ bỏ các mũi tên văn bản (`→`, `➔`, `➜`, `⇒`) và dấu gạch ngang (`—`, `–`, `―`) khỏi `cmap` — kích hoạt cơ chế fallback tự nhiên của Android giúp dấu câu trong tin nhắn không bao giờ bị biến thành khoảng trắng.

> **Giải quyết 100% [Chasmical/flag-emojis-for-windows#3](https://github.com/Chasmical/flag-emojis-for-windows/issues/3):** Định hình qua HarfBuzz và render bằng Skia trọn vẹn mọi chuỗi ZWJ đa tông da của Windows 11!

---

## 💡 Định Hướng Tương Lai & Ý Tưởng Cộng Đồng

* **Kiến Trúc Lai Chéo Đa Bảng Xuyên Hệ Điều Hành (`COLRv1 + sbix + CBDT` Dùng Chung `GID`):**  
  Vì động cơ này đã kết hợp thành công `COLRv1` gốc với `CBDT` qua cơ chế **dùng chung Glyph ID (`Shared GID`)** đồng thời có sẵn trình tạo bảng `sbix` đa độ phân giải (`make_apple_multistrike.py`), bước tiến kiến trúc tiếp theo là đóng gói **`COLRv1 + sbix + CBDT`** (hoặc **`sbix + CBDT`**) trong cùng một tệp `.ttf` duy nhất — giúp hiển thị nguyên bản trên cả **Windows 10/11** (`COLRv1`/`CBDT`), **Android** (`CBDT`) lẫn **macOS / iOS / Bộ phần mềm đồ họa Adobe** (`sbix`) mà không làm phình bảng `GID`. *(Rất hoan nghênh các thành viên cộng đồng có thiết bị macOS/iOS cùng tham gia thử nghiệm và đóng góp!)*

## 📦 4 Phiên Bản Phát Hành Tối Ưu

| Phiên bản | Nền tảng mục tiêu | Thời gian build | Dung lượng | Kiến trúc kỹ thuật |
| :--- | :--- | :---: | :---: | :--- |
| **Win11 Pure Hybrid** (`--pc-hybrid`) | **Windows 11 PC** | ~60 giây | **13.59 MB** | 100% vector `COLRv1` gốc cho emoji Win11/ZWJ + `CBDT` cho 262 cờ & Unicode 18.0 |
| **Win10 / Full Hybrid** (`109px`) | **Windows 10 & Ứng dụng cũ** | ~5 phút | **40.94 MB** | Đầy đủ `COLRv1` + **7.079** ảnh 3D `109px` (3.136 chuỗi ZWJ + 262 cờ + U18.0) |
| **Ultra HD 8-Strike** (`20 → 192px`) | **Màn hình 2K/4K (Chuẩn Apple)** | ~7 phút | **~110 MB** | Thuần bitmap 3D đủ **8 mức (`20, 32, 40, 48, 64, 96, 160, 192 px`)**, xóa sạch `COLR` |
| **Honor / Huawei `.hwt`** | **MagicOS / EMUI (Android)** | ~5 giây | **31.94 MB** | **7.079** ảnh 3D + **342 `VS16`** Format 14 + **6.144 `GSUB`** rules + System Fallback |

---

## 🚀 Hướng Dẫn Build Nhanh (CLI)

### 1. Cài Đặt Thư Viện
Đặt sẵn `seguiemj.ttf` (Windows 11), `NotoColorEmoji.ttf` (CBDT U18.0), `Twemoji.Mozilla_cbdt.ttf` (262 cờ) và `template.hwt` (nếu đóng gói cho Honor) vào thư mục dự án:
```bash
pip install -r requirements.txt
```

### 2. Build Bản Windows 11 Pure Hybrid (`--pc-hybrid` — Khuyên dùng, `13.59 MB`)
```bash
python colr2cbdt_3d_skia.py seguiemj.ttf seguiemj_pc_base.ttf --pc-hybrid
python add_emoji_smart_cbdt_pro.py seguiemj_pc_base.ttf NotoColorEmoji.ttf Twemoji.Mozilla_cbdt.ttf seguiemj_win11_hybrid.ttf
```

### 3. Build Bản Full 3D & Theme Honor / Huawei `.hwt`
```bash
python colr2cbdt_3d_skia.py seguiemj.ttf seguiemj_3d_pro.ttf
python add_emoji_smart_cbdt_pro.py seguiemj_3d_pro.ttf NotoColorEmoji.ttf Twemoji.Mozilla_cbdt.ttf seguiemj_3d_pro_final.ttf
python merge_emoji_into_honor_font_pro.py template.hwt seguiemj_3d_pro_final.ttf Win11_3D_Honor.hwt
```

### 4. Build Bản Apple + Noto Ultra HD 8 Mức (`20, 32, 40, 48, 64, 96, 160, 192 px`)
```bash
python colr2cbdt_3d_skia.py seguiemj.ttf seguiemj_192_base.ttf --ppem 192 --strip-colr
python add_emoji_smart_cbdt_pro.py seguiemj_192_base.ttf NotoColorEmoji.ttf Twemoji.Mozilla_cbdt.ttf seguiemj_192_final.ttf
python make_apple_multistrike.py seguiemj_192_final.ttf Win11_Ultra8Strikes_3D.ttf
```

---

## 💻 Cách Cài Đặt

* **Windows 11 / 10 (Cài bằng file `.reg` an toàn — Khuyên dùng):**
  1. Nhấn chuột phải vào file font bạn chọn (`seguiemj_win11_hybrid.ttf`, `seguiemj_3d_pro_final.ttf` hoặc `Win11_Ultra8Strikes_3D.ttf`) → chọn **Install for all users** (để Windows tự chép file vào `C:\Windows\Fonts\`).
  2. Chạy file `Install_Win11_Hybrid_Emoji.reg` (trỏ khóa `"Segoe UI Emoji (TrueType)"` trong `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Fonts` sang tên font mới mà **không cần ghi đè file hệ thống gốc** của Microsoft) rồi khởi động lại máy hoặc trình duyệt.
  3. Khi muốn quay về mặc định, chỉ cần bấm đúp vào file `Restore_Default_SegoeUIEmoji.reg`.
* **Honor / Huawei (MagicOS / EMUI):**  
  Chép file `Win11_3D_Honor.hwt` vào thư mục `Bộ nhớ trong/Honor/Themes/` (hoặc `Huawei/Themes/`), mở ứng dụng **Chủ đề (Themes)** → **Tôi (Me)** → **Chủ đề (Themes)** và nhấn **Áp dụng (Apply)**.
---

## 🙏 Lời Cảm Ơn & Công Cụ Hỗ Trợ

Dự án được hoàn thiện nhờ sự đóng góp tuyệt vời của các thư viện mã nguồn mở, công cụ phát triển và các trợ lý AI sau:

### 1. Thư Viện Lõi & Mã Nguồn Mở
* **[FontTools](https://github.com)** — Sáng lập bởi **Just van Rossum**, duy trì bởi **Behdad Esfahbod** & đội ngũ **Google Fonts**; dùng để xử lý nhị phân các bảng OpenType/TrueType (`COLR`, `CPAL`, `CBDT`, `CBLC`, `GSUB`, `cmap`).
* **[Skia](https://skia.org) & [skia-python](https://github.com)** — Bộ máy đồ họa 2D của **Google** (Python binding bởi **Kota Yamaguchi**); dùng để render vector `COLRv1` / `COLRv0` thành ảnh bitmap độ phân giải cao.
* **[HarfBuzz](https://github.io) & [uHarfBuzz](https://github.com)** — Sáng lập bởi **Behdad Esfahbod**; bộ máy định hình văn bản OpenType dùng để ghép các chuỗi ZWJ đa người và đa tông da.
* **[pngquant](https://pngquant.org)** — Sáng lập bởi **Kornel Lesiński (PorneL)**; công cụ nén PNG giúp giảm tới 75% dung lượng bảng `CBDT` mà vẫn giữ nguyên độ trong suốt alpha.
* **[Pillow (PIL Fork)](https://python-pillow.org)** — Khởi xướng bởi **Fredrik Lundh** (`PIL`), duy trì bởi **Jeffrey A. Clark (aclark4life)** & cộng đồng; dùng để cắt khung ảnh chuẩn từng pixel, nội suy `LANCZOS` và nén `FASTOCTREE` trên di động.
* **[Chasmical/flag-emojis-for-windows](https://github.com)** — Tạo bởi **Chasmical**; nguồn cảm hứng ban đầu cho việc mang trọn bộ quốc kỳ lên Windows.

### 2. Công Cụ Lập Trình & Bộ Gõ (PC & Mobile)
* **Windows PC:** **Notepad++** (soạn thảo & chỉnh sửa mã nguồn tốc độ cao) & **UniKey** (bộ gõ tiếng Việt chuẩn mực).
* **Android Mobile:** **Termux** & **Pydroid 3** (môi trường dòng lệnh & chạy Python trực tiếp trên điện thoại để kiểm thử tức thì), cùng **Vikey** & **Laban Key** (hỗ trợ nhập liệu trong suốt quá trình nghiên cứu và thử nghiệm).

### 3. Các Trợ Lý AI Đồng Hành
* **Google Gemini**, **xAI Grok**, **OpenAI ChatGPT**, **ByteDance Dola AI** và **Microsoft Copilot** — những người bạn đồng hành đắc lực trong việc phân tích cấu trúc nhị phân OpenType, tối ưu thuật toán đa luồng và kiểm thử thực tế trên cả Windows lẫn Android.

## ⚖️ Bản Quyền Hình Ảnh & Tuyên Bố Nghiên Cứu

* **Mã nguồn công cụ (`MIT License`):** Toàn bộ các script Python, bộ xử lý bảng nhị phân OpenType và giao diện web trong kho mã này được phát hành theo giấy phép mã nguồn mở **MIT License**.
* **Bản quyền đồ họa Emoji gốc:**
  * Đồ họa **Windows 11 Fluent 3D Emoji** (`Segoe UI Emoji`) thuộc bản quyền của **Microsoft Corporation**.
  * Đồ họa **Noto Color Emoji** & **Blobmoji** thuộc bản quyền của **Google LLC** (Apache 2.0 / SIL OFL).
  * Đồ họa **Twemoji** thuộc bản quyền của **Twitter / X Corp** & cộng đồng **jdecked/twemoji** (CC-BY 4.0).
  * Đồ họa **OpenMoji** thuộc bản quyền của **OpenMoji** (CC-BY-SA 4.0).
  * **Các bộ Emoji nguồn đóng (Định hướng mở rộng cho Học tập & Nghiên cứu):** Mọi công cụ thử nghiệm tương thích với **Apple Color Emoji** (Apple Inc.), **JoyPixels** (JoyPixels Inc.), **Samsung One UI Emoji** (Samsung Electronics), **WhatsApp Emoji** hay **Facebook Emoji** trong tương lai chỉ phục vụ **mục đích học tập cá nhân, kiểm thử tương thích và nghiên cứu kỹ thuật cấu trúc font**. Toàn bộ nhãn hiệu và bản quyền thiết kế gốc thuộc về các chủ sở hữu tương ứng.

