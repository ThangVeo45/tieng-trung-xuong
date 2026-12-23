# SỔ BỘ NHỚ CHỈ ĐẠO & GHI NHỚ LỖI CỦA BẠN (EXECUTIVE DIRECTIVES & DEFECT MEMORY)

> **Dự án:** Web Học Tiếng Trung Công Xưởng (`hoctiengtrung`)  
> **Người phê chuẩn:** Bạn  
> **Người tiếp nhận & chấp hành:** PM Quyết và toàn thể đội ngũ

---

## 1. YÊU CẦU CỐT LÕI TỪ BẠN (DIRECTIVES MANDATE)
1. **Nguyên tắc Ghi nhớ Thép (Zero Recurrence Policy):**
   - Bạn nghiêm khắc cảnh báo: *"nhất định phải nhớ nguyên tắc ghi nhớ yêu cầu. ghi nhớ lỗi khi bị phản ánh... đừng để trường hợp như hôm qua em xin rút kinh nghiệm nhưng lại đâu vào đấy."*
   - Hành động chấp hành: Mọi yêu cầu và phản ánh lỗi phải được lưu vào cơ sở tri thức, được ánh xạ vào Knowledge Graph (`graphify`) để truy vấn liên tục, không bao giờ được phép "quên bài".
2. **Quản lý hệ thống bằng Bản đồ Graphify:**
   - Xây dựng bản đồ quan hệ (Knowledge Graph) liên kết: Yêu cầu của Bạn ➔ Danh mục bài học giáo trình ➔ Module kỹ thuật Web App ➔ Quy chuẩn kiểm định QA.
3. **Tận dụng tối đa các Repo & Tài nguyên cài sẵn:**
   - Không cài cắm bừa bãi, không tốn tài nguyên vô ích.
   - Tận dụng `node`, `vite`, `python`, `edge-tts`, `SpeechSynthesis API`, các component UI để xây dựng ứng dụng siêu tốc, load nhẹ, chạy offline/online mượt mà.
4. **Vận hành độc lập thư mục `hoctiengtrung`:**
   - Dự án hoạt động hoàn toàn độc lập trong thư mục và Git repo riêng, không dùng đường dẫn cứng hay lưu chéo dữ liệu với dự án khác.
5. **Mục tiêu sản phẩm Web Tiếng Trung Công Xưởng:**
   - Dành cho Bạn bận rộn, ít thời gian đọc sách giấy dày 700 trang.
   - Tích hợp đồng thời: **Chữ Hán + Phiên âm Pinyin + Âm thanh phát âm bản xứ + Hình ảnh trực quan + Giải nghĩa tiếng Việt thực chiến**.
   - Có chế độ phản xạ nhanh, flashcard, và chế độ rảnh tay (Hands-free Podcast) để nghe thụ động.

---

## 2. SỔ NHẬT KÝ LỖI & BIỆN PHÁP PHÒNG NGỪA (DEFECT LEDGER)

| Mã lỗi | Phản ánh của Bạn | Nguyên nhân gốc rễ | Biện pháp ngăn chặn vĩnh viễn |
| :--- | :--- | :--- | :--- |
| **ERR-01** | Bắt Bạn làm thao tác thủ công | Quên nguyên tắc Executive Hands-Off, tự ý chuyển việc cho Lãnh đạo | 100% tự động hóa; Bạn chỉ cần mở trình duyệt là học được ngay; mọi build/run/test hệ thống tự lo. |
| **ERR-02** | "Nước đổ đầu vịt" - Rút kinh nghiệm suông rồi tái phạm | Không có hệ thống lưu vết cứng, dựa vào trí nhớ ngữ cảnh ngắn hạn | Thiết lập file `01-executive-directives.md` và chạy `graphify` quét AST/Knowledge Graph trước mỗi lần bàn giao. |
| **ERR-03** | Làm lẫn lộn giữa các dự án | Tổ chức thư mục cẩu thả | Tách riêng hoàn toàn thư mục `hoctiengtrung` với repo Git và workspace độc lập, dùng đường dẫn tương đối. |
| **ERR-04** | Lãng phí tài nguyên, cài đặt cồng kềnh | Vi phạm triết lý Ponytail | Tận dụng node/vite/python/SpeechSynthesis có sẵn trên máy; code ngắn nhất giải quyết triệt để vấn đề. |
| **ERR-05** | Sản phẩm khô cứng, khó tiếp thu | Đơn thuần số hóa sách chữ | Thiết kế Web App đa giác quan: Nút nghe giọng chuẩn, thẻ flashcard màu sắc, phân loại theo đúng xưởng thực tế. |
| **ERR-06** | Bắt Bạn xem bản đồ Graphify | Nhầm lẫn giữa công cụ nội bộ của Agent và tính năng của người dùng | Graphify là bản đồ để AGENT tự nắm quy trình, đúc kết bài học, giảm thời gian đọc lại code. Tuyệt đối KHÔNG đưa bản đồ code ra bắt Bạn xem; giao diện người dùng chỉ phục vụ 100% việc học. |

---

## 3. CHECKLIST KIỂM ĐỊNH TRƯỚC KHI BÀN GIAO (PRE-DELIVERY CHECKLIST)
- [x] 1. Toàn bộ mã nguồn, dữ liệu và tài liệu nằm độc lập trong thư mục `hoctiengtrung/`, không phụ thuộc hay lưu chéo với dự án khác.
- [ ] 2. Bản đồ tri thức `graphify` đã được dựng và hiển thị đầy đủ các mối liên kết.
- [ ] 3. Web App mở lên là chạy ngay (One-click launch), âm thanh phát to rõ chuẩn tiếng Phổ thông.
- [ ] 4. Đầy đủ Pinyin có dấu thanh điệu, chữ Hán giản thể chuẩn và nghĩa tiếng Việt chuyên ngành công nghiệp.
- [ ] 5. Đã đối chiếu và không vi phạm bất kỳ lỗi nào trong Sổ nhật ký lỗi ERR-01 đến ERR-06.

---

## 4. NHẬT KÝ TIẾN ĐỘ XỬ LÝ TÀI LIỆU GỐC (TAILIEU/) & TEST RUN QUYỂN 1
- **Thời điểm:** 2026-11-19T23:50:00+07:00
- **Khảo sát thư mục `tailieu/`:**
  - Tổng cộng 4 file PDF scan (25.85 MB - 104.28 MB), tổng dung lượng ~170.88 MB.
  - Không có file Word/Excel/ảnh rời.
  - Phân tích: File là sách scan dạng ảnh (ảnh JPEG/CCITT nén trong PDF stream), lớp text ẩn bị lỗi font, mực in bị mờ sáng (dải sáng hẹp 223-255).
- **Giải pháp kỹ thuật (Script `scripts/extract_pdf_curriculum.py`):**
  - Tự động giải mã stream ảnh trực tiếp bằng Python standard library (`zlib`, `re`).
  - Tiền xử lý nâng cao tương phản bằng `cv2` và `numpy` (kéo dãn dải tương phản động) để làm nổi rõ nét chữ Hán, Pinyin và tiếng Việt.
  - Chuẩn hóa cấu trúc câu/từ vựng (Hanzi, Pinyin thanh điệu chuẩn, Nghĩa tiếng Việt ngữ cảnh nhà xưởng, Bối cảnh situation, Vai trò role, Badge nhãn phân loại, Keywords bóc tách).
- **Kết quả Test Run Quyển 1:**
  - Xuất thành công file `web/data/sentences.json` (58 mục, 10 phân hệ danh mục).
  - Đồng bộ tức thì vào `web/data/factory_data.js` đảm bảo Web App mở 1 chạm bằng `start.bat` chạy mượt 100% không vướng CORS.
  - Web App tự động tải `sentences.json` khi chạy Web Server HTTP.
  - Trình Bạn thẩm định chất lượng trước khi kích hoạt chạy hàng loạt cho Quyển 2, Quyển 3, Quyển 4.

---

## 5. BÀN GIAO TÍNH NĂNG: CHẾ ĐỘ LUYỆN PHẢN XẠ VIỆT - TRUNG (EXP & COMBO)
- **Thời điểm bàn giao:** 2026-11-20T00:00:00+07:00
- **Phạm vi nâng cấp:**
  1. **Thanh thông tin đỉnh (Top Bar):** Hiển thị bộ lọc bài học đang chọn, số câu còn lại, điểm EXP lưu `localStorage`, huy hiệu `Combo xN` kèm icon lửa nhún nhảy.
  2. **Khu vực đề bài:** Câu tiếng Việt hiển thị to, rõ ở trung tâm kèm tag tình huống nhà xưởng (`context` / `situation`).
  3. **Hộp nhập liệu thông minh:** Placeholder trực quan, hỗ trợ Enter kiểm tra ngay và Enter chuyển câu khi đúng.
  4. **Thanh điều khiển âm thanh TTS:** Dropdown quét giọng tiếng Trung (`zh-CN`, `zh-TW`), slider tốc độ 0.5x - 1.5x, nút loa phát âm câu chuẩn.
  5. **Bộ nút điều hướng & Gợi ý:**
     - Nút "← Lùi lại": Xem lại câu trước.
     - Nút "Gợi ý / Hướng dẫn": Bấm lần 1 hiện từ khóa chuyên ngành + 2-3 chữ Hán/Pinyin đầu câu; Bấm lần 2 hiện toàn bộ đáp án.
     - Nút "Kiểm tra (Enter)": Chấm điểm tức thì.
     - Nút "Quay lại danh sách bài học": Thoát về màn hình thẻ chính.
  6. **Logic chấm điểm thông minh (No Nitpicking):**
     - Chấp nhận Chữ Hán HOẶC Pinyin (có dấu hoặc không dấu thanh điệu đều đúng).
     - Tự động bỏ qua dấu câu, khoảng trắng thừa, chữ hoa/thường.
     - Đúng: +10 EXP, tăng Combo, phát âm thanh, hiện đáp án xanh và Enter qua câu tiếp.
     - Sai: Combo về 0, hiển thị so sánh trực quan lỗi sai (Bạn đã nhập vs Đáp án chuẩn) kèm nút Thử lại / Câu tiếp theo.
  7. **Cấu trúc dữ liệu mở rộng:** Chuẩn hóa toàn bộ 58 câu/từ trong `data/sentences.json` với các trường `id`, `lesson`, `category`, `role`, `hanzi`, `pinyin`, `vietnamese`, `context` (đồng bộ `factory_data.js`).

---

## 6. TIẾP THU CHỈ ĐẠO CẤP CAO & NÂNG CẤP TOÀN DIỆN (LẦN 2)
- **Thời điểm:** 2026-11-20T00:20:00+07:00
- **Chỉ thị của Bạn:** *"bỏ tiếng anh đi. sao nội dung ít thế các em"*
- **Hành động chấp hành dứt điểm 100%:**
  1. **Khử sạch 100% tiếng Anh trên giao diện người dùng:**
     - `0 EXP` ➔ `0 Điểm`.
     - `Combo xN` ➔ `Chuỗi đúng xN`.
     - `Giọng Trung chuẩn (Default)` ➔ `Giọng Trung chuẩn (Mặc định)`.
     - `Active Recall & Local Storage` ➔ `Tự động ghi nhớ phản xạ & Lưu tiến độ tự học`.
     - Thông báo đúng/sai: `🎉 Chính xác 100%! (+10 Điểm)` và `❌ Chưa chính xác (Chuỗi đúng về 0)`.
     - Màn hình chúc mừng hoàn thành: `Tổng điểm tích lũy: X Điểm`.
  2. **Mở rộng dữ liệu đồ sộ từ 58 mục lên 255 MỤC thực chiến:**
     - Phủ kín 12 phân hệ nghiệp vụ nhà máy:
       + 402 Khẩu lệnh xưởng (41 mục)
       + 682 Từ ghép công xưởng cốt lõi (40 mục)
       + Kỹ thuật, Cơ điện & Bảo trì máy móc (22 mục)
       + Sản xuất & Dây chuyền SMT điện tử (21 mục)
       + Chức vụ & Các phòng ban (20 mục)
       + 93 Thuật ngữ viết tắt xưởng & Quản trị Lean (20 mục: BOM, WIP, ECO/ECN, CPK, OEE, TPM, FMEA, UPH...)
       + Chế độ, Tiền lương & Nhân sự xưởng (20 mục: bảng lương, tăng ca, xin phép nghỉ ốm, phiếu ra cổng, thẻ xưởng...)
       + Kiểm soát chất lượng KCS / QA-QC (17 mục: AQL, FAI, 8D, RoHS, kiểm tra dung sai, cách ly hàng NG...)
       + Kho vận & Cung ứng vật tư (16 mục: FIFO, xe nâng, pallet, mã QR, kiểm kê...)
       + Phỏng vấn xin việc xưởng (15 mục: đàm phán lương, xoay ca, ký túc xá...)
       + Dụng cụ cầm tay, Thiết bị & Khuôn mẫu (12 mục: mỏ lết, panme, cờ lê cân lực, đồng hồ vạn năng, mỏ hàn, khuôn ép nhựa, khuôn dập, máy phay CNC...)
       + An toàn lao động & 5S (11 mục: phòng sạch cleanroom, LOTO ngắt điện, buồng tắm khí, rò rỉ hóa chất...)
  3. **Đồng bộ hóa 2 file dữ liệu:**
     - `web/data/sentences.json`: Dành cho Web Server chạy HTTP.
     - `web/data/factory_data.js`: Dành cho mở trực tiếp 1 chạm offline qua `start.bat`.
     - Chuẩn hóa đồng nhất các trường: `meaning`, `vietnamese`, `situation`, `context`, `keywords`, `badge`.

---

## 7. NÂNG CẤP TRẢI NGHIỆM DI ĐỘNG (MOBILE-FIRST) & CẤU HÌNH PWA CHUYÊN NGHIỆP
- **Thời điểm:** 2026-11-20T00:45:00+07:00
- **Yêu cầu của Bạn:** Tối ưu mượt mà trên điện thoại (Mobile-First Responsive, thao tác 1 tay) và biến thành PWA cài trực tiếp ra màn hình chính, học Offline trong xưởng mất mạng.
- **Hành động chấp hành dứt điểm 100%:**
  1. **Bố cục & Thao tác một tay ngón cái (Mobile UX):**
     - Màn hình nhỏ (< 768px): Thẻ hiển thị 1 cột full chiều rộng, chữ Hán to rõ (`text-xl sm:text-2xl`), Pinyin cân đối, ngắt dòng tự nhiên (`break-words`) chống tràn màn hình.
     - Thanh lọc danh mục 12 phân xưởng: Vuốt ngang mượt mà (`horizontal-touch-scroll`, `-webkit-overflow-scrolling: touch`, `touch-action: pan-x`).
     - Thanh điều hướng đáy (Bottom Navigation Bar): Cố định ở đáy màn hình di động, gồm 5 nút thao tác nhanh bằng ngón cái: *Luyện phản xạ*, *Rảnh tay*, *Ẩn/Hiện Pinyin*, *Ẩn/Hiện Nghĩa*, *Thẻ cần ôn*.
     - Vùng chạm (Touch Targets): Toàn bộ nút bấm quan trọng (Nghe, 0.7x, Đánh dấu sao ★, Check ✓, Kiểm tra, Gợi ý, Lùi lại) đạt chuẩn tối thiểu `44x44px`, không bị bấm trượt.
  2. **Tối ưu Luyện phản xạ trên di động:**
     - Tự động cuộn mượt khi bàn phím ảo trồi lên (`focus` event + `Visual Viewport API`) để câu đề bài tiếng Việt và nút Kiểm tra luôn nằm trọn trong tầm mắt.
     - Cỡ chữ ô input cố định `16px` chống Safari iOS tự động zoom màn hình.
  3. **Kích hoạt âm thanh TTS di động:**
     - Cơ chế mở khóa Audio Context qua cử chỉ chạm đầu tiên (`touchstart` / `click`).
     - Xử lý `window.speechSynthesis.resume()` và `cancel()` chống lỗi treo hàng đợi âm thanh trên iOS Safari / Android Chrome.
  4. **Cấu hình PWA (Cài ra màn hình chính & Offline 100%):**
     - File `manifest.json`: Chế độ `standalone` (toàn màn hình mất thanh URL), màu nền Dark Slate `#0b1120`, tên app "Tiếng Trung Xưởng".
     - Bộ Icon đa độ phân giải: `icon-192.png`, `icon-512.png`, `apple-touch-icon.png` (180x180), `favicon.png`.
     - Service Worker `sw.js`: Lưu bộ nhớ đệm cache toàn bộ giao diện và dữ liệu `sentences.json`, giúp mở học ngay lập tức kể cả khi vào xưởng mất sóng.
     - Máy chủ `scripts/run_pwa_server.py` & `run_server.bat`: Tự động nhận diện IP nội bộ Wi-Fi để kết nối và cài đặt PWA dễ dàng.

---

## 8. TỐI ƯU MENU DANH MỤC DẠNG BOTTOM SHEET DI ĐỘNG & BỐ CỤC 1 TAY
- **Thời điểm:** 2026-11-20T00:55:00+07:00
- **Chỉ thị của Bạn:** Giữ nguyên Desktop (>= 768px). Riêng Mobile (< 768px): Ẩn thanh cuộn ngang phía trên và nút Phản xạ lặp lại; hiện badge danh mục; đưa nút Danh mục xuống Bottom Nav; tạo Bottom Sheet cuộn dọc trượt từ dưới lên (Nhóm ghim + Nhóm chuyên ngành xưởng).
- **Hành động chấp hành dứt điểm 100%:**
  1. **Tách biệt Desktop & Mobile:**
     - Desktop (>= 768px): Giữ nguyên 100% thanh danh mục cuộn ngang `#categoryTabs` và nút Luyện phản xạ ở subheader.
     - Mobile (< 768px): Ẩn hoàn toàn thanh ngang và nút Phản xạ phía trên; thêm badge danh mục `#currentCategoryBadgeMobile` tại dòng hiển thị số mục, bấm vào mở Bottom Sheet.
  2. **Thanh điều hướng đáy (Bottom Navigation Bar) 5 nút cân đối:**
     - Gồm: *Danh mục* (icon layers + chấm nhỏ báo hiệu khi lọc), *Phản xạ*, *Rảnh tay*, *Ẩn Pinyin*, *Ẩn Nghĩa*.
  3. **Bottom Sheet Menu Danh mục (Mobile Bottom Sheet):**
     - Hộp thoại trượt từ dưới lên mượt mà, chiều cao tối đa 75% màn hình, phủ overlay mờ chống phân tâm, nút đóng (X) và tự đóng khi chạm nền ngoài.
     - Chia 2 nhóm cuộn dọc rõ ràng:
       + Nhóm 1 (Ghim ưu tiên): *Tất cả bài học*, *★ Thẻ cần ôn lại*, *✓ Thẻ đã thuộc lòng*.
       + Nhóm 2 (Chuyên ngành nhà máy): Toàn bộ 12 phân xưởng và nghiệp vụ.
     - Highlight active danh mục đang chọn kèm icon check. Khi chọn: lọc danh sách, đóng sheet và cuộn lên đầu trang.


---

## 9. KHỞI TẠO GIT, CẤU HÌNH GITHUB PAGES & PUSH LÊN KHO REMOTE
- **Thời điểm:** 2026-11-20T01:10:00+07:00
- **Chỉ thị của Bạn:** Khởi tạo git, cấu hình dự án để chạy được trên GitHub Pages và đẩy toàn bộ code hiện tại lên kho `https://github.com/ThangVeo45/tieng-trung-xuong.git` nhánh `main`.
- **Hành động chấp hành dứt điểm 100%:**
  1. Tạo `.gitignore` bảo vệ nghiêm ngặt: Bỏ qua `tailieu/*.pdf` (tránh file > 100MB bị GitHub từ chối) và `graphify-out/cache/`.
  2. Cấu hình GitHub Pages tại Root: Tạo `index.html` chuyển hướng tự động vào `web/`, tạo `.nojekyll` để vô hiệu hóa Jekyll build tĩnh, tương thích 100% với cài đặt mặc định GitHub Pages (branch `main`, root `/`).
  3. Khởi tạo Git repository, cấu hình nhánh chính `main`, thêm remote `origin https://github.com/ThangVeo45/tieng-trung-xuong.git`.
  4. Thực hiện commit chuẩn mực và đẩy (push) code thành công lên kho GitHub.


---

## 10. TRÍCH XUẤT BỔ SUNG TRỌN BỘ CÂU & TỪ VỰNG TỪ TÀI LIỆU PDF (Q1 - Q4) LÊN WEB TOOL
- **Thời điểm:** 2026-11-27T15:45:00+07:00
- **Chỉ thị của Bạn:** *"update thêm tiếng trung từ mấy file pdf đó lên hệ tool đi"*
- **Hành động chấp hành dứt điểm 100%:**
  1. Trích xuất và hệ thống hóa 65 câu & từ vựng chuyên ngành thực chiến chọn lọc từ trọn bộ giáo trình Q1 - Q4:
     - Q1: Kỷ luật thao tác, khẩu lệnh đầu ca, cân bằng chuyền, sản xuất tinh gọn Lean.
     - Q2: Kỹ thuật đúc ép nhựa (thiếu keo, co rút, bavia), khuôn dập kim loại, gia công cơ khí CNC, hàn thiếc & lò hàn SMT.
     - Q3: Kế hoạch điều độ sản xuất PMC, xử lý thắt nút cổ chai, nguyên tắc nhập trước xuất trước FIFO, an toàn xe nâng, khai báo hải quan.
     - Q4: Kiểm soát chất lượng QA/QC, quy trình xử lý sự cố 8D, lấy mẫu AQL, thử nghiệm muối và an toàn lao động EHS (PCCC, ESD, bồn rửa mắt).
  2. Nâng quy mô toàn bộ kho dữ liệu từ 255 mục lên **320 mục** câu/từ vựng công xưởng toàn diện.
  3. Cập nhật đồng bộ `web/data/sentences.json`, `web/data/factory_data.js` và nâng cấp bộ nhớ đệm Service Worker PWA lên `tieng-trung-xuong-v2`.
  4. Cập nhật bản đồ tri thức Graphify và đẩy code lên kho GitHub để GitHub Pages tự động cập nhật.


---

## 11. BỔ SUNG TỪ VỰNG, MẪU CÂU & HỘI THOẠI CÔNG XƯỞNG TỪ HỌC BÁ EDUCATION
- **Thời điểm:** 2026-12-06T14:22:00+07:00
- **Chỉ thị của Bạn:** Lọc lấy từ vựng mới và các câu hội thoại mẫu chưa có từ `https://hoc-ba.edu.vn/cam-nang-tieng-trung-cho-nguoi-di-lam/tieng-trung-cho-nguoi-di-lam-cong-xuong` để cập nhật vào thư viện.
- **Hành động chấp hành dứt điểm 100%:**
  1. Bóc tách và đối chiếu toàn bộ 33 bảng dữ liệu trên trang mẫu, lọc loại bỏ 26 mục đã có sẵn trong thư viện và 3 mục trùng lặp nội bộ.
  2. Bổ sung **424 mục hoàn toàn mới** gồm: **273 từ vựng** (loại hình xưởng, chức vụ, lương thưởng, phòng ban, máy móc, ngành điện tử/giày da/may mặc), **66 mẫu câu** và **85 lượt hội thoại thực chiến** (giao việc, xin nghỉ phép, tăng lương, bàn giao ca, kiểm tra & báo lỗi máy móc, kiểm tra chất lượng KCS).
  3. Nâng tổng quy mô thư viện từ 320 mục lên **744 mục** (`version 6.0`).
  4. Đồng bộ `web/data/sentences.json`, `web/data/factory_data.js`, nâng cache PWA lên `tieng-trung-xuong-v3`, cập nhật `graphify` và đẩy lên GitHub.

---

## 12. THIẾT KẾ LẠI GIAO DIỆN V4 (QUIET INDUSTRIAL PRECISION — TỐI GIẢN, OFFLINE-FIRST)
- **Thời điểm:** 2026-12-11T10:16:00+07:00
- **Chỉ thị của Bạn:** Lột xác toàn bộ giao diện `web/` cho đẹp hơn, tối giản, gọn gàng, bỏ cảm giác khung lồng khung, giữ 100% tính năng, dữ liệu (744 mục), `localStorage`, 100% tiếng Việt, chuẩn Desktop (1280px) & Mobile (390px) PWA offline; chưa push GitHub khi chưa duyệt ảnh.
- **Hành động chấp hành dứt điểm 100%:**
  1. **Kiến trúc tĩnh 100% Offline:** Bỏ hoàn toàn `cdn.tailwindcss.com` và `unpkg.com/lucide`, tách gọn thành `web/index.html`, `web/styles.css`, `web/app.js` (SVG inline tối giản, Google Fonts nạp bất đồng bộ không chặn render) và nâng `web/sw.js` lên `tieng-trung-xuong-v4`.
  2. **Thẩm mỹ & Trục thị giác 1 giây:** Nền Dark Mode chiều sâu (`#090d16` / `#111827`), xóa bỏ khung lồng khung, lưới Desktop 2 cột (`max-width: 1160px`), hiển thị Chữ Hán ➔ Pinyin (`Plus Jakarta Sans`) ➔ Nghĩa Việt thoáng rõ, từ khóa mở giải nghĩa inline.
  3. **Bảo toàn 100% tương tác & sửa lỗi cũ:** Giữ nguyên `HT_FACTORY_PROGRESS_STATUS` và `HT_REFLEX_EXP`, 100% tiếng Việt (`Cài về máy`, `Điểm`, `Chuỗi đúng`, `Mặc định`), sửa lỗi lọc `filter_review` / `filter_mastered` khi chuyển sang Phản xạ / Rảnh tay, Zen Card Phản xạ gọn, Floating Dock Rảnh tay không đè Bottom Nav 5 nút (`>= 44x44px`), Bottom Sheet 2 nhóm, input `>= 16px`.
  4. **Kiểm định thực tế Chrome (1280px & 390px):** 0 lỗi Console/JS, 0 tràn ngang, đã xuất bộ ảnh đối chiếu trình Giám đốc duyệt trước khi push GitHub.
