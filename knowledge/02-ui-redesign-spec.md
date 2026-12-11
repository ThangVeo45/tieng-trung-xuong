# ĐẶC TẢ KIẾN TRÚC & THIẾT KẾ GIAO DIỆN V4 (UI/UX REDESIGN SPECIFICATION)

- **Dự án:** Web Học Tiếng Trung Công Xưởng (`hoctiengtrung/web`)
- **Phiên bản kiến trúc:** `v4.0` (`CACHE_NAME = "tieng-trung-xuong-v4"`)
- **Định hướng thẩm mỹ:** *Quiet Industrial Precision* — Tối giản, Sang trọng, Chiều sâu nền tối dịu mắt, Trục thị giác 1 giây, Không khung lồng khung, 100% Offline-First & 100% Tiếng Việt thuần túy.
- **Phạm vi file được phép sửa/tạo bởi Frontend Engineer:**
  - `web/index.html` (Viết lại cấu trúc HTML5 tinh gọn, liên kết CSS/JS nội bộ)
  - `web/styles.css` (Tạo mới — Design Tokens CSS Variables + Layout + Components thuần)
  - `web/app.js` (Tạo mới — Toàn bộ logic ứng dụng + Bộ icon SVG inline tối giản)
  - `web/sw.js` (Cập nhật lên cache `tieng-trung-xuong-v4` với danh sách tài nguyên mới)
  - `web/manifest.json` (Đồng bộ `theme_color` và `background_color` sang `#090d16`)
- **Lằn ranh đỏ dữ liệu:** **TUYỆT ĐỐI KHÔNG** chỉnh sửa `web/data/sentences.json` và `web/data/factory_data.js`.

---

## 1. HỢP ĐỒNG KỸ THUẬT BẤT BIẾN (100% BACKWARD COMPATIBILITY CONTRACT)

Mọi người dùng cũ đang lưu tiến độ học và điểm phản xạ trên trình duyệt / PWA điện thoại phải giữ nguyên 100% dữ liệu sau khi nâng cấp lên giao diện mới.

### 1.1. Hợp đồng `localStorage` (Cấm đổi tên Key hoặc cấu trúc Value)

| Tên Key chính xác | Kiểu lưu trữ | Định dạng & Quy tắc đọc/ghi |
| :--- | :--- | :--- |
| `"HT_FACTORY_PROGRESS_STATUS"` | Chuỗi JSON (`JSON.stringify`) | Object ánh xạ `itemId -> trạng thái`: `{ "cmd-01": "review", "cmd-02": "mastered" }`. Chỉ nhận 2 giá trị chuỗi `"review"` (`★ Cần ôn`) hoặc `"mastered"` (`✓ Đã thuộc`). Khi người dùng bấm lại nút đang active để bỏ chọn, xóa key đó khỏi object (`delete cardStatusMap[itemId]`) rồi lưu lại. |
| `"HT_REFLEX_EXP"` | Chuỗi số nguyên (`String(number)`) | Ví dụ: `"150"`. Đọc bằng `parseInt(localStorage.getItem("HT_REFLEX_EXP"), 10) || 0`. Cộng `+10` mỗi lần trả lời đúng trong chế độ Luyện phản xạ, ghi lại bằng `reflexExp.toString()`. |

### 1.2. Hợp đồng Nạp Dữ liệu & Cấu trúc `window.FACTORY_DATA` (744 mục)

1. **Cơ chế nạp kép (Dual-Load Offline & HTTP):**
   - Trong `index.html`, luôn nhúng `<script src="data/factory_data.js"></script>` **trước** `<script src="app.js"></script>` để khởi tạo sẵn `window.FACTORY_DATA` (đảm bảo chạy 1 chạm qua `start.bat` ở giao thức `file://` không bị lỗi CORS).
   - Khi `DOMContentLoaded`, nếu `window.location.protocol.startsWith("http")`, gọi `fetch("data/sentences.json")`; nếu `res.ok` và `data?.items?.length > 0` thì gán `window.FACTORY_DATA = data`, nếu lỗi mạng thì dùng luôn `window.FACTORY_DATA` từ `factory_data.js`.

2. **Schema thực tế của `FACTORY_DATA` (Version 6.0 — 744 mục, 13 danh mục gốc):**
   - `FACTORY_DATA.categories`: Gồm `all` + 12 phân xưởng chuyên ngành:
     `all`, `commands`, `vocab_core`, `interview`, `smt_prod`, `maintenance`, `qc_qa`, `ehs_5s`, `warehouse`, `abbreviations`, `departments`, `salary_hr`, `tools_molds`.
   - **2 bộ lọc tiến độ ảo (Virtual Filters) trên UI:**
     - `filter_review` — Lọc các mục có `cardStatusMap[item.id] === "review"` (`★ Cần ôn`).
     - `filter_mastered` — Lọc các mục có `cardStatusMap[item.id] === "mastered"` (`✓ Đã thuộc`).
     - *Lưu ý sửa lỗi tồn đọng bản cũ:* Trong `startReflexSession()` của bản cũ từng kiểm tra nhầm `"review"` / `"mastered"` thay vì `"filter_review"` / `"filter_mastered"`. Bản mới **bắt buộc** kiểm tra khớp `"filter_review"` và `"filter_mastered"` ở cả lưới thẻ, Luyện phản xạ và Rảnh tay để khi người dùng lọc `★ Cần ôn` rồi bấm `Phản xạ` hoặc `Rảnh tay`, hệ thống chỉ chạy đúng tập thẻ cần ôn đó (fallback về toàn bộ 744 câu nếu tập lọc đang rỗng).
   - `FACTORY_DATA.items[i]` (744 phần tử):
     ```ts
     interface FactoryItem {
       id: string;              // VD: "cmd-01" (Dùng làm key lưu tiến độ & id DOM `card-${item.id}`)
       lesson: string;          // VD: "Bài 01"
       category: string;        // Khớp id của categories (VD: "commands", "smt_prod"...)
       role?: string;           // VD: "Tổ trưởng / Quản đốc" (Fallback: "Nhà xưởng")
       hanzi: string;           // Câu / từ Chữ Hán giản thể
       pinyin: string;          // Phiên âm Pinyin chuẩn có dấu thanh điệu
       meaning: string;         // Nghĩa tiếng Việt (Fallback an toàn: `item.meaning || item.vietnamese || ""`)
       vietnamese?: string;     // Trường song song đồng nghĩa với meaning
       situation?: string;      // Ngữ cảnh sử dụng tại xưởng (Fallback: `item.situation || item.context || ""`)
       context?: string;        // Trường song song đồng nghĩa với situation
       badge?: string;          // Nhãn tình huống ngắn (VD: "Họp giao ban")
       keywords?: Array<{       // Có mặt ở 320/744 mục
         word: string;          // Từ khóa chữ Hán xuất hiện trong câu
         pinyin: string;        // Pinyin của từ khóa
         meaning: string;       // Nghĩa tiếng Việt của từ khóa
       }>;
     }
     ```

### 1.3. Danh sách Tính năng & Tương tác Bắt buộc Bảo toàn 100%

1. **Thẻ học thông minh (Study Cards):**
   - Phát âm tiếng Trung chuẩn qua Web Speech API ở `1.0x` (hoặc tốc độ chung trên thanh công cụ Desktop: `1.0x` / `0.75x`) và nút nghe chậm `0.7x` riêng trên từng thẻ. Highlight nhẹ thẻ đang phát (`is-playing`).
   - Chạm từ khóa hiện giải nghĩa ngay tại chỗ (inline), hỗ trợ cả chạm vào từ gạch chân trong câu Chữ Hán lẫn chạm chip từ khóa dưới thẻ; chạm ra ngoài hoặc chạm lại để đóng.
   - Chế độ chủ động ghi nhớ: Ẩn/Hiện `Pinyin` và Ẩn/Hiện `Nghĩa Việt` toàn cục; khi đang ẩn (làm mờ `blur`), chạm trực tiếp vào dòng Pinyin hoặc dòng Nghĩa trên một thẻ sẽ mở nét riêng dòng đó (`revealed`).
   - Đánh dấu `★ Cần ôn` (`review`) và `✓ Đã thuộc` (`mastered`) ngay trên thẻ, cập nhật tức thì số đếm ở thanh danh mục & Bottom Sheet mà **không làm cuộn giật màn hình** hay mất trạng thái mở từ khóa/hé mở chữ của các thẻ khác.
   - Tìm kiếm tức thì (hỗ trợ tìm theo Chữ Hán, Pinyin có dấu **và Pinyin không dấu**, nghĩa tiếng Việt, chữ viết tắt `SOP, SMT, IQC, NG, 5S...`, bài học, nhãn tình huống, từ khóa) kèm nút xóa nhanh `✕`.
2. **Luyện Phản Xạ Việt – Trung (Zen Card):**
   - Chấm điểm linh hoạt (`isReflexMatch`): Chấp nhận gõ Chữ Hán hoặc Pinyin (có dấu hoặc không dấu thanh điệu, quy đổi `ü/Ü -> u`), tự bỏ qua dấu câu/khoảng trắng/hoa thường, chấp nhận khớp từ khóa trọng tâm (`item.keywords`).
   - Tính **Điểm** (`+10 Điểm` mỗi câu đúng, lưu `HT_REFLEX_EXP`) và **Chuỗi đúng** (`Chuỗi đúng x2`, `x3`... khi đúng liên tiếp từ 2 câu trở lên; trả lời sai đưa chuỗi về `0`).
   - **Gợi ý 2 bước**: Bấm lần 1 hiện Từ khóa chuyên ngành + 2–3 chữ Hán/Pinyin đầu câu; Bấm lần 2 hiện Đáp án đầy đủ; Bấm lần 3 ẩn hộp gợi ý.
   - Cài đặt âm thanh TTS: Chọn giọng đọc tiếng Trung (`Giọng Trung chuẩn (Mặc định)` nếu máy chỉ có 1 giọng hoặc chưa quét xong), thanh trượt tốc độ `0.5x – 1.5x`, nút `Nghe phát âm`.
   - Phím `Enter`: Khi đang làm bài -> Kiểm tra đáp án (nếu ô trống thì rung/nháy viền nhắc nhập); Khi đã trả lời đúng -> Nhấn `Enter` chuyển ngay sang câu tiếp theo. Khi trả lời sai -> Hiện đối chiếu rõ ràng (`Bạn đã nhập` vs `Đáp án chuẩn`) kèm nút `Thử lại` và `Câu tiếp theo`.
   - Điều hướng: `Lùi lại` (về câu trước, khóa mờ ở câu đầu tiên), nút đóng `✕` / `Quay lại danh sách bài học` và màn hình tổng kết khi hoàn thành hết bộ câu hỏi (`Luyện lại vòng mới` / `Về danh sách bài học`).
3. **Rảnh tay luyện tai (Hands-Free Audio Loop):**
   - Phát tự động tuần tự qua danh sách thẻ đang hiển thị (theo bộ lọc/tìm kiếm hiện tại; nếu rỗng mới lấy toàn bộ 744 thẻ).
   - Chuyển đổi 2 chế độ đọc: `Chỉ tiếng Trung (nghỉ 2s)` và `Song ngữ Trung - Việt` (đọc chữ Hán `zh-CN` -> nghỉ `1.2s` -> đọc nghĩa Việt `vi-VN` -> nghỉ `2.0s`).
   - Chọn số lần lặp mỗi câu: `1x`, `2x`, `3x`.
   - Điều khiển: `Câu trước`, `Tạm dừng` / `Tiếp tục`, `Câu tiếp theo`, `Đóng` (dừng hẳn TTS và ẩn thanh phát).
4. **Chuẩn Mobile-First (`< 768px`) & PWA Offline Nhà Xưởng:**
   - Thanh điều hướng đáy (Bottom Nav) cố định 5 nút thao tác ngón cái: `Danh mục` (kèm chấm tròn báo hiệu khi đang lọc khác `Tất cả`), `Phản xạ`, `Rảnh tay`, `Pinyin`, `Nghĩa Việt`.
   - Bottom Sheet chọn danh mục trượt mượt từ đáy lên (`max-height: 78vh`), có lớp nền mờ đóng khi chạm ngoài, chia 2 nhóm cuộn dọc: **Mục tiêu học tập** (`Tất cả bài học`, `★ Thẻ cần ôn lại`, `✓ Thẻ đã thuộc lòng`) và **12 Phân xưởng & Nghiệp vụ**.
   - Vùng chạm tối thiểu `44x44px` cho mọi nút tương tác.
   - Mọi ô `<input>` có `font-size: 16px` trở lên chống iOS Safari tự phóng to giao diện.
   - Tự động cuộn thông minh theo `focus` và `window.visualViewport` (`resize`) khi mở bàn phím ảo trong màn hình Luyện phản xạ để câu hỏi tiếng Việt và ô nhập luôn hiển thị rõ.
   - Mở khóa âm thanh Web Speech API trên iOS/Android ngay ở sự kiện `touchstart` / `click` đầu tiên (`unlockMobileTTS`) kèm `speechSynthesis.resume()` và `cancel()` chống kẹt hàng đợi âm thanh.
   - Hỗ trợ nút cài đặt PWA (`beforeinstallprompt` trên Android/Desktop + hộp hướng dẫn Tiếng Việt rõ ràng cho iOS Safari).
5. **100% Tiếng Việt Thuần Túy (Zero English UI Labels):**
   - Tuyệt đối không để lọt từ tiếng Anh trên nhãn giao diện:
     - Đổi nhãn cũ `Cài App` ➔ **`Cài về máy`** (hoặc `Cài ứng dụng`).
     - Dùng đúng: `Điểm` (không dùng `EXP`/`Score`), `Chuỗi đúng x2` (không dùng `Combo`/`Streak`), `Mặc định` (không dùng `Default`), `Tạm dừng` / `Tiếp tục`, `Lặp: 1x 2x 3x`, `Danh mục`, `Phản xạ`, `Rảnh tay`, `Pinyin`, `Nghĩa Việt`.

---

## 2. KIẾN TRÚC FILE TĨNH SẠCH 100% OFFLINE (ZERO CDN BLOAT)

### 2.1. Lý do loại bỏ CDN runtime
Bản cũ tải `https://cdn.tailwindcss.com` (~400KB JS biên dịch CSS lúc chạy) và `https://unpkg.com/lucide@latest` từ Internet. Khi công nhân/kỹ sư mở PWA trong phân xưởng sóng yếu hoặc mất mạng:
- Nếu cache chưa kịp lưu opaque script CDN, toàn bộ giao diện vỡ trắng không có CSS và mất sạch icon.
- Kể cả khi có mạng, `cdn.tailwindcss.com` gây nháy giao diện (FOUC) và `lucide.createIcons()` phải quét lại hàng nghìn thẻ DOM mỗi lần lọc hoặc bấm nút, gây khựng trên điện thoại tầm trung.

### 2.2. Cấu trúc thư mục `web/` chuẩn V4

```text
web/
├── index.html            # HTML5 ngữ nghĩa, sạch, không inline CSS/JS dài, < 220 dòng
├── styles.css            # Hệ thống Design Tokens + Layout + Components thuần, 0 dependency
├── app.js                # State, Icon SVG inline map, Render tối ưu DOM, TTS, Phản xạ, Rảnh tay
├── manifest.json         # PWA Manifest (theme_color & background_color: #090d16)
├── sw.js                 # Service Worker (CACHE_NAME = "tieng-trung-xuong-v4")
├── assets/               # Giữ nguyên bộ icon PNG (favicon, apple-touch-icon, icon-192, icon-512)
└── data/
    ├── factory_data.js   # GIỮ NGUYÊN 100% (744 mục fallback offline/file://)
    └── sentences.json    # GIỮ NGUYÊN 100% (744 mục chuẩn HTTP/PWA)
```

### 2.3. Chiến lược Font chữ Không Chặn Render (Offline-Safe Typography)
- Khai báo font hệ thống chất lượng cao làm nền tảng tức thì (0ms, không bao giờ vỡ dấu tiếng Việt hay ô vuông chữ Hán khi mất mạng):
  - `--font-sans: 'Plus Jakarta Sans', 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, sans-serif;`
  - `--font-hanzi: 'Noto Sans SC', 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', sans-serif;`
- Trong `index.html`, nạp Google Fonts (`Plus Jakarta Sans` & `Noto Sans SC`) theo chuẩn ** bất đồng bộ không chặn hiển thị** (`media="print" onload="this.media='all'"`), để khi có mạng font tải mượt ngầm, còn khi trong xưởng mất mạng hoàn toàn thì trang vẫn mở lên trong `< 50ms` mà không chờ timeout mạng!

### 2.4. Bộ Icon SVG Inline Tối Giản trong `app.js`
Tạo hàm nhẹ `icon(name, className = "ic")` trả về chuỗi `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round" class="..."><path .../></svg>` cho đúng **18 icon** thực dùng trong ứng dụng:
`search`, `x`, `download`, `gauge`, `eye`, `eye-off`, `headphones`, `zap`, `layers`, `chevron-down`, `chevron-left`, `star`, `check`, `check-circle`, `alert-circle`, `volume-2`, `lightbulb`, `arrow-left`, `arrow-right`, `rotate-ccw`, `skip-back`, `skip-forward`, `play`, `pause`, `sliders` (cài đặt giọng/tốc độ), `award`, `pin`, `factory`, (và các icon danh mục: `grid`, `megaphone`, `book-open`, `user-check`, `cpu`, `wrench`, `shield-alert`, `package`, `file-text`, `users`, `banknote`).
- Toàn bộ map SVG chỉ chiếm ~3KB text, render tức thì cùng chuỗi HTML mà không cần gọi hàm quét DOM sau render.

### 2.5. Cập nhật `web/sw.js` lên `tieng-trung-xuong-v4`
- Đổi `CACHE_NAME = "tieng-trung-xuong-v4"`.
- Danh sách `STATIC_ASSETS` bắt buộc:
  ```js
  const STATIC_ASSETS = [
    "./",
    "./index.html",
    "./styles.css",
    "./app.js",
    "./manifest.json",
    "./data/factory_data.js",
    "./data/sentences.json",
    "./assets/icon-192.png",
    "./assets/icon-512.png",
    "./assets/apple-touch-icon.png",
    "./assets/favicon.png"
  ];
  ```
- Chuẩn hóa đường dẫn cache khi offline navigate về `./index.html`, tự xóa cache `v1/v2/v3` cũ trong sự kiện `activate`.

---

## 3. HỆ THỐNG DESIGN TOKENS & TRIẾT LÝ THỊ GIÁC

### 3.1. Giải phẫu lỗi thị giác cũ & Giải pháp "Zero Nested Boxes"
- **Căn bệnh của giao diện cũ:** Mỗi thẻ học chứa **6 lớp hộp có viền** lồng nhau (khung thẻ ➔ 2 hộp badge có viền ➔ 2 hộp nút vuông có viền ➔ hộp đen viền xám nhốt câu nghĩa tiếng Việt ➔ vạch kẻ ngang ➔ 2 hộp nút nghe có viền). Khi nhìn 6 thẻ cùng lúc, màn hình biến thành ma trận đường kẻ gây mỏi mắt.
- **Nguyên tắc thiết kế mới:**
  1. **Một thẻ = Một mặt phẳng duy nhất (`#111827`)** nổi nhẹ trên nền canvas sâu (`#090d16`).
  2. **Cấm đóng hộp lồng hộp** bên trong thẻ cho Nghĩa tiếng Việt, Pinyin hay Ngữ cảnh. Dùng **cỡ chữ, độ đậm, sắc độ màu và khoảng thở dọc** để dẫn mắt tự nhiên trong 1 giây.
  3. **Viền siêu mảnh tinh tế (`rgba(255, 255, 255, 0.06)`)**: Chỉ xuất hiện ở ranh giới bề mặt chính (Thẻ, Thanh điều hướng, Ô tìm kiếm, Zen Card, Floating Bar).

### 3.2. Bảng màu Dark Mode Chiều sâu (`web/styles.css` `:root`)

```css
:root {
  /* 1. Phân lớp bề mặt (Layered Dark Surfaces) */
  --bg-canvas:        #090d16; /* Nền trang sâu dịu mắt, giảm chói ban đêm/trong xưởng */
  --bg-header:        rgba(9, 13, 22, 0.84); /* Header kính mờ đồng điệu nền canvas */
  --bg-card:          #111827; /* Bề mặt thẻ cấp 1 */
  --bg-card-hover:    #141d2f; /* Bề mặt thẻ khi di chuột */
  --bg-elevated:      #172033; /* Bề mặt nổi cấp 2: Bottom Sheet, Floating Dock, Popover, Chip active */
  --bg-input:         #0c1220; /* Nền ô nhập liệu chìm nhẹ tinh tế */
  --bg-subtle:        rgba(255, 255, 255, 0.035); /* Nền chip từ khóa & nút phụ phẳng */

  /* 2. Đường viền tinh tế (Hairline Borders) */
  --border-subtle:    rgba(255, 255, 255, 0.06);
  --border-strong:    rgba(255, 255, 255, 0.12);
  --border-focus:     rgba(56, 189, 248, 0.55);

  /* 3. Phân cấp chữ (Typography Contrast Hierarchy) */
  --text-primary:     #f8fafc; /* Chữ Hán & Tiêu đề chính (Tương phản cao nhất) */
  --text-pinyin:      #38bdf8; /* Pinyin xanh sương thanh thoát, dễ đọc dấu thanh điệu */
  --text-secondary:   #cbd5e1; /* Nghĩa tiếng Việt rõ ràng, êm mắt */
  --text-muted:       #64748b; /* Dòng meta (Bài, Vai trò, Ngữ cảnh xưởng) */

  /* 4. Màu nhấn ngữ nghĩa (Restrained Semantic Accents) */
  --accent-sky:       #38bdf8; /* Nghe phát âm, lọc danh mục đang chọn */
  --accent-sky-soft:  rgba(56, 189, 248, 0.12);
  --accent-amber:     #f59e0b; /* Phản xạ, Cần ôn (★), Điểm thưởng, Nhãn nghiệp vụ */
  --accent-amber-soft:rgba(245, 158, 11, 0.12);
  --accent-emerald:   #10b981; /* Rảnh tay đang phát, Đã thuộc (✓), Đáp án đúng */
  --accent-emerald-soft: rgba(16, 185, 129, 0.13);
  --accent-rose:      #f43f5e; /* Báo sai khi luyện phản xạ */
  --accent-rose-soft: rgba(244, 63, 94, 0.12);

  /* 5. Kích thước, Bo góc & Chuyển động */
  --container-max:    1160px;
  --radius-card:      16px;
  --radius-control:   12px;
  --radius-pill:      9999px;
  --shadow-elevated:  0 16px 40px -8px rgba(0, 0, 0, 0.55);
  --ease-out:         cubic-bezier(0.22, 1, 0.36, 1);
}
```

### 3.3. Thang Typography & Trục Thị Giác 1 Giây trên Thẻ Học

| Thành phần trên Thẻ | Font Family | Kích thước (Mobile / Desktop) | Độ đậm & Giãn dòng | Màu sắc & Xử lý đặc biệt |
| :--- | :--- | :--- | :--- | :--- |
| **1. Dòng Meta đỉnh thẻ** (`Bài 01 · Họp giao ban · Tổ trưởng`) | `--font-sans` | `12px` / `12.5px` | `500`, `line-height: 1.4` | Không đóng hộp! `Bài 01` và `Tổ trưởng` màu `--text-muted`; riêng nhãn chủ đề (`Họp giao ban`) màu `#fbbf24` nổi nhẹ tự nhiên. |
| **2. Chữ Hán (Tâm điểm)** | `--font-hanzi` | `26px` / `28px` | `700`, `line-height: 1.38`, `letter-spacing: 0.015em` | `--text-primary` (`#f8fafc`). Từ khóa trong câu chỉ gạch chân chấm mảnh `1.5px dotted rgba(245, 158, 11, 0.55)`, chạm mở giải nghĩa mượt. |
| **3. Pinyin** | `--font-sans` *(Không dùng monospace!)* | `15px` / `15.5px` | `500`, `line-height: 1.45` | `--text-pinyin` (`#38bdf8`). Dùng `Plus Jakarta Sans` giúp dấu thanh điệu (`ǎ, à, ē, ǔ`) tròn trịa, chuẩn xác hơn hẳn font monospace cũ. |
| **4. Nghĩa tiếng Việt** | `--font-sans` | `15.5px` / `16px` | `500`, `line-height: 1.5` | `--text-secondary` (`#cbd5e1`). Đặt thoáng tự do, **không nền hộp, không viền khung**. |
| **5. Ngữ cảnh nhà xưởng** (`situation`) | `--font-sans` | `12.5px` / `13px` | `400`, `line-height: 1.45` | `--text-muted` (`#64748b`), hiển thị thanh lịch dạng dòng chú thích nhẹ phía dưới nghĩa Việt. |
| **6. Dải Chip Từ khóa & Giải nghĩa Inline** | `--font-sans` | `12.5px` | `500` | Chỉ xuất hiện khi `item.keywords?.length > 0`. Mỗi từ khóa là 1 pill nhẹ (`background: var(--bg-subtle)`, không viền thô, cao tối thiểu `32px` với vùng đệm chạm thoải mái). Khi bấm vào từ khóa (trên câu Hán hoặc chip), trượt mở 1 dòng giải nghĩa tinh gọn ngay bên dưới: **`早会`** `[zǎohuì]` — *Họp giao ban đầu ca* (không dùng floating tooltip `nowrap` dễ bị cắt mất chữ ở mép màn hình điện thoại 390px!). |

---

## 4. BỐ CỤC CHI TIẾT DESKTOP (`1280px`) & MOBILE (`390px`)

### 4.1. Desktop Layout (`>= 768px`, chuẩn rộng `max-width: 1160px`)

```text
+----------------------------------------------------------------------------------+
| [工] Tiếng Trung Công Xưởng   [Tìm chữ Hán, Pinyin, nghĩa Việt...]               |
|                               [1.0x] [Ẩn Pinyin] [Ẩn Nghĩa] [Rảnh tay] [⚡Phản xạ]|
+----------------------------------------------------------------------------------+
| [Tất cả 744] [★ Cần ôn 0] [✓ Đã thuộc 0] | [402 Khẩu lệnh] [682 Từ ghép] ... >  |
|                                                                Hiển thị 744 mục  |
+----------------------------------------------------------------------------------+
|  +------------------------------------+  +------------------------------------+  |
|  | Bài 01 · Họp giao ban · Tổ trưởng ★ ✓|  | Bài 01 · Điểm danh · Tổ trưởng   ★ ✓|  |
|  |                                    |  |                                    |  |
|  | 大家都到了吗？准备开早会了。         |  | 今天夜班有谁请假吗？                 |  |
|  | Dàjiā dōu dào le ma? Zhǔnbèi...    |  | Jīntiān yèbān yǒu shéi qǐngjià ma? |  |
|  |                                    |  |                                    |  |
|  | Mọi người đã đến đủ chưa? Chuẩn    |  | Ca đêm hôm nay có ai xin nghỉ      |  |
|  | bị họp giao ban đầu giờ nhé.       |  | phép không?                        |  |
|  |                                    |  |                                    |  |
|  | Đầu ca làm việc, tổ trưởng tập...  |  | Kiểm tra quân số chuyền trước...   |  |
|  | [早会] [准备]               0.7x [🔊 Nghe] |  | [夜班] [请假]               0.7x [🔊 Nghe] |  |
|  +------------------------------------+  +------------------------------------+  |
+----------------------------------------------------------------------------------+
```

- **Header 1 tầng tinh gọn (Sticky Top):**
  - Trái: Logo vuông bo góc `34x34px` chữ `工` sắc cam hổ phách trầm + tên **Tiếng Trung Công Xưởng** (lược bỏ dòng phụ rườm rà trên thanh đỉnh để nhường không gian thở; thông tin giáo trình đặt gọn ở chân trang).
  - Giữa: Ô tìm kiếm tích hợp ngay trên thanh đỉnh (Desktop) hoặc ngay hàng công cụ gọn, bo góc `12px`, nền `--bg-input`, viền mảnh `--border-subtle`.
  - Phải: Cụm nút điều khiển đồng nhất chiều cao `38px`:
    - `1.0x` (Đổi tốc độ đọc mặc định `1.0x` <-> `0.75x`)
    - `Ẩn Pinyin` / `Ẩn Nghĩa` (Nút pill phẳng, sáng màu xanh/vàng dịu khi đang bật chế độ ẩn)
    - `Rảnh tay` (Chấm xanh lục khi đang phát)
    - `⚡ Luyện phản xạ` (Nút nhấn điểm nhấn hổ phách tinh tế)
    - `Cài về máy` (Chỉ hiển thị gọn dạng icon+nhãn nhẹ hoặc ẩn tự động nếu đang chạy ở chế độ `display-mode: standalone` đã cài rồi!).
- **Dải lọc Danh mục Desktop:**
  - Nằm ngay dưới Header, cuộn ngang mượt mà: 3 chip Ghim đầu tiên (`Tất cả`, `★ Cần ôn`, `✓ Đã thuộc`) ngăn cách bằng một vạch dọc mảnh `1px` với 12 chip phân xưởng. Kèm dòng đếm nhỏ gọn `744 mục` bên phải.
- **Lưới Thẻ 2 Cột Thoáng Đãng (`grid-template-columns: repeat(2, minmax(0, 1fr))`, `gap: 20px`):**
  - Thay thế lưới 3 cột chật chội cũ bằng **lưới 2 cột** trong khung `1160px` (`padding: 24px`). Mỗi thẻ rộng `~546px`, giúp câu Chữ Hán 12–18 chữ nằm trọn trên **1 dòng duy nhất**, tạo cảm giác sang trọng, tĩnh tại và cực nhanh khi quét mắt học.

### 4.2. Mobile Layout (`< 768px`, chuẩn `390px`, thao tác 1 tay ngón cái)

```text
+---------------------------------------+
| [工] Tiếng Trung Công Xưởng [Cài về máy]|
| [🔍 Tìm chữ Hán, Pinyin, nghĩa...  ✕] |
| 744 mục            [Danh mục: Tất cả v]|
+---------------------------------------+
| +-----------------------------------+ |
| | Bài 01 · Họp giao ban          ★ ✓| |
| |                                   | |
| | 大家都到了吗？准备开早会了。        | |
| | Dàjiā dōu dào le ma? Zhǔnbèi...   | |
| |                                   | |
| | Mọi người đã đến đủ chưa? Chuẩn   | |
| | bị họp giao ban đầu giờ nhé.      | |
| |                                   | |
| | Tổ trưởng · Đầu ca làm việc...    | |
| | [早会] [准备]          [0.7x] [🔊 Nghe] | |
| +-----------------------------------+ |
+---------------------------------------+
|  [Floating Rảnh Tay - khi bật]        |
+---------------------------------------+
| Danh mục | Phản xạ | Rảnh tay | Pinyin | Nghĩa Việt |
+---------------------------------------+
```

- **Header Mobile tối giản:**
  - Hàng 1: Logo `工` + Tên **Tiếng Trung Công Xưởng** + Nút nhỏ `Cài về máy` (tự ẩn khi đã mở từ màn hình chính PWA `standalone`).
  - Hàng 2: Ô tìm kiếm full-width cao `44px`, `font-size: 16px` (chống zoom Safari iOS), nút `✕` rộng `44x44px` khi có chữ.
  - Hàng 3 (Dòng trạng thái mảnh): Bên trái `744 mục`, bên phải là Chip mở Bottom Sheet danh mục (`Tất cả ▾`, hoặc nổi sắc vàng dịu `★ Cần ôn ▾` / `Sản xuất & SMT ▾` khi đang lọc). Ẩn hoàn toàn dải tab cuộn ngang và các nút trùng lặp với Bottom Nav.
- **Thẻ học 1 cột thoáng (`padding: 18px`, `gap: 14px`):**
  - Hai nút `★` và `✓` ở góc phải trên đạt chuẩn vùng chạm `44x44px` (hiển thị icon thanh mảnh `18px` ở tâm, không vẽ khung hộp dày cộp; chỉ tô nền tròn dịu `36x36px` bên trong vùng chạm `44x44px` khi active).
  - Chân thẻ bên phải gồm nút `0.7x` (`min-width: 48px; min-height: 44px`) và nút chính `🔊 Nghe` (`min-height: 44px; padding: 0 16px`).
- **Thanh Điều Hướng Đáy (Mobile Bottom Nav — 5 nút chuẩn `>= 44x44px`):**
  - Cố định đáy màn hình (`position: fixed; bottom: 0; left: 0; right: 0; z-index: 40`), nền `rgba(13, 19, 31, 0.92)` + `backdrop-filter: blur(16px)`, viền trên `1px solid var(--border-subtle)`, đệm đáy an toàn `padding-bottom: env(safe-area-inset-bottom, 8px)`.
  - 5 cột bằng nhau (`grid-template-columns: repeat(5, 1fr)`), mỗi nút cao tối thiểu `52px`:
    1. `Danh mục` (Icon `layers`, có chấm tròn cam `6px` khi `currentCategory !== 'all'`)
    2. `Phản xạ` (Icon `zap`, tô điểm sắc cam khi đang mở chế độ phản xạ)
    3. `Rảnh tay` (Icon `headphones`, chuyển sắc xanh lục + nhãn `Đang phát` khi bật)
    4. `Pinyin` (Icon `eye` / `eye-off`, sáng sắc xanh khi đang bật ẩn Pinyin)
    5. `Nghĩa Việt` (Icon `eye` / `eye-off`, sáng sắc vàng khi đang bật ẩn Nghĩa)

### 4.3. Màn hình Luyện Phản Xạ Việt – Trung (Zen Card Tập Trung)

- **Khi bật chế độ Luyện Phản Xạ (`isReflexActive === true`):**
  - **Ẩn tạm lưới thẻ `#cardsGrid` bên dưới** (thay vì đẩy lưới 744 thẻ xuống dưới như bản cũ gây trang dài lê thê và lộ đáp án ngay bên dưới thẻ tập!). Khi bấm `✕` hoặc `Quay lại danh sách bài học` (hoặc bấm lại nút `Phản xạ` ở Bottom Nav), đóng Zen Card và hiện lại lưới thẻ ngay vị trí cũ.
- **Thiết kế Zen Card (`max-width: 680px`, căn giữa, nền `--bg-card`, bo góc `20px`, viền mảnh):**
  1. **Thanh đỉnh Zen Card (1 dòng thoáng):**
     - Trái: Nhãn danh mục đang luyện (`Tất cả bài học` / tên phân xưởng) + Tiến độ `Câu 1 / 41`.
     - Phải: Huy hiệu **`0 Điểm`** + Huy hiệu **`🔥 Chuỗi đúng x2`** (chỉ hiện khi `>= 2`) + Nút **`⚙ Giọng đọc`** (icon `sliders` mở thanh cài đặt Giọng & Tốc độ dạng ngăn xếp gọn/popover ngay bên dưới, không bày bừa slider và select ra mặt thẻ chính!) + Nút đóng `✕` (`44x44px`).
  2. **Tâm điểm Đề bài:**
     - Dòng ngữ cảnh nhỏ dịu phía trên (`Đầu ca làm việc, tổ trưởng tập hợp...`).
     - Câu đề bài Tiếng Việt lớn, sắc nét (`22px` Mobile / `26px` Desktop, `font-weight: 700`, màu `#f8fafc`, căn giữa thoáng đãng).
     - Nút nhỏ tinh tế `🔊 Nghe câu mẫu` và `💡 Gợi ý` đặt gọn ngay dưới đề bài; hộp gợi ý 2 bước mở mượt khi bấm.
  3. **Ô nhập phản xạ chuẩn Zen:**
     - Cao `52px`, `font-size: 16px`, bo góc `14px`, nền `--bg-input`, viền `1.5px solid var(--border-strong)`, khi focus sáng viền `--accent-amber`.
     - Placeholder: `"Nhập chữ Hán hoặc Pinyin (có/không dấu)..."`.
     - Nút gửi/kiểm tra tích hợp bên phải ô input (`44x44px`) + Hàng điều hướng chân thẻ rõ ràng: `← Lùi lại` (trái) và nút chính `Kiểm tra (Enter)` / `Câu tiếp (Enter) →` (phải, `min-height: 44px`).
  4. **Khối Phản hồi Chấm điểm (Feedback Inline):**
     - **Đúng:** Nền xanh lục dịu `--accent-emerald-soft`, hiện `Chính xác! (+10 Điểm)` + Chữ Hán `24px` + Pinyin + tự phát âm câu chuẩn + nhắc `Nhấn Enter để qua câu`.
     - **Sai:** Nền hồng đỏ dịu `--accent-rose-soft`, hiện `Chưa chính xác (Chuỗi đúng về 0)`, đối chiếu `Bạn đã nhập` vs `Đáp án chuẩn` (Chữ Hán + Pinyin), kèm nút `🔊 Nghe chuẩn`, `Thử lại` và `Câu tiếp theo`.

### 4.4. Trình phát Rảnh Tay Luyện Tai (Floating Audio Dock)

- Thay vì dải banner dày chiếm hết chiều ngang màn hình, thiết kế dạng **Floating Dock thanh lịch**:
  - **Desktop:** Nổi căn giữa ở đáy màn hình (`position: fixed; bottom: 20px; left: 50%; transform: translateX(-50%); width: min(760px, calc(100% - 32px)); border-radius: 18px;`), nền `--bg-elevated` kính mờ, bóng đổ sâu `--shadow-elevated`.
  - **Mobile (`< 768px`):** Neo gọn phía trên thanh Bottom Nav (`bottom: calc(62px + env(safe-area-inset-bottom, 0px) + 8px); left: 10px; right: 10px; border-radius: 16px;`), bố cục 2 hàng cực gọn để không chiếm quá `108px` chiều cao:
    - Hàng 1: Chấm xanh đang phát + Tiến độ `1/41` + Câu đang đọc (`大家都到了吗... — Mọi người đã đến...` cắt gọn 1 dòng `truncate`) + Nút đóng `✕` (`40x40px`).
    - Hàng 2: Cụm nút điều khiển `⏮` (`44x44px`), `⏸ Tạm dừng` / `▶ Tiếp tục` (`height: 40px`), `⏭` (`44x44px`) + Cụm chọn lặp `1x | 2x | 3x` + Nút chuyển chế độ `Trung (2s)` / `Trung - Việt`.
  - Khi thanh Rảnh tay đang mở, tự động cộng thêm `padding-bottom: 130px` (Desktop) / `padding-bottom: 190px` (Mobile) cho `<main>` để thẻ cuối cùng trong danh sách không bao giờ bị che khuất.

---

## 5. TỐI ƯU HIỆU NĂNG DOM & TRẢI NGHIỆM DI ĐỘNG (IMPLEMENTATION NOTES CHO FRONTEND ENGINEER)

1. **Cập nhật DOM cục bộ (Surgical DOM Updates — Không render lại 744 thẻ khi không cần thiết):**
   - Khi người dùng bấm `🔊 Nghe`, `0.7x`, `★ Cần ôn` hoặc `✓ Đã thuộc` trên một thẻ (khi đang ở danh mục thường): chỉ cập nhật class active trên phần tử `#card-${itemId}` và cập nhật số đếm trên tab danh mục. Chỉ gọi `renderCards()` toàn phần khi người dùng **đổi danh mục**, **gõ tìm kiếm**, hoặc **bật/tắt Ẩn Pinyin / Ẩn Nghĩa** (hoặc khi bỏ đánh dấu `★`/`✓` lúc đang đứng ngay trong tab lọc `filter_review`/`filter_mastered`). Điều này giúp ứng dụng mượt 60fps tức thì trên mọi điện thoại.
2. **Tìm kiếm thông minh không dấu:**
   - Áp dụng sẵn hàm `stripPinyinTones(str)` cho cả `searchQuery` và `item.pinyin` khi tìm kiếm để công nhân gõ nhanh `"zaohui"` hay `"qingjia"` không cần dấu vẫn ra ngay thẻ `早会` / `请假`! (Và hỗ trợ bỏ dấu tiếng Việt `normalize("NFD")` khi tìm nghĩa Việt nếu người dùng gõ không dấu).
3. **Bảo vệ chống XSS khi render dữ liệu & input người dùng:**
   - Dùng hàm `escapeHtml(str)` cho chuỗi `userInput` khi hiển thị lại trong hộp báo sai `"Bạn đã nhập: ..."` ở chế độ Luyện phản xạ.
4. **Hỗ trợ Accessibility & Bàn phím:**
   - Thêm `:focus-visible` viền mảnh `--border-focus`, `aria-label` tiếng Việt cho các nút chỉ có icon (`★`, `✓`, `✕`, `⏮`, `⏭`), và `@media (prefers-reduced-motion: reduce)` tắt hiệu ứng trượt/nháy cho người dùng nhạy cảm chuyển động.

---

## 6. CHECKLIST NGHIỆM THU DÀNH CHO FRONTEND ENGINEER & QA VERIFIER

- [ ] **Offline 100%:** Mở trang khi ngắt mạng hoàn toàn (hoặc chặn toàn bộ request ngoài domain) — CSS, Icon SVG, 744 thẻ học, Luyện phản xạ, Rảnh tay đều hiển thị và hoạt động hoàn hảo 0 lỗi console, không còn bất kỳ thẻ `<script>` CDN nào (`tailwindcss`, `lucide`).
- [ ] **Backward Compatibility:** Kiểm tra `localStorage` giữ đúng 2 key `"HT_FACTORY_PROGRESS_STATUS"` và `"HT_REFLEX_EXP"`; dữ liệu mẫu cũ nạp lên nhận đúng số thẻ `★ Cần ôn`, `✓ Đã thuộc` và số `Điểm`.
- [ ] **Zero Nested Boxes:** Bên trong thẻ học không còn khung viền hộp lồng quanh câu nghĩa tiếng Việt hay các badge; nền trang `#090d16`, nền thẻ `#111827`, viền mảnh `rgba(255,255,255,0.06)`.
- [ ] **Trục thị giác 1 giây:** Chữ Hán `26–28px` đậm sắc nét ➔ Pinyin xanh dịu dễ đọc dấu thanh ➔ Nghĩa Việt sáng rõ ➔ Meta & từ khóa gọn nhẹ; giải nghĩa từ khóa mở inline ngay trên thẻ không bị tràn khỏi màn hình `390px`.
- [ ] **100% Tiếng Việt:** Không còn chữ `App`, `EXP`, `Combo`, `Default` hay nhãn tiếng Anh nào trên giao diện.
- [ ] **Chuẩn Mobile 390px & Desktop 1280px:** Desktop lưới 2 cột thoáng (`max-width: 1160px`); Mobile 1 cột, Bottom Nav 5 nút `>= 44x44px`, Bottom Sheet 2 nhóm danh mục, input `>= 16px`, bàn phím ảo không che đề bài Phản xạ, Floating Rảnh tay không đè Bottom Nav, `sw.js` ở bản `tieng-trung-xuong-v4`.
