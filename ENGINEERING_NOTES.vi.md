# 🛠️ Sổ Tay Kỹ Thuật: Phá Vỡ Giới Hạn 65,535 Glyph & Kiến Trúc Lai `COLRv1 + CBDT` (`v2.0.0`)

**🌐 Ngôn ngữ / Language / 语言 / Язык:**  
🇺🇸 [English](ENGINEERING_NOTES.md) | 🇻🇳 **Tiếng Việt** | 🇨🇳 [中文 (Chinese)](ENGINEERING_NOTES.zh.md) | 🇷🇺 [Русский (Russian)](ENGINEERING_NOTES.ru.md)

⬅️ **[Trang Chủ Dự Án (`README.vi.md`)](README.vi.md)** | 📋 **[Nhật Ký Phiên Bản (`CHANGELOG.vi.md`)](CHANGELOG.vi.md)** | 🌐 **[Trang Minh Họa 4 Ngôn Ngữ](https://github.io)**

> **Sổ Tay Kỹ Thuật Chuyên Sâu** của **`flag-emoji-for-windows-pro`** (Thế Hệ 2 trong Bộ Ba Hệ Sinh Thái Emoji Mã Nguồn Mở của `tuannvbg` cùng với [unicode-flags-for-windows](https://github.com) và [universal-emoji-forge](https://github.com)). Ghi lại toàn bộ giải pháp xử lý nhị phân trên Windows 11/10, trình duyệt nhân Chromium và gói giao diện `.hwt` không cần root cho Honor / Huawei MagicOS.

---

## 📌 Mục Lục
1. [Tái Chế Slot Shared-GID ("Cùng Một Địa Chỉ Nhà, Khác Tầng Lầu")](#1-tái-chế-slot-shared-gid-cùng-một-địa-chỉ-nhà-khác-tầng-lầu)
2. [Lọc Lớp Unicode Phẫu Thuật Chính Xác vs. Đối Chiếu `GSUB` Thô](#2-lọc-lớp-unicode-phẫu-thuật-chính-xác-vs-đối-chiếu-gsub-thô)
3. [Khóa Tỷ Lệ Quang Học Cho Các Quốc Kỳ Vuông & Cao](#3-khóa-tỷ-lệ-quang-học-cho-các-quốc-kỳ-vuông--cao)
4. [Định Hình HarfBuzz + Skia Cho 3.136 Chuỗi ZWJ Đa Tông Da](#4-định-hình-harfbuzz--skia-cho-3136-chuỗi-zwj-đa-tông-da)
5. [Ghép Thành Phần `GPOS` Windows 11 vs. MagicOS `VS16` & System Fallback](#5-ghép-thành-phần-gpos-windows-11-vs-magicos-vs16--system-fallback)
6. [Bảng Tổng Hợp Kiểm Chứng Nhị Phân & Hiệu Năng `v2.0.0`](#6-bảng-tổng-hợp-kiểm-chứng-nhị-phân--hiệu-năng-v200)
7. [Supersampling x2, Nén Thích Ứng & Bộ Nhớ Đệm Đĩa Bền Vững](#7-supersampling-x2-nén-thích-ứng--bộ-nhớ-đệm-đĩa-bền-vững)
8. [4 Quy Tắc Bắt Buộc Để Chạy `COLRv1` Thuần Vector Trên Android 13/14+ (`.hwt`)](#8-4-quy-tắc-bắt-buộc-để-chạy-colrv1-thuần-vector-trên-android-1314-hwt)
9. [Chuẩn Hóa Typographic Precision `v2.0.0` & Chống Cắt Ngọn Chromium (`PASS 100%`)](#9-chuẩn-hóa-typographic-precision-v200--chống-cắt-ngọn-chromium-pass-100)

---

## 1. Tái Chế Slot Shared-GID ("Cùng Một Địa Chỉ Nhà, Khác Tầng Lầu")

* **Cái Bẫy Trần 16-bit (`65,535` `maxp`):** Tệp `seguiemj.ttf` gốc của Windows 11 đã đăng ký sẵn **`64,883 / 65,535`** glyph vì hơn **61,000 GID** được dùng để chứa các thành phần phụ vector `COLRv1` nội bộ (mắt, lông mày, dải chuyển sắc). Nếu nối thêm glyph mới một cách thông thường sẽ chạm trần `uint16` (`65,535`) ngay lập tức.
* **Tầng Trệt (`COLRv1`) vs. Tầng Lầu (`CBDT`):** Các GID thành phần phụ nội bộ của `COLRv1` không bao giờ được gọi trực tiếp từ `cmap` hay `GSUB`. Bằng cách khóa chặt `cmap`, đầu vào/ra của `GSUB` (`tables=("GSUB",)`), các nét ghép `glyf` composite, mục gốc `BaseGlyph` của `COLR` và các bitmap `CBDT` hiện có, công cụ tái sử dụng an toàn các GID thành phần phụ `COLR` (`recycled_set`) cho tầng bitmap `CBDT`:
  * **`Win11 PureHybrid v2.0` (`--pc-hybrid`):** **`64,895 / 65,535`** `maxp` glyph (**chỉ tăng `+12 GID`** so với bản gốc), **`458`** bitmap `CBDT`, chừa trống **`65,077`** slot `CBDT` (`13.64 MB`).
  * **`Win11 + Win10 FullHybrid v2.0` (`109px`):** **`65,192 / 65,535`** `maxp` glyph (**tiết kiệm 335 GID** so với `v1.0`), **`7,079`** bitmap `CBDT`, chừa trống **`58,456`** slot `CBDT` (`41.01 MB`).

  ![Kiểm Định Ngân Sách Glyph OpenType & Typographic PASS 100% v2.0](assets/glyph_budget_proof_v2.png)

---

## 2. Lọc Lớp Unicode Phẫu Thuật Chính Xác vs. Đối Chiếu `GSUB` Thô

* **Vấn Đề:** Windows 11 định vị động hơn **1.600 chuỗi gia đình và cặp đôi** bằng **tọa độ `GPOS`** thay vì gộp thành một ligature `GSUB` đơn lẻ. Nếu đối chiếu `GSUB` thô với `NotoColorEmoji.ttf`, 1.624 chuỗi có sẵn này sẽ bị nhận nhầm là "thiếu", làm phình tệp lên tới **1.912 bitmap**.
* **Giải Pháp (`U17_U18_SEQ_TRIGGERS`):** Chỉ lọc từ `NotoColorEmoji.ttf` đúng các chuỗi chứa mã Unicode 17.0/18.0+ mới kết hợp với 262 cờ từ `Twemoji.Mozilla_cbdt.ttf`, chỉ cấy **457 bitmap mục tiêu** (`259` quốc kỳ ISO + `3` cờ tiểu vùng + `186` chuỗi ZWJ/màu da mới + `9` emoji đơn U18.0) trong **~35 giây**.

---

## 3. Khóa Tỷ Lệ Quang Học Cho Các Quốc Kỳ Vuông & Cao

* Các lá cờ hình vuông hoặc cao (**Bỉ `🇧🇪`**, **Thụy Sĩ `🇨🇭`**, **Vatican `🇻🇦`**, **Nepal `🇳🇵`**) sẽ trông cao vọt hơn hẳn các lá cờ chữ nhật `3:2` (`🇻🇳`, `🇺🇸`, `🇬🇧`) nếu co giãn theo một chiều.
* Hàm `build_resized_cbdt_glyph` giới hạn mọi lá cờ trong khung chuẩn rộng **`0.92 × ppem`** và cao **`0.70 × ppem`** (`~100×76px` ở mức `109ppem`) đồng thời căn giữa theo trục dọc so với đường baseline, giúp toàn bộ **262 lá cờ** thẳng hàng tăm tắp trên mọi dòng văn bản.

---

## 4. Định Hình HarfBuzz + Skia Cho 3.136 Chuỗi ZWJ Đa Tông Da

* Các chuỗi ZWJ đa người và đa tông da phức tạp (*Hai người nắm tay `🧑🏻‍🤝‍🧑🏼`*, *Đám mây ẩu đả `👩🏿‍😶‍🌫️‍👩🏾`*, *Tai thỏ `👩🏿‍🐰‍👩🏾`*, *Đấu vật `👩🏿‍🤼‍👩🏾`*, *Vũ công ba-lê `🧑🏻‍🩰`*) dựa vào bảng `GPOS` của Windows 11 nên sẽ bị vỡ thành từng người rời rạc trên Windows 10 hoặc Android nếu chỉ xuất `BaseGlyph` tĩnh.
* Hàm `render_native_win11_zwj_families` sinh đủ **3.136 tổ hợp**, định hình từng chuỗi qua **`uharfbuzz` (`hb.shape`)**, vẽ từng `GlyphID` đúng tọa độ lên **`skia.Surface` (`kGlyphID`)**, cắt viền trong suốt và biên dịch quy tắc `LookupType 4` (sắp xếp chuỗi dài nhất lên trước) vào `ccmp`/`liga`/`rlig` — giải quyết triệt để **[Chasmical/flag-emojis-for-windows#3](https://github.com/Chasmical/flag-emojis-for-windows/issues/3)**.

---

## 5. Ghép Thành Phần `GPOS` Windows 11 vs. MagicOS `VS16` & System Fallback

* **Windows 11 (Sắp Xếp Bảng Con `CBLC`):** Vì tái chế GID rải rác tạo ra các chỉ số glyph không liên tục, `dest_strike.indexSubTables` bắt buộc phải được sắp xếp tăng dần theo `firstGlyphIndex` để thuật toán tìm kiếm nhị phân của DirectWrite không bỏ sót mảnh ghép `GPOS` nào.
* **Honor / Huawei MagicOS (`merge_emoji_into_honor_font_pro.py`):**
  1. Đồng bộ `VS16` (`U+FE0F`) vào **`cmap` Format 14 (UVS)** và ánh xạ trực tiếp các emoji mặc định dạng văn bản (`Text-Default`) sang bitmap màu.
  2. Gỡ bỏ các mũi tên văn bản (`→`, `➔`, `➜`, `⇒`) và dấu gạch ngang (`—`, `–`, `―`) qua `FALLBACK_CHARS` để font hệ thống của Android hiển thị dấu câu sạch đẹp.
  3. Chia nhỏ các bảng con `GSUB` `LigatureSubst` thành từng gói **800 quy tắc** nhằm tránh tràn offset 16-bit trên bộ dựng chữ di động.

---

## 6. Bảng Tổng Hợp Kiểm Chứng Nhị Phân & Hiệu Năng `v2.0.0`

* **Microsoft Gốc (`seguiemj.ttf`):** `64,883 / 65,535` `maxp` glyph | `3,487` vector `COLR` | `0` bitmap `CBDT` | `65,535` slot trống (`~12.10 MB`).
* **Win11 PureHybrid `v2.0` (`--pc-hybrid`):** **`64,895 / 65,535`** `maxp` glyph (`+12 GID`) | `3,487` vector `COLR` | **`458`** bitmap `CBDT` | **`65,077`** slot trống (`~35 giây`, **`13.64 MB`**).
* **Win11 + Win10 FullHybrid `v2.0` (`109px`):** **`65,192 / 65,535`** `maxp` glyph | `3,487` vector `COLR` | **`7,079`** bitmap `CBDT` | **`58,456`** slot trống (`~3 phút`, **`41.01 MB`**).
* **Honor / Huawei `.hwt` (MagicOS):** **`18,412 / 65,535`** `maxp` glyph | `0` `COLR` (đã lược bỏ) | **`7,079`** bitmap `CBDT` | **`58,456`** slot trống (`~5 giây`, **`31.94 MB`**).

---

## 7. Supersampling x2, Nén Thích Ứng & Bộ Nhớ Đệm Đĩa Bền Vững

1. **Supersampling x2 + Viền Đệm Bóng Đổ Động:** Render vector `COLRv1` ở độ phân giải gấp đôi `2× ppem` (`218px` cho bản `109px`), mở rộng khung bao thêm `max(5, round(ppem * 0.055))` pixel rồi thu nhỏ bằng `LANCZOS` — khử răng cưa đường chéo và giữ trọn bóng đổ 3D.
2. **Nén `pngquant` Thích Ứng Độ Phức Tạp:** Tự động điều chỉnh chất lượng nén (`q ≈ 62` cho icon phẳng và `q ≈ 90` cho emoji 3D nhiều dải chuyển sắc) dựa trên mật độ màu và độ biến thiên kênh alpha.
3. **Render Đa Tiến Trình + Cache Đĩa SHA-1 (`.cbdt_cache`):** Lưu đệm cả glyph đơn lẫn toàn bộ 3.136 chuỗi ZWJ HarfBuzz qua `ProcessPoolExecutor`, rút ngắn thời gian build lại từ vài phút xuống chỉ còn vài chục giây.
4. **Tái Sử Dụng Bảng `CBDT` Có Sẵn (`load_reusable_cbdt`):** Giữ lại các bitmap đúng chuẩn `ppem` đã có sẵn trong font nền trừ khi truyền cờ `--force-rerender`.

---

## 8. 4 Quy Tắc Bắt Buộc Để Chạy `COLRv1` Thuần Vector Trên Android 13/14+ (`.hwt`)

1. **Không Để Bảng `CBDT/CBLC` Che Khuất:** Bộ dựng hình `Minikin` của Android ưu tiên theo thứ tự `CBDT > sbix > COLR`; bắt buộc phải xóa sạch cả `CBDT` lẫn `CBLC` thì `COLRv1` mới được kích hoạt.
2. **Chuyển Đổi `COLRv1` Biến Thiên Sang Tĩnh:** Chuyển các nút `PaintVar*` / `VarColorLine` của Windows 11 sang `Paint*` tĩnh và gỡ bỏ `VarIndexMap` / `ItemVariationStore` để `Skia` trên Android chấp nhận font không có bảng trục `fvar`.
3. **Bảo Toàn Nguyên Vẹn `GSUB` / `GPOS` / `GDEF` (`Native-First`):** Lấy chính font emoji làm nền và chỉ chép siêu dữ liệu `name` + `OS/2` từ `template.hwt` để giữ nguyên `MarkGlyphSetsDef`, tránh lỗi chấm đen (`..`) cạnh chuỗi `ZWJ`/`VS16`.
4. **Chuẩn Hóa Độ Rộng Dấu Cách (`0.25 * UPM`):** Đặt lại độ rộng tiến của `U+0020`/`U+00A0` và loại bỏ ký tự Latin `< U+2000` để chữ giao diện hệ thống rơi về font Roboto mượt mà.

---

## 9. Chuẩn Hóa Typographic Precision `v2.0.0` & Chống Cắt Ngọn Chromium (`PASS 100%`)

1. **Chuẩn Hóa `hmtx` Cho Shared-GID (`advanceWidth = 2812`, `lsb = 0`):** Ép toàn bộ GID thành phần phụ `COLR` được tái chế (`457` bitmap) và các GID cờ/chuỗi mới về đúng độ rộng tiến của `U+1F600` (`😀`), loại bỏ hoàn toàn lỗi dính chữ (`A🇻🇳B`) trên Vivaldi, Chrome và Edge.
2. **Khóa Cứng Thông Số Toàn Cục (`head` / `hhea` / `OS/2` + `reorderTables=False`):** Sao chép nguyên vẹn cả 11 thông số khung bao và chiều cao dòng từ `seguiemj.ttf` gốc của Microsoft.
3. **Khóa Trần `BearingY` Chống Cắt Ngọn:** Giới hạn `horiBearingY <= round(ppem * (sTypoAscender / UPEM)) + 1`, đạt **0 bitmap bị cắt ngọn** ở mọi cỡ chữ (`14px → 72px`) và đạt chứng nhận **PASS 100%** trên cả `audit_typographic_metrics.py` lẫn `build_vivaldi_qa.py`.

*Quay lại **[Trang Chủ Dự Án (`README.vi.md`)](README.vi.md)** hoặc xem **[Nhật Ký Phiên Bản (`CHANGELOG.vi.md`)](CHANGELOG.vi.md)**.*
