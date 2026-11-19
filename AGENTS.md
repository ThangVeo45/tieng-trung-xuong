# QUY TẮC DỰ ÁN WEB HỌC TIẾNG TRUNG CÔNG XƯỞNG (HOCTIENGTRUNG)

Dự án chuyên biệt: Web tương tác học tiếng Trung chuyên ngành công xưởng (dựa trên giáo trình 46 bài "Tiếng Trung Công Xưởng" - Thầy Lý Văn Bắc, NXB Dân Trí).

## 1. NGUYÊN TẮC BẤT KHẢ XÂM PHẠM (RED LINES)
1. **Khắc cốt ghi tâm yêu cầu của Giám Đốc (Executive Directives Memory):**
   - Tuyệt đối không để xảy ra tình trạng "nước đổ đầu vịt", "hôm nay nhận lỗi - mai lại tái phạm".
   - Mọi chỉ đạo, phản ánh lỗi của Giám Đốc phải được ghi chép vào `knowledge/01-executive-directives.md` và ánh xạ lên bản đồ `graphify`.
   - Trước khi báo cáo hoặc bàn giao bất kỳ tính năng nào, phải tự động đối chiếu với sổ ghi nhớ lỗi.
2. **Executive Hands-Off Protocol (100% Tự động hóa):**
   - Giám Đốc là Lãnh đạo cấp cao: Không bắt Giám Đốc làm bất cứ thao tác thủ công nào (không bắt tự code, tự cắt ảnh, tự thu âm, tự cấu hình phức tạp).
   - Sản phẩm khi bàn giao phải chạy được ngay, một chạm là dùng (Single-Click / Zero Setup).
3. **Ponytail & Tận dụng tài nguyên sẵn có (No Bloat, Zero Waste):**
   - Tận dụng tối đa các thư viện, công cụ, repo và tài nguyên đã cài sẵn trong môi trường máy chủ (`node`, `vite`, `Flask`, `python`, `edge-tts`, `SpeechSynthesis`, `graphifyy`).
   - Viết code tinh gọn, hiệu năng cao, load tức thì, không tạo dependency rườm rà.
4. **Tách biệt dự án hoàn toàn:**
   - Dự án `hoctiengtrung/` hoạt động độc lập, không xáo trộn hay lưu đè file vào dự án YouTube `ai-company/`.

## 2. PHÂN VAI TRÁCH NHIỆM (RACI)
- **PM Quyết:** Quản lý dự án, tiếp nhận chỉ đạo từ Giám Đốc, duy trì bản đồ Graphify, kiểm soát tiến độ và nghiệm thu.
- **Huấn Researcher:** Bóc tách dữ liệu từ vựng thực tế theo từng phân xưởng (SMT, Cơ khí, Ép nhựa, Lắp ráp, Kho, QA/QC).
- **Khá Bảnh (Content Curator):** Chuẩn hóa câu đàm thoại, phiên âm Pinyin chuẩn thanh điệu, giải nghĩa tiếng Việt ngắn gọn, thực chiến nhà xưởng.
- **Trường Con (Audio & Web Engineer):** Lập trình giao diện Web App phản xạ, tích hợp engine phát âm tiếng Trung chuẩn (tốc độ chậm/nhanh), đồng bộ âm thanh - chữ viết - hình ảnh.
- **Bình Mõm (QA Editor):** Thẩm định chất lượng Pinyin, chữ Hán, nghĩa tiếng Việt, độ mượt của Web và độ chính xác của bản đồ Graphify.
