# 📋 Nhật Ký Phiên Bản — Flag Emoji for Windows Pro (`COLRv1` + `CBDT` Hybrid Engine)

**🌐 Language / Ngôn ngữ / 语言 / Язык:**  
🇺🇸 [English](CHANGELOG.md) | 🇻🇳 **Tiếng Việt** | 🇨🇳 [中文 (Chinese)](CHANGELOG.zh.md) | 🇷🇺 [Русский (Russian)](CHANGELOG.ru.md)

⬅️ **[Quay lại Trang Chủ Dự Án (`README.vi.md`)](README.vi.md)** | 🌐 **[Trang Minh Họa 4 Ngôn Ngữ](https://github.io)**

Tài liệu này ghi lại chi tiết các nâng cấp kiến trúc, chuẩn hóa thông số kiểu chữ (typographic) và công cụ kiểm định chất lượng của **`flag-emoji-for-windows-pro`**.

---

## [v2.0.0] — 2026-12-12 (`Phiên Bản Chuẩn Hóa Typographic Precision`)

### 🔍 Đối Chiếu Trực Quan `v1.0` vs. `v2.0` (Kiểm Định Trên Chromium / Vivaldi)


| Phiên Bản | Kiểm Định Khoảng Cách Chữ & Chống Cắt Ngọn (`Vivaldi / Chrome`) | Kết Quả `audit_typographic_metrics.py` |
| :---: | :---: | :--- |
| **`v1.0.0` (Trước)** | ![v1.0 Before QA](assets/v1_before_qa.png)<br>*`v1.0` (`seguiemj_pc_3d_final.ttf`): Các slot `COLR` tái chế giữ nguyên `hmtx` cũ khiến chữ kế bên bị dính sát (`A🇻🇳B`) và lệch nhẹ chiều cao.* | ⚠️ `New Flags hmtx (2812): DIFF (262)` |
| **`v2.0.0` (Sau)** | ![v1.0 vs v2.0 QA](assets/v1_vs_v2_qa.png)<br>*`v2.0` (`seguiemj_pc_3d_v2.ttf`, Cột #3): Toàn bộ 262 cờ & chuỗi mới khóa chuẩn `advanceWidth = 2812`, `lsb = 0` và `BearingY <= sTypoAscender` từ `14px → 72px`.* | 🎉 **`PASS 100%` (Đạt cả 4 hạng mục)** |


---

### ✨ Điểm Mới & Khắc Phục Triệt Để Trong `v2.0.0`

1. **Đồng Bộ Chính Xác `hmtx` Cho Toàn Bộ Slot Shared-GID (`add_emoji_smart_cbdt_pro.py`):**
   * Chuẩn hóa độ rộng tiến (`advanceWidth = 2812`) và lề trái (`lsb = 0`) cho **100% slot `COLR` tái chế** (`457` bitmap) cùng toàn bộ 262 cờ và chuỗi mới—khớp từng pixel với emoji gốc Microsoft (`😀`), loại bỏ hoàn toàn lỗi dính chữ trên Vivaldi, Chrome và Edge.
   * Khóa cứng toàn bộ 11 chỉ số khung bao toàn cục và độ cao dòng (`head.xMin/yMin/xMax/yMax`, `hhea.ascent/descent/lineGap`, `OS/2.sTypoAscender/Descender/LineGap`, `usWinAscent/Descent`) với `reorderTables=False` y hệt `seguiemj.ttf` gốc của Microsoft.
   * Giảm tổng mức tăng glyph của bản `PureHybrid` xuống chỉ còn **`+12 GID` (`64,895 / 65,535` so với `64,883` gốc)**—gọn hơn mức `65,352` của `v1.0.0`—nhờ bảo vệ chính xác `GSUB` và `glyf` composite, chừa trống tới **65,077 slot `CBDT`** cho Unicode 19.0+.

2. **Supersampling x2, Viền Đệm Bóng Đổ Động & Cache Đĩa (`colr2cbdt_3d_skia.py`):**
   * Bổ sung **Supersampling x2 (`218px` → `109px` LANCZOS)** kèm viền đệm động (`5.5%`) giúp cạnh tròn mượt mà và **không bao giờ cắt viền bóng đổ 3D**.
   * Tích hợp **render đa tiến trình (`ProcessPoolExecutor`)**, **bộ nhớ đệm đĩa (`.cbdt_cache`)** cho cả glyph đơn lẫn chuỗi ZWJ HarfBuzz, **nén thích ứng `pngquant`** và thanh tiến trình 4 ngôn ngữ hiển thị **ETA thời gian còn lại**.
   * Khóa trần chỉ số `BearingY` của bảng `CBDT / CBLC` dưới ngưỡng `OS/2.sTypoAscender` (**0% bị cắt ngọn**).

3. **Tự Động Sinh Bộ Cài Đặt 1-Click UAC `.bat` & `.reg`:**
   * `add_emoji_smart_cbdt_pro.py` tự động xuất kèm tệp `Install_<font>.bat` (tự động xin quyền Admin UAC, chép font vào `%WINDIR%\Fonts` và nạp Registry Redirect) cùng với `Install_<font>.reg`, `Restore_Stock_SegoeUIEmoji.bat` và `Restore_Stock_SegoeUIEmoji.reg`.

4. **Bộ Công Cụ Kiểm Định Chất Lượng 4 Ngôn Ngữ (`EN / VI / ZH / RU`):**
   * **`audit_typographic_metrics.py`:** Công cụ kiểm định tự động 4 tầng đối chiếu `head/hhea/OS/2` (`11/11 KHỚP 100%`), toàn vẹn emoji gốc Microsoft (`2.028/2.028 PASS`), 262 cờ & chuỗi U18+ `advanceWidth=2812` (`263/263 PASS`) và chống cắt ngọn `CBDT/CBLC` (`0 clipped`).
   * **`build_vivaldi_qa.py`:** Trình tạo trang đối chiếu trực quan 1–3 font (`vivaldi_qa_showcase.html`) tích hợp khung kiểm thử đa cỡ chữ `14px → 72px` và đường kẻ giới hạn `Ascender/Descender`—nạp trực tiếp qua `@font-face` cục bộ mà **không cần cài font hay khởi động lại máy**.

---

## [v1.0.0] — 2026-12-01 (`Phiên Bản Kiến Trúc Hybrid Đầu Tiên`)

### 🚀 Tính Năng Cốt Lõi
* **Kiến Trúc Lai `COLRv1` + `CBDT`:** Giữ nguyên vẹn `3,487` vector 3D `COLRv1` gốc của Windows 11 và cấy độc lập lớp bitmap `CBDT/CBLC` thông qua tái chế slot Shared-GID.
* **Đầy Đủ 262 Cờ & Unicode 17.0 / 18.0:** Bổ sung trọn bộ **262 quốc kỳ & cờ tiểu vùng** (gồm England, Scotland, Wales, Texas), **3,136 chuỗi tổ hợp ZWJ đa người & đa tông da** render qua HarfBuzz + Skia cùng đầy đủ mã Unicode 17.0 / 18.0.
* **4 Phiên Bản Phát Hành Đa Nền Tảng:** Ra mắt `--pc-hybrid` (`13.59 MB`), Full 3D Hybrid (`40.94 MB`), Ultra HD 8-Strike (`20 → 192px` qua `make_apple_multistrike.py`) và gói giao diện `.hwt` cho Honor / Huawei MagicOS (`merge_emoji_into_honor_font_pro.py` đồng bộ `VS16` Format 14 và fallback ký tự hệ thống).
