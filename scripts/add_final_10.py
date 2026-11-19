# -*- coding: utf-8 -*-
import json

path_json = r"C:\Users\V03031\.gemini\antigravity\scratch\hoctiengtrung\web\data\sentences.json"
path_js = r"C:\Users\V03031\.gemini\antigravity\scratch\hoctiengtrung\web\data\factory_data.js"

with open(path_json, "r", encoding="utf-8") as f:
    data = json.load(f)

extra_10 = [
    {
        "id": "tool_011",
        "lesson": "Dụng cụ cầm tay & Thiết bị",
        "category": "tools_molds",
        "role": "Kỹ thuật viên",
        "hanzi": "扭力扳手 - Cờ lê cân lực (Cờ lê lực)",
        "pinyin": "Niǔlì bānshou",
        "vietnamese": "Cờ lê cân lực kiểm soát lực siết bu lông chính xác",
        "context": "Siết ốc theo đúng thông số Newton-mét",
        "situation": "Dùng cờ lê lực siết ốc vỏ động cơ",
        "badge": "Cân lực",
        "keywords": [{"word": "扭力", "pinyin": "niǔlì", "meaning": "lực vặn, mô-men xoắn"}]
    },
    {
        "id": "tool_012",
        "lesson": "Dụng cụ cầm tay & Thiết bị",
        "category": "tools_molds",
        "role": "Nhân viên KCS",
        "hanzi": "千分尺 - Panme đo độ dày chính xác cao",
        "pinyin": "Qiānfēnchǐ",
        "vietnamese": "Thước đo panme độ chính xác một phần nghìn milimét (micromet)",
        "context": "Đo chiều dày màng mỏng và đường kính dây kim loại",
        "situation": "Đo chiều dày lá đồng bo mạch",
        "badge": "Panme",
        "keywords": [{"word": "千分尺", "pinyin": "qiānfēnchǐ", "meaning": "thước panme"}]
    },
    {
        "id": "ehs_011",
        "lesson": "An toàn lao động & 5S",
        "category": "ehs_5s",
        "role": "Cán bộ phòng sạch",
        "hanzi": "进入无尘室前必须先穿好无尘服并在风淋室吹风三十秒。",
        "pinyin": "Jìnrù wúchénshì qián bìxū xiān chuānhǎo wúchénfú bìng zài fēnglínshì chuīfēng sānshí miǎo.",
        "vietnamese": "Trước khi vào phòng sạch bắt buộc phải mặc áo phòng sạch và thổi bụi tại buồng tắm khí ba mươi giây.",
        "context": "Quy tắc phòng sạch (Cleanroom)",
        "situation": "Quy trình khử bụi trước khi vào xưởng bán dẫn",
        "badge": "Phòng sạch",
        "keywords": [{"word": "无尘室", "pinyin": "wúchénshì", "meaning": "phòng sạch (cleanroom)"}, {"word": "风淋室", "pinyin": "fēnglínshì", "meaning": "buồng tắm khí (air shower)"}]
    },
    {
        "id": "mt_021",
        "lesson": "Cơ điện & Bảo dưỡng máy",
        "category": "maintenance",
        "role": "Thợ bảo trì",
        "hanzi": "空压机油位过低，需要停机加注专用润滑油。",
        "pinyin": "Kōngyājī yóuwèi guòdī, xūyào tíngjī jiāzhù zhuānyòng rùnhuáyóu.",
        "vietnamese": "Mức dầu máy nén khí quá thấp, cần phải dừng máy để châm thêm dầu bôi trơn chuyên dụng.",
        "context": "Bảo dưỡng trạm khí nén trung tâm",
        "situation": "Cảnh báo mức dầu máy nén khí tụt",
        "badge": "Máy nén khí",
        "keywords": [{"word": "空压机", "pinyin": "kōngyājī", "meaning": "máy nén khí (air compressor)"}, {"word": "油位", "pinyin": "yóuwèi", "meaning": "mức dầu"}]
    },
    {
        "id": "qc_016",
        "lesson": "Kiểm định chất lượng KCS",
        "category": "qc_qa",
        "role": "Kỹ sư QA",
        "hanzi": "新设备调试完毕，双方签字确认设备验收报告。",
        "pinyin": "Xīn shèbèi tiáoshì wánbì, shuāngfāng qiānzì quèrèn shèbèi yànshōu bàogào.",
        "vietnamese": "Thiết bị mới đã căn chỉnh hoàn tất, hai bên ký tên xác nhận biên bản nghiệm thu thiết bị.",
        "context": "Nghiệm thu bàn giao máy mới",
        "situation": "Ký bàn giao sau khi chạy thử máy đạt công suất",
        "badge": "Nghiệm thu",
        "keywords": [{"word": "调试", "pinyin": "tiáoshì", "meaning": "chạy thử, căn chỉnh tinh"}, {"word": "验收报告", "pinyin": "yànshōu bàogào", "meaning": "biên bản nghiệm thu bàn giao"}]
    },
    {
        "id": "smt_021",
        "lesson": "Dây chuyền SMT & Lắp ráp",
        "category": "smt_prod",
        "role": "Công nhân lắp ráp",
        "hanzi": "贴保护膜时要用压轮压平，不能留下气泡。",
        "pinyin": "Tiē bǎohùmó shí yào yòng yālún yāpíng, bùnéng liúxià qìpào.",
        "vietnamese": "Khi dán màng bảo vệ phải dùng con lăn miết phẳng, không được để lại bọt khí.",
        "context": "Dán màng bảo vệ bề mặt",
        "situation": "Thao tác dán màng màn hình",
        "badge": "Dán màng",
        "keywords": [{"word": "保护膜", "pinyin": "bǎohùmó", "meaning": "màng bảo vệ"}, {"word": "气泡", "pinyin": "qìpào", "meaning": "bọt khí"}]
    },
    {
        "id": "mt_022",
        "lesson": "Cơ điện & Bảo dưỡng máy",
        "category": "maintenance",
        "role": "Kỹ sư quang học",
        "hanzi": "激光切割机光路偏移，重新校准聚焦镜。",
        "pinyin": "Jīguāng qiēgējī guānglù piānyí, chóngxīn jiàozhǔn jùjiāojìng.",
        "vietnamese": "Tia máy cắt laser bị lệch đường truyền quang, hãy hiệu chuẩn lại thấu kính hội tụ.",
        "context": "Căn chỉnh máy cắt laser",
        "situation": "Vết cắt kim loại bị vát do lệch quang học",
        "badge": "Laser",
        "keywords": [{"word": "激光", "pinyin": "jīguāng", "meaning": "tia laser"}, {"word": "聚焦镜", "pinyin": "jùjiāojìng", "meaning": "thấu kính hội tụ"}]
    },
    {
        "id": "wh_011",
        "lesson": "Kho vận & Quản lý kho",
        "category": "warehouse",
        "role": "Thủ kho",
        "hanzi": "借用工具必须登记在工具借还登记簿上。",
        "pinyin": "Jièyòng gōngjù bìxū dēngjì zài gōngjù jièhuán dēngjìbù shàng.",
        "vietnamese": "Mượn dụng cụ bắt buộc phải đăng ký vào sổ theo dõi mượn trả dụng cụ của kho.",
        "context": "Quy trình quản lý mượn đồ nghề",
        "situation": "Ghi tên và ngày mượn máy khoan cầm tay",
        "badge": "Mượn dụng cụ",
        "keywords": [{"word": "借用", "pinyin": "jièyòng", "meaning": "mượn dùng"}, {"word": "登记簿", "pinyin": "dēngjìbù", "meaning": "sổ đăng ký, sổ ghi chép"}]
    },
    {
        "id": "qc_017",
        "lesson": "Kiểm định chất lượng KCS",
        "category": "qc_qa",
        "role": "Kỹ sư SQE",
        "hanzi": "下周安排对供应商进行年度质量体系审核。",
        "pinyin": "Xià zhōu ānpái duì gōngyìngshāng jìnxíng niándù zhìliàng tǐxì shěnhé.",
        "vietnamese": "Tuần sau sắp xếp tiến hành đánh giá audit hệ thống chất lượng hàng năm đối với nhà cung cấp.",
        "context": "Đánh giá nhà cung ứng (SQE audit)",
        "situation": "Đến nhà máy nhà cung cấp kiểm tra quy trình",
        "badge": "Đánh giá NCC",
        "keywords": [{"word": "供应商", "pinyin": "gōngyìngshāng", "meaning": "nhà cung cấp"}, {"word": "审核", "pinyin": "shěnhé", "meaning": "đánh giá, kiểm toán (audit)"}]
    },
    {
        "id": "cmd_041",
        "lesson": "Khẩu lệnh nóng tại xưởng",
        "category": "commands",
        "role": "Quản đốc xưởng",
        "hanzi": "安全第一，预防为主，综合治理！",
        "pinyin": "Ānquán dì-yī, yùfáng wéizhǔ, zōnghé zhìlǐ!",
        "vietnamese": "An toàn là số một, phòng ngừa là then chốt, quản lý tổng thể toàn diện!",
        "context": "Khẩu hiệu an toàn kinh điển tại mọi nhà máy Trung Quốc",
        "situation": "Khẩu hiệu treo tại cổng chính vào các phân xưởng",
        "badge": "Khẩu hiệu",
        "keywords": [{"word": "安全第一", "pinyin": "ānquán dì-yī", "meaning": "an toàn là số một"}, {"word": "预防为主", "pinyin": "yùfáng wéizhǔ", "meaning": "phòng ngừa là chính"}]
    }
]

existing_ids = set(i["id"] for i in data["items"])
for it in extra_10:
    if it["id"] not in existing_ids:
        data["items"].append(it)
        existing_ids.add(it["id"])

data["metadata"]["totalItems"] = len(data["items"])

with open(path_json, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

js_content = "// Tiếng Trung Công Xưởng Thông Minh - Tự động đồng bộ\nwindow.FACTORY_DATA = " + json.dumps(data, ensure_ascii=False, indent=2) + ";\n"
with open(path_js, "w", encoding="utf-8") as f:
    f.write(js_content)

print(f"HOÀN THÀNH XUẤT SẮC! TỔNG SỐ MỤC CHÍNH THỨC: {len(data['items'])}")
