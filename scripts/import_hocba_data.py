# -*- coding: utf-8 -*-
import json
import re
from datetime import datetime
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_TABLES_PATH = PROJECT_DIR / "tailieu" / "hocba_tables.json"
LEGACY_TABLES_PATH = Path(r"C:\Users\V03031\.gemini\antigravity\brain\a1570103-1a38-40ff-a71b-dd8417f683fb\scratch\hocba_tables.json")
TABLES_PATH = DEFAULT_TABLES_PATH if DEFAULT_TABLES_PATH.exists() else LEGACY_TABLES_PATH
SENTENCES_JSON_PATH = PROJECT_DIR / "web" / "data" / "sentences.json"
FACTORY_DATA_JS_PATH = PROJECT_DIR / "web" / "data" / "factory_data.js"

# Ánh xạ từng bảng từ hoc-ba.edu.vn vào đúng phân hệ nghiệp vụ trong Web App
TABLE_CONFIG = {
    0:  ("vocab_core",  "Từ vựng: Các loại công xưởng",      "Loại nhà xưởng",     "Từ vựng phân xưởng",       "Phân loại các xưởng và nhà máy sản xuất"),
    1:  ("departments", "Từ vựng: Chức vụ công xưởng",       "Chức vụ xưởng",      "Nhân sự nhà máy",          "Chức danh, cấp bậc quản lý và công nhân trong xưởng"),
    2:  ("salary_hr",   "Từ vựng: Chế độ & Lương thưởng",    "Lương & Chế độ",     "Nhân sự & Tiền lương",     "Chế độ đãi ngộ, phụ cấp, bảo hiểm và lương thưởng"),
    3:  ("departments", "Từ vựng: Các phòng ban xưởng",      "Phòng ban",          "Tổ chức nhà máy",          "Tên các bộ phận, phòng ban nghiệp vụ trong nhà máy"),
    4:  ("tools_molds", "Từ vựng: Thiết bị & Máy móc",       "Thiết bị & Máy",     "Kỹ thuật & Vận hành",      "Máy móc, dụng cụ, linh kiện và phụ tùng cơ điện"),
    5:  ("vocab_core",  "Từ vựng: Ngành điện tử - gia dụng", "Ngành điện tử",      "Sản xuất công nghiệp",     "Từ vựng thiết bị điện, điện tử và gia dụng"),
    6:  ("vocab_core",  "Từ vựng: Ngành sản xuất giày da",   "Ngành giày da",      "Công nhân xưởng giày",     "Từ vựng chuyên ngành sản xuất, gia công giày dép"),
    7:  ("vocab_core",  "Từ vựng: Ngành may mặc",            "Ngành may mặc",      "Công nhân xưởng may",      "Từ vựng công đoạn cắt, may, là ủi và hoàn thiện"),
    10: ("commands",    "Mẫu câu: Giao tiếp cơ bản xưởng",   "Giao tiếp xưởng",    "Công nhân / Tổ trưởng",    "Mẫu câu giao tiếp thông dụng hằng ngày trong nhà xưởng"),
    11: ("salary_hr",   "Mẫu câu: Xin nghỉ phép",            "Xin nghỉ phép",      "Nhân viên / Quản lý",      "Mẫu câu xin nghỉ ốm, nghỉ phép năm, nghỉ việc riêng"),
    12: ("salary_hr",   "Mẫu câu: Xin đến muộn",             "Xin đi muộn",        "Nhân viên / Quản lý",      "Mẫu câu báo cáo lý do và xin phép đến trễ ca làm"),
    13: ("maintenance", "Mẫu câu: Xử lý sự cố máy móc",     "Báo hỏng máy",       "Công nhân / Kỹ thuật",     "Mẫu câu báo lỗi đột xuất, máy dừng, yêu cầu sửa chữa"),
    14: ("qc_qa",       "Mẫu câu: Kiểm tra chất lượng",      "Kiểm tra KCS",       "Nhân viên QC / KCS",       "Mẫu câu kiểm định lô hàng, báo lỗi và phân loại hàng NG"),
    15: ("commands",    "Mẫu câu: Phối hợp & Bàn giao ca",   "Bàn giao ca",        "Công nhân giao/nhận ca",   "Mẫu câu trao đổi tiến độ, số lượng và tồn đọng khi đổi ca"),
    16: ("commands",    "Mẫu câu: Nhận chỉ thị công việc",   "Nhận chỉ thị",       "Công nhân / Tổ trưởng",    "Mẫu câu tiếp nhận yêu cầu, xác nhận tiến độ và phản hồi"),
    18: ("commands",    "Hội thoại 4.1: Giao việc (Đoạn 1)", "Hội thoại giao việc",  "Quản lý / Nhân viên",    "Họp đầu ca giao chỉ tiêu sản xuất và kiểm tra máy"),
    19: ("commands",    "Hội thoại 4.1: Giao việc (Đoạn 2)", "Hội thoại giao việc",  "Quản lý / Nhân viên",    "Thông báo điều chỉnh gấp kế hoạch sản xuất sang mã hàng B"),
    20: ("salary_hr",   "Hội thoại 4.2: Xin nghỉ phép (Đ1)", "Hội thoại nghỉ phép",  "Nhân viên / Quản lý",    "Xin nghỉ phép ốm một ngày và hẹn quay lại làm việc"),
    21: ("salary_hr",   "Hội thoại 4.2: Xin nghỉ phép (Đ2)", "Hội thoại nghỉ phép",  "Nhân viên / Quản lý",    "Xin nghỉ 2 ngày giải quyết việc gia đình và bàn giao việc"),
    22: ("salary_hr",   "Hội thoại 4.2: Xin nghỉ phép (Đ3)", "Hội thoại nghỉ phép",  "Nhân viên / Quản lý",    "Xin nghỉ nửa ngày buổi chiều đi xử lý giấy tờ cá nhân"),
    23: ("salary_hr",   "Hội thoại 4.3: Xin tăng lương (Đ1)","Hội thoại tăng lương", "Nhân viên / Quản lý",    "Đề xuất trao đổi đánh giá hiệu suất và tăng mức lương"),
    24: ("salary_hr",   "Hội thoại 4.3: Xin tăng lương (Đ2)","Hội thoại tăng lương", "Nhân viên / Quản lý",    "Báo cáo thành tích hoàn thành vượt tiến độ để đề nghị thưởng"),
    25: ("salary_hr",   "Hội thoại 4.3: Gia hạn hợp đồng",   "Hội thoại hợp đồng",   "Nhân viên / Quản lý",    "Trao đổi trước về việc tái ký hợp đồng và phúc lợi"),
    26: ("commands",    "Hội thoại 4.4: Bàn giao ca (Đ1)",   "Hội thoại giao ca",    "Công nhân đổi ca",       "Bàn giao sổ ghi chép sản xuất và nguyên liệu còn lại"),
    27: ("commands",    "Hội thoại 4.4: Bàn giao ca (Đ2)",   "Hội thoại giao ca",    "Công nhân đổi ca",       "Kiểm tra tình trạng thiết bị bất thường khi giao ca"),
    28: ("commands",    "Hội thoại 4.4: Bàn giao ca (Đ3)",   "Hội thoại giao ca",    "Công nhân đổi ca",       "Bàn giao sản lượng đang làm dở (900/1200) cho ca sau"),
    29: ("maintenance", "Hội thoại 4.5: Kiểm tra máy (Đ1)",  "Hội thoại kiểm máy",   "Công nhân / Quản lý",    "Phát hiện tiếng ồn và rung bất thường khi máy đang chạy"),
    30: ("maintenance", "Hội thoại 4.5: Kiểm tra máy (Đ2)",  "Hội thoại kiểm máy",   "Kỹ thuật / Quản lý",     "Kiểm tra định kỳ, thay dầu và kiểm tra linh kiện hao mòn"),
    31: ("maintenance", "Hội thoại 4.6: Báo lỗi máy (Đ1)",   "Hội thoại báo lỗi",    "Công nhân / Quản lý",    "Báo khẩn cấp máy dừng đột ngột và gọi kỹ thuật xử lý"),
    32: ("maintenance", "Hội thoại 4.6: Báo lỗi máy (Đ2)",   "Hội thoại báo lỗi",    "Công nhân / Quản lý",    "Máy mất nguồn báo lỗi hệ thống, chờ thợ điện kiểm tra"),
    33: ("qc_qa",       "Hội thoại 4.7: Kiểm tra CL (Đ1)",   "Hội thoại KCS",        "Quản lý / QC",           "Báo cáo lô hàng hoàn thành nhưng bị lỗi ngoại quan trầy xước"),
    34: ("qc_qa",       "Hội thoại 4.7: Kiểm tra CL (Đ2)",   "Hội thoại KCS",        "Quản lý / QC",           "Trao đổi kết quả kiểm tra mẫu và cách ly xử lý hàng lỗi"),
    35: ("qc_qa",       "Hội thoại 4.7: Kiểm tra CL (Đ3)",   "Hội thoại KCS",        "Quản lý / QC",           "Xem báo cáo kiểm nghiệm phát hiện lỗi kích thước không đạt"),
}


def extract_zh(s):
    return "".join(re.findall(r"[\u4e00-\u9fff]", s or ""))


def clean_pinyin(p, hanzi):
    p = (p or "").strip().strip("/").strip()
    if not p:
        return ""
    if hanzi.endswith("？") or hanzi.endswith("?"):
        if not p.endswith("?"):
            p = p.rstrip(".!") + "?"
    elif hanzi.endswith("！") or hanzi.endswith("!"):
        if not p.endswith("!"):
            p = p.rstrip(".?") + "!"
    elif hanzi.endswith("。"):
        if not p.endswith((".", "?", "!")):
            p = p + "."
    return p


def resolve_dialogue_roles(rows):
    role_a = "Người A"
    role_b = "Người B"
    for r in rows[1:]:
        tag = r[0].strip()
        if tag.startswith("A") and "(" in tag:
            role_a = tag.split("(", 1)[1].rstrip(")").strip().capitalize()
        elif tag.startswith("B") and "(" in tag:
            role_b = tag.split("(", 1)[1].rstrip(")").strip().capitalize()
    return role_a, role_b


def main():
    tables = json.loads(TABLES_PATH.read_text(encoding="utf-8"))
    data = json.loads(SENTENCES_JSON_PATH.read_text(encoding="utf-8"))

    existing_items = data.get("items", [])
    existing_ids = {it["id"] for it in existing_items}
    existing_zh = {extract_zh(it.get("hanzi", "")) for it in existing_items if extract_zh(it.get("hanzi", ""))}
    existing_kw = {
        extract_zh(kw.get("word", ""))
        for it in existing_items
        for kw in it.get("keywords", [])
        if extract_zh(kw.get("word", ""))
    }

    print(f"Hiện có trong thư viện: {len(existing_items)} mục")

    seen_in_page = set()
    new_items = []
    v_cnt, s_cnt, d_cnt = 0, 0, 0
    skipped_existing = 0
    skipped_internal = 0

    for t in tables:
        idx = t["table_idx"]
        if idx not in TABLE_CONFIG:
            continue
        cat, lesson, badge, default_role, base_context = TABLE_CONFIG[idx]
        rows = t["rows"]
        if len(rows) < 2:
            continue

        is_vocab = idx < 10
        is_dialogue = idx >= 18
        role_a, role_b = resolve_dialogue_roles(rows) if is_dialogue else (default_role, default_role)
        total_turns = len(rows) - 1

        for turn_idx, r in enumerate(rows[1:], 1):
            if len(r) < 4:
                continue
            col0, hanzi, pinyin_raw, meaning = [c.strip() for c in r[:4]]
            zh = extract_zh(hanzi)
            if not zh:
                continue

            if zh in seen_in_page:
                skipped_internal += 1
                continue
            seen_in_page.add(zh)

            if zh in existing_zh or (is_vocab and zh in existing_kw):
                skipped_existing += 1
                continue

            pinyin = clean_pinyin(pinyin_raw, hanzi)

            if is_vocab:
                v_cnt += 1
                item_id = f"hb_v{v_cnt:03d}"
                role = default_role
                situation = f"{base_context}"
            elif is_dialogue:
                d_cnt += 1
                item_id = f"hb_d{d_cnt:03d}"
                if col0.startswith("A"):
                    role = role_a if role_a != "Người A" else default_role
                elif col0.startswith("B"):
                    role = role_b if role_b != "Người B" else default_role
                else:
                    role = default_role
                situation = f"Lượt {turn_idx}/{total_turns} ({col0}): {base_context}"
            else:
                s_cnt += 1
                item_id = f"hb_s{s_cnt:03d}"
                role = default_role
                situation = f"{base_context}"

            while item_id in existing_ids:
                item_id += "_x"
            existing_ids.add(item_id)

            new_items.append({
                "id": item_id,
                "lesson": lesson,
                "category": cat,
                "role": role,
                "hanzi": hanzi,
                "pinyin": pinyin,
                "vietnamese": meaning,
                "meaning": meaning,
                "context": base_context,
                "situation": situation,
                "badge": badge,
                "keywords": []
            })

    existing_items.extend(new_items)
    total_count = len(existing_items)

    data["items"] = existing_items
    data["metadata"]["total_items"] = total_count
    data["metadata"]["totalItems"] = total_count
    data["metadata"]["version"] = "6.0"
    data["metadata"]["updated_at"] = datetime.now().isoformat()
    data["metadata"]["source"] = "Giáo trình Tiếng Trung Công Xưởng (Lý Văn Bắc) + Học Bá Education (Bổ sung từ vựng & hội thoại thực chiến)"

    SENTENCES_JSON_PATH.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    js_content = "// Tiếng Trung Công Xưởng Thông Minh - Tự động đồng bộ chuẩn hóa\nwindow.FACTORY_DATA = " + json.dumps(data, ensure_ascii=False, indent=2) + ";\n"
    FACTORY_DATA_JS_PATH.write_text(js_content, encoding="utf-8")

    print(f"Đã lọc bỏ trùng trong trang: {skipped_internal} | Trùng đã có sẵn: {skipped_existing}")
    print(f"Đã thêm MỚI: {len(new_items)} mục (Từ vựng: {v_cnt}, Mẫu câu: {s_cnt}, Hội thoại: {d_cnt})")
    print(f"Tổng quy mô thư viện hiện tại: {total_count} mục")


if __name__ == "__main__":
    main()
