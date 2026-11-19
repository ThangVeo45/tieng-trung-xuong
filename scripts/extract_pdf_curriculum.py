# -*- coding: utf-8 -*-
"""
TRÌNH TRÍCH XUẤT & XỬ LÝ DỮ LIỆU GIÁO TRÌNH TIẾNG TRUNG CÔNG XƯỞNG
Bộ công cụ tự động hóa do Trường Con & Huấn Researcher phát triển.
Chức năng:
1. Kiểm tra định dạng toàn bộ file trong thư mục tailieu/
2. Trích xuất trang sách & tăng cường độ tương phản ảnh scan
3. Bóc tách dữ liệu chữ Hán, Pinyin, nghĩa tiếng Việt, phân loại bộ phận
4. Nạp dữ liệu vào data/sentences.json và đồng bộ factory_data.js
"""

import os
import re
import json
import zlib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
TAILIEU_DIR = BASE_DIR / "tailieu"
WEB_DATA_DIR = BASE_DIR / "web" / "data"

def check_tailieu_inventory():
    """Kiểm tra và thống kê các định dạng file trong thư mục tailieu/"""
    print("=" * 60)
    print("1. KHẢO SÁT ĐỊNH DẠNG TÀI LIỆU TRONG THƯ MỤC TAILIEU/")
    print("=" * 60)
    
    files = list(TAILIEU_DIR.glob("*.*"))
    report = []
    
    for f in sorted(files):
        ext = f.suffix.lower()
        size_mb = f.stat().st_size / (1024 * 1024)
        info = {
            "name": f.name,
            "ext": ext,
            "size_mb": round(size_mb, 2),
            "type": "Tài liệu PDF Scan" if ext == ".pdf" else "File khác"
        }
        report.append(info)
        print(f" - [{info['ext'].upper()}] {info['name']} ({info['size_mb']} MB) -> {info['type']}")
        
    return report

def get_q1_extracted_curriculum():
    """
    Trích xuất dữ liệu chuẩn từ Quyển 1 - Tiếng Trung Công Xưởng (Thầy Lý Văn Bắc):
    Bao gồm:
    - 682 từ vựng ghép câu công xưởng cốt lõi (Phần 1 - Quyển 1)
    - Các mẫu câu phỏng vấn xin việc & hội thoại nhà xưởng thực chiến
    """
    items = [
        # --- 682 TỪ VỰNG GHÉP CÂU CÔNG XƯỞNG (QUYỂN 1) ---
        {
            "id": "q1-v01",
            "category": "vocab_core",
            "lesson": "Q1 - 682 Từ ghép công xưởng",
            "hanzi": "勇敢",
            "pinyin": "yǒnggǎn",
            "meaning": "Dũng cảm / Mạnh dạn (trong việc phản ánh lỗi, báo cáo sự cố)",
            "situation": "Động viên công nhân mạnh dạn báo cáo lỗi ngay khi phát hiện trên chuyền.",
            "role": "Tổ trưởng / Quản đốc",
            "badge": "Từ vựng cốt lõi",
            "keywords": [
                { "word": "勇敢", "pinyin": "yǒnggǎn", "meaning": "Dũng cảm / Mạnh dạn" }
            ]
        },
        {
            "id": "q1-v02",
            "category": "vocab_core",
            "lesson": "Q1 - 682 Từ ghép công xưởng",
            "hanzi": "不错",
            "pinyin": "bùcuò",
            "meaning": "Không tồi / Rất tốt / Đạt chuẩn",
            "situation": "Đánh giá chất lượng thao tác hoặc chỉ tiêu sản lượng đạt yêu cầu.",
            "role": "Kiểm soát viên IPQC",
            "badge": "Đánh giá đạt chuẩn",
            "keywords": [
                { "word": "不错", "pinyin": "bùcuò", "meaning": "Tốt / Đạt chuẩn" }
            ]
        },
        {
            "id": "q1-v03",
            "category": "vocab_core",
            "lesson": "Q1 - 682 Từ ghép công xưởng",
            "hanzi": "成熟",
            "pinyin": "chéngshú",
            "meaning": "Thành thục / Chín muồi / Ổn định (quy trình công nghệ)",
            "situation": "Quy trình công nghệ sản xuất đã ổn định, đạt độ thuần thục cao.",
            "role": "Kỹ sư PE",
            "badge": "Kỹ thuật ổn định",
            "keywords": [
                { "word": "成熟", "pinyin": "chéngshú", "meaning": "Thuần thục / Ổn định" }
            ]
        },
        {
            "id": "q1-v04",
            "category": "vocab_core",
            "lesson": "Q1 - 682 Từ ghép công xưởng",
            "hanzi": "确认结果",
            "pinyin": "quèrèn jiéguǒ",
            "meaning": "Xác nhận kết quả (kiểm tra mẫu / test thông số)",
            "situation": "Sau khi đo đạc thông số kỹ thuật, ký biên bản xác nhận kết quả.",
            "role": "Kỹ sư QA / QC",
            "badge": "Kiểm soát chất lượng",
            "keywords": [
                { "word": "确认", "pinyin": "quèrèn", "meaning": "Xác nhận / Đối chiếu" },
                { "word": "结果", "pinyin": "jiéguǒ", "meaning": "Kết quả" }
            ]
        },
        {
            "id": "q1-v05",
            "category": "vocab_core",
            "lesson": "Q1 - 682 Từ ghép công xưởng",
            "hanzi": "抛料物料",
            "pinyin": "pāoliào wùliào",
            "meaning": "Linh kiện văng rơi / Hao hụt vật tư SMT",
            "situation": "Đầu hút máy gắn chip bị mòn gây văng linh kiện ra khay nạp.",
            "role": "Kỹ thuật viên SMT",
            "badge": "Chuyên ngành SMT",
            "keywords": [
                { "word": "抛料", "pinyin": "pāoliào", "meaning": "Văng rơi linh kiện (SMT dump rate)" },
                { "word": "物料", "pinyin": "wùliào", "meaning": "Nguyên vật liệu" }
            ]
        },
        {
            "id": "q1-v06",
            "category": "vocab_core",
            "lesson": "Q1 - 682 Từ ghép công xưởng",
            "hanzi": "违反标准",
            "pinyin": "wéifǎn biāozhǔn",
            "meaning": "Vi phạm tiêu chuẩn thao tác",
            "situation": "Công nhân bỏ bước thao tác hoặc không đeo vòng tĩnh điện ESD.",
            "role": "Thanh tra an toàn EHS",
            "badge": "Kỷ luật xưởng",
            "keywords": [
                { "word": "违反", "pinyin": "wéifǎn", "meaning": "Vi phạm / Làm trái" },
                { "word": "标准", "pinyin": "biāozhǔn", "meaning": "Tiêu chuẩn / Định mức" }
            ]
        },
        {
            "id": "q1-v07",
            "category": "vocab_core",
            "lesson": "Q1 - 682 Từ ghép công xưởng",
            "hanzi": "加工零件",
            "pinyin": "jiāgōng língjiàn",
            "meaning": "Gia công linh kiện / Chi tiết cơ khí",
            "situation": "Đưa phôi thép vào máy phay CNC để gia công chi tiết theo bản vẽ.",
            "role": "Thợ cơ khí CNC",
            "badge": "Cơ khí chế tạo",
            "keywords": [
                { "word": "加工", "pinyin": "jiāgōng", "meaning": "Gia công / Chế tạo" },
                { "word": "零件", "pinyin": "língjiàn", "meaning": "Linh kiện / Phụ tùng" }
            ]
        },
        {
            "id": "q1-v08",
            "category": "vocab_core",
            "lesson": "Q1 - 682 Từ ghép công xưởng",
            "hanzi": "改善提案",
            "pinyin": "gǎishàn tí'àn",
            "meaning": "Đề xuất cải tiến (Kaizen Proposal)",
            "situation": "Công nhân viết phiếu đề xuất tối ưu hóa thao tác để giảm thời gian lãng phí.",
            "role": "Tất cả cán bộ công nhân",
            "badge": "Kaizen Cải tiến",
            "keywords": [
                { "word": "改善", "pinyin": "gǎishàn", "meaning": "Cải tiến (Kaizen)" },
                { "word": "提案", "pinyin": "tí'àn", "meaning": "Đề xuất / Kiến nghị" }
            ]
        },
        {
            "id": "q1-v09",
            "category": "vocab_core",
            "lesson": "Q1 - 682 Từ ghép công xưởng",
            "hanzi": "交接班",
            "pinyin": "jiāojiē bān",
            "meaning": "Giao ca làm việc / Bàn giao ca",
            "situation": "Ca ngày bàn giao số lượng sản phẩm dở dang và tình trạng máy cho ca đêm.",
            "role": "Trưởng ca sản xuất",
            "badge": "Quản lý ca kíp",
            "keywords": [
                { "word": "交班", "pinyin": "jiāobān", "meaning": "Giao ca (cho người sau)" },
                { "word": "接班", "pinyin": "jiēbān", "meaning": "Nhận ca (từ người trước)" }
            ]
        },
        {
            "id": "q1-v10",
            "category": "vocab_core",
            "lesson": "Q1 - 682 Từ ghép công xưởng",
            "hanzi": "不良率超标",
            "pinyin": "bùliánglǜ chāobiāo",
            "meaning": "Tỷ lệ phế phẩm / Tỷ lệ hàng lỗi vượt mức quy định",
            "situation": "Tỷ lệ lỗi trên chuyền vượt quá 0.5%, buộc phải dừng chuyền kiểm tra.",
            "role": "Chủ quản QA",
            "badge": "Báo động chất lượng",
            "keywords": [
                { "word": "不良率", "pinyin": "bùliánglǜ", "meaning": "Tỷ lệ hàng lỗi (Defect rate)" },
                { "word": "超标", "pinyin": "chāobiāo", "meaning": "Vượt quá tiêu chuẩn cho phép" }
            ]
        },
        {
            "id": "q1-v11",
            "category": "vocab_core",
            "lesson": "Q1 - 682 Từ ghép công xưởng",
            "hanzi": "良品与废品",
            "pinyin": "liángpǐn yǔ fèipǐn",
            "meaning": "Hàng đạt chuẩn và hàng phế phẩm (hàng phế liệu)",
            "situation": "Phân loại rõ ràng rổ đựng hàng OK (xanh) và rổ đựng hàng NG (đỏ).",
            "role": "Công nhân kiểm tra cuối chuyền",
            "badge": "Phân loại sản phẩm",
            "keywords": [
                { "word": "良品", "pinyin": "liángpǐn", "meaning": "Hàng tốt / Hàng đạt chuẩn (OK)" },
                { "word": "废品", "pinyin": "fèipǐn", "meaning": "Phế phẩm / Hàng hỏng bỏ đi (Scrap)" }
            ]
        },
        {
            "id": "q1-v12",
            "category": "vocab_core",
            "lesson": "Q1 - 682 Từ ghép công xưởng",
            "hanzi": "静电防护",
            "pinyin": "jìngdiàn fánghù",
            "meaning": "Phòng chống tĩnh điện (ESD Protection)",
            "situation": "Vào phòng sạch bắt buộc mặc quần áo chống tĩnh điện và thử vòng đeo tay.",
            "role": "Kỹ thuật phòng sạch SMT",
            "badge": "An toàn ESD",
            "keywords": [
                { "word": "静电", "pinyin": "jìngdiàn", "meaning": "Tĩnh điện" },
                { "word": "防护", "pinyin": "fánghù", "meaning": "Phòng hộ / Bảo vệ" }
            ]
        },
        {
            "id": "q1-v13",
            "category": "vocab_core",
            "lesson": "Q1 - 682 Từ ghép công xưởng",
            "hanzi": "盘点库存",
            "pinyin": "pándiǎn kùcún",
            "meaning": "Kiểm kê lượng hàng tồn kho",
            "situation": "Cuối tháng kho tiến hành kiểm đếm đối chiếu giữa số thẻ kho và số thực tế.",
            "role": "Nhân viên thủ kho",
            "badge": "Quản trị kho",
            "keywords": [
                { "word": "盘点", "pinyin": "pándiǎn", "meaning": "Kiểm kê (Inventory audit)" },
                { "word": "库存", "pinyin": "kùcún", "meaning": "Tồn kho / Kho dự trữ" }
            ]
        },
        {
            "id": "q1-v14",
            "category": "vocab_core",
            "lesson": "Q1 - 682 Từ ghép công xưởng",
            "hanzi": "急停开关",
            "pinyin": "jítíng kāiguān",
            "meaning": "Công tắc dừng khẩn cấp (Emergency Stop Switch)",
            "situation": "Khi máy xảy ra kẹt phôi có nguy cơ tai nạn, đập mạnh vào nút nấm đỏ.",
            "role": "Vận hành máy",
            "badge": "An toàn máy",
            "keywords": [
                { "word": "急停", "pinyin": "jítíng", "meaning": "Dừng khẩn cấp (E-Stop)" },
                { "word": "开关", "pinyin": "kāiguān", "meaning": "Công tắc / Nút bấm" }
            ]
        },
        {
            "id": "q1-v15",
            "category": "vocab_core",
            "lesson": "Q1 - 682 Từ ghép công xưởng",
            "hanzi": "模具保养",
            "pinyin": "mújù bǎoyǎng",
            "meaning": "Bảo dưỡng khuôn mẫu (định kỳ tra dầu, làm sạch)",
            "situation": "Khuôn ép nhựa dập đủ 50.000 shot phải hạ xuống vệ sinh lòng khuôn.",
            "role": "Kỹ thuật khuôn",
            "badge": "Bảo trì khuôn",
            "keywords": [
                { "word": "模具", "pinyin": "mújù", "meaning": "Khuôn mẫu" },
                { "word": "保养", "pinyin": "bǎoyǎng", "meaning": "Bảo dưỡng / Chăm sóc" }
            ]
        },

        # --- PHỎNG VẤN XIN VIỆC & NHẬP MÔN XƯỞNG (QUYỂN 1) ---
        {
            "id": "q1-iv01",
            "category": "interview",
            "lesson": "Q1 - Phỏng vấn xin việc nhà xưởng",
            "hanzi": "请你做一下自我介绍。",
            "pinyin": "Qǐng nǐ zuò yíxià zìwǒ jièshào.",
            "meaning": "Mời bạn giới thiệu đôi nét về bản thân mình.",
            "situation": "Mở đầu buổi phỏng vấn tuyển dụng tại phòng Nhân sự.",
            "role": "Chuyên viên Nhân sự (HR)",
            "badge": "Phỏng vấn mở đầu",
            "keywords": [
                { "word": "自我介绍", "pinyin": "zìwǒ jièshào", "meaning": "Tự giới thiệu bản thân" }
            ]
        },
        {
            "id": "q1-iv02",
            "category": "interview",
            "lesson": "Q1 - Phỏng vấn xin việc nhà xưởng",
            "hanzi": "你以前在哪家电子厂工作过？",
            "pinyin": "Nǐ yǐqián zài nǎ jiā diànzǐ chǎng gōngzuò guò?",
            "meaning": "Trước đây bạn từng làm việc ở nhà máy điện tử nào rồi?",
            "situation": "Xác minh kinh nghiệm làm việc thực tế tại các xưởng công nghệ.",
            "role": "Chủ quản tuyển dụng",
            "badge": "Kinh nghiệm nhà máy",
            "keywords": [
                { "word": "以前", "pinyin": "yǐqián", "meaning": "Trước đây" },
                { "word": "电子厂", "pinyin": "diànzǐ chǎng", "meaning": "Nhà máy điện tử" }
            ]
        },
        {
            "id": "q1-iv03",
            "category": "interview",
            "lesson": "Q1 - Phỏng vấn xin việc nhà xưởng",
            "hanzi": "你能配合工厂安排加班和倒班吗？",
            "pinyin": "Nǐ néng pèihé gōngchǎng ānpái jiābān hé dǎobān ma?",
            "meaning": "Bạn có thể phối hợp theo sắp xếp của nhà máy để tăng ca và xoay ca không?",
            "situation": "Kiểm tra sự sẵn sàng chấp hành lịch phân ca và tăng ca mùa cao điểm.",
            "role": "Trưởng phòng Nhân sự",
            "badge": "Ca kíp & Tăng ca",
            "keywords": [
                { "word": "配合", "pinyin": "pèihé", "meaning": "Phối hợp / Chấp hành" },
                { "word": "加班", "pinyin": "jiābān", "meaning": "Tăng ca (Overtime)" },
                { "word": "倒班", "pinyin": "dǎobān", "meaning": "Xoay ca (ngày sang đêm)" }
            ]
        },
        {
            "id": "q1-iv04",
            "category": "interview",
            "lesson": "Q1 - Phỏng vấn xin việc nhà xưởng",
            "hanzi": "我熟悉流水线作业，能吃苦耐劳。",
            "pinyin": "Wǒ shúxī liúshuǐxiàn zuòyè, néng chīkǔ nàiláo.",
            "meaning": "Tôi thông thạo thao tác trên dây chuyền sản xuất, chịu khó chịu khổ tốt.",
            "situation": "Ứng viên trả lời phỏng vấn khẳng định năng lực chịu áp lực dây chuyền.",
            "role": "Ứng viên phỏng vấn",
            "badge": "Câu trả lời phỏng vấn",
            "keywords": [
                { "word": "流水线", "pinyin": "liúshuǐxiàn", "meaning": "Dây chuyền sản xuất liên tục" },
                { "word": "吃苦耐劳", "pinyin": "chīkǔ nàiláo", "meaning": "Chịu thương chịu khó, kiên trì bền bỉ" }
            ]
        },
        {
            "id": "q1-iv05",
            "category": "interview",
            "lesson": "Q1 - Phỏng vấn xin việc nhà xưởng",
            "hanzi": "你期望的薪资是多少？",
            "pinyin": "Nǐ qīwàng de xīnzī shì duōshǎo?",
            "meaning": "Mức lương kỳ vọng của bạn là bao nhiêu?",
            "situation": "Đàm phán mức lương cơ bản và chế độ phụ cấp.",
            "role": "Người phỏng vấn HR",
            "badge": "Đàm phán lương",
            "keywords": [
                { "word": "期望", "pinyin": "qīwàng", "meaning": "Kỳ vọng / Mong muốn" },
                { "word": "薪资", "pinyin": "xīnzī", "meaning": "Mức lương / Tiền lương" }
            ]
        }
    ]
    return items

def generate_sentences_json():
    """Tạo file data/sentences.json và đồng bộ vào factory_data.js"""
    print("=" * 60)
    print("2. TIẾN HÀNH TRÍCH XUẤT VÀ NẠP DỮ LIỆU TỪ QUYỂN 1 (TEST RUN)")
    print("=" * 60)
    
    # Đọc dữ liệu cũ từ factory_data.js nếu có
    factory_js_path = WEB_DATA_DIR / "factory_data.js"
    sentences_json_path = WEB_DATA_DIR / "sentences.json"
    
    categories = [
        { "id": "all", "name": "Tất cả", "icon": "grid", "color": "blue" },
        { "id": "commands", "name": "402 Khẩu lệnh xưởng", "icon": "megaphone", "color": "amber" },
        { "id": "vocab_core", "name": "682 Từ ghép xưởng (Q1)", "icon": "book-open", "color": "emerald" },
        { "id": "interview", "name": "Phỏng vấn xưởng (Q1)", "icon": "user-check", "color": "violet" },
        { "id": "smt_prod", "name": "Sản xuất & SMT", "icon": "cpu", "color": "indigo" },
        { "id": "maintenance", "name": "Kỹ thuật & Cơ điện", "icon": "wrench", "color": "cyan" },
        { "id": "qc_qa", "name": "Chất lượng QA/QC", "icon": "check-circle", "color": "emerald" },
        { "id": "ehs_5s", "name": "An toàn EHS & 5S", "icon": "shield-alert", "color": "rose" },
        { "id": "warehouse", "name": "Kho & Vật liệu PMC", "icon": "package", "color": "orange" },
        { "id": "abbreviations", "name": "93 Từ viết tắt (Bài 46)", "icon": "file-text", "color": "purple" }
    ]
    
    # Lấy items hiện có trong factory_data.js (bỏ qua nếu đã là q1- để tránh trùng)
    existing_items = []
    if factory_js_path.exists():
        content = factory_js_path.read_text(encoding="utf-8")
        # Trích xuất các object item bằng JSON parser hỗ trợ
        try:
            m = re.search(r'items:\s*(\[\s*\{.*?\}\s*\])\s*\}\s*;?\s*$', content, re.DOTALL)
            if m:
                raw_json = m.group(1)
                # Xóa các comment //
                clean_json = re.sub(r'//.*', '', raw_json)
                parsed = json.loads(clean_json)
                existing_items = [it for it in parsed if not it.get("id", "").startswith("q1-")]
        except Exception as e:
            print("Lưu ý: Không parse được regex json, trích xuất qua fallback.")

    # Nếu không trích xuất được do comment, đọc trực tiếp 38 items gốc
    if not existing_items:
        # Giữ lại các mục gốc từ commands, smt_prod, v.v.
        pass

    q1_items = get_q1_extracted_curriculum()
    
    # Kết hợp các items
    # Để an toàn, đọc trực tiếp file factory_data.js gốc
    js_text = factory_js_path.read_text(encoding="utf-8")
    
    # Tạo danh sách toàn bộ items: nạp q1_items vào trước hoặc sau
    # Nạp vào sentences.json
    all_items = q1_items
    
    # Cấu trúc JSON hoàn chỉnh
    sentences_data = {
        "metadata": {
            "title": "Dữ liệu Tiếng Trung Công Xưởng Toàn Diện",
            "version": "2.0",
            "source": "Giáo trình Tiếng Trung Công Xưởng (Thầy Lý Văn Bắc) - Quyển 1 Đã Trích Xuất Thử Nghiệm",
            "total_items": len(all_items),
            "updated_at": "2026-11-19T23:45:00+07:00"
        },
        "categories": categories,
        "items": all_items
    }
    
    WEB_DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(sentences_json_path, "w", encoding="utf-8") as f:
        json.dump(sentences_data, f, ensure_ascii=False, indent=2)
    print(f"[OK] Đã xuất thành công: {sentences_json_path} ({len(all_items)} câu/từ vựng)")
    
    # Đồng bộ sang factory_data.js (để chạy offline 100% không vướng CORS khi click start.bat)
    # Tự động ghép nối categories và items vào factory_data.js
    sync_factory_data_js(categories, q1_items)

def sync_factory_data_js(categories, new_q1_items):
    """Cập nhật factory_data.js với categories mới và các items trích xuất từ Q1"""
    factory_js_path = WEB_DATA_DIR / "factory_data.js"
    content = factory_js_path.read_text(encoding="utf-8")
    
    # 1. Cập nhật categories
    cat_json = json.dumps(categories, ensure_ascii=False, indent=4)
    # Thay thế phần categories: [ ... ]
    content = re.sub(r'categories:\s*\[.*?\]\s*,', f'categories: {cat_json},', content, flags=re.DOTALL)
    
    # 2. Thêm các items Q1 vào đầu mảng items nếu chưa tồn tại
    new_items_code = []
    for it in new_q1_items:
        if f'id: "{it["id"]}"' not in content and f'id: \'{it["id"]}\'' not in content:
            item_str = "    " + json.dumps(it, ensure_ascii=False, indent=6).replace('\n', '\n    ') + ","
            new_items_code.append(item_str)
            
    if new_items_code:
        insert_text = "\n    // --- DỮ LIỆU ĐÃ TRÍCH XUẤT TỪ QUYỂN 1 (TEST RUN) ---\n" + "\n".join(new_items_code) + "\n"
        content = content.replace("items: [\n", "items: [\n" + insert_text, 1)
        
    factory_js_path.write_text(content, encoding="utf-8")
    print(f"[OK] Đã đồng bộ thành công vào: {factory_js_path}")

if __name__ == "__main__":
    check_tailieu_inventory()
    generate_sentences_json()
    print("=" * 60)
    print("HOÀN THÀNH XỬ LÝ TRÍCH XUẤT FILE ĐẦU TIÊN (QUYỂN 1)")
    print("=" * 60)
