# -*- coding: utf-8 -*-
"""
Bổ sung đợt 3: Đưa tổng số mục vượt mốc 250 (đạt 252 mục) với đầy đủ
thuật ngữ kỹ thuật cao cấp, thủ tục xưởng, phiếu ra cổng, BOM, WIP, ECO, Wave soldering...
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SENTENCES_JSON_PATH = os.path.join(BASE_DIR, "web", "data", "sentences.json")
FACTORY_DATA_JS_PATH = os.path.join(BASE_DIR, "web", "data", "factory_data.js")

def expand_part3():
    with open(SENTENCES_JSON_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    existing_items = data.get("items", [])

    final_batch = [
        # --- THỦ TỤC RA CỔNG & HÀNH CHÍNH XƯỞNG (salary_hr) ---
        {
            "id": "hr_011",
            "lesson": "Thủ tục hành chính xưởng",
            "category": "salary_hr",
            "role": "Công nhân",
            "hanzi": "我身体不舒服需要去医务室，请主管批一张出门条。",
            "pinyin": "Wǒ shēntǐ bù shūfu xūyào qù yīwùshì, qǐng zhǔguǎn pī yì zhāng chūméntiáo.",
            "vietnamese": "Tôi thấy trong người không khỏe cần đến phòng y tế, xin chủ quản duyệt một phiếu ra cổng.",
            "context": "Xin ra cổng trong giờ làm việc",
            "situation": "Trình phiếu cho bảo vệ khi ra khỏi cổng xưởng",
            "badge": "Ra cổng",
            "keywords": [{"word": "医务室", "pinyin": "yīwùshì", "meaning": "phòng y tế xưởng"}, {"word": "出门条", "pinyin": "chūméntiáo", "meaning": "phiếu ra cổng"}]
        },
        {
            "id": "hr_012",
            "lesson": "Thủ tục hành chính xưởng",
            "category": "salary_hr",
            "role": "Công nhân",
            "hanzi": "我的厂牌不小心弄丢了，在哪里补办？",
            "pinyin": "Wǒ de chǎngpái bù xiǎoxīn nòngdiū le, zài nǎlǐ bǔbàn?",
            "vietnamese": "Thẻ nhân viên của tôi chẳng may làm mất rồi, phải làm lại ở đâu?",
            "context": "Mất thẻ nhân viên xưởng",
            "situation": "Đến phòng nhân sự khai báo mất thẻ",
            "badge": "Thẻ xưởng",
            "keywords": [{"word": "厂牌", "pinyin": "chǎngpái", "meaning": "thẻ đeo nhân viên xưởng"}, {"word": "补办", "pinyin": "bǔbàn", "meaning": "làm lại, cấp lại"}]
        },
        {
            "id": "hr_013",
            "lesson": "Thủ tục hành chính xưởng",
            "category": "salary_hr",
            "role": "Nhân sự HR",
            "hanzi": "新员工进厂前必须经过三级安全教育培训。",
            "pinyin": "Xīn yuángōng jìnchǎng qián bìxū jīngguò sān jí ānquán jiàoyù péixùn.",
            "vietnamese": "Công nhân mới trước khi vào xưởng bắt buộc phải trải qua khóa đào tạo an toàn lao động ba cấp.",
            "context": "Đào tạo an toàn tân binh",
            "situation": "Học nội quy an toàn trước khi nhận ca",
            "badge": "Đào tạo",
            "keywords": [{"word": "三级安全", "pinyin": "sān jí ānquán", "meaning": "an toàn 3 cấp (công ty, xưởng, tổ đội)"}, {"word": "培训", "pinyin": "péixùn", "meaning": "đào tạo, huấn luyện"}]
        },
        {
            "id": "hr_014",
            "lesson": "Thủ tục hành chính xưởng",
            "category": "salary_hr",
            "role": "Công nhân",
            "hanzi": "我因为家里有急事，想要申请事假三天。",
            "pinyin": "Wǒ yīnwèi jiālǐ yǒu jíshì, xiǎng yào shēnqǐng shìjià sān tiān.",
            "vietnamese": "Tôi vì gia đình có việc bận gấp, muốn xin nghỉ việc riêng ba ngày.",
            "context": "Xin nghỉ việc riêng",
            "situation": "Viết giấy xin phép nghỉ việc riêng có lý do",
            "badge": "Nghỉ phép",
            "keywords": [{"word": "事假", "pinyin": "shìjià", "meaning": "nghỉ việc riêng"}, {"word": "急事", "pinyin": "jíshì", "meaning": "việc khẩn cấp"}]
        },
        {
            "id": "hr_015",
            "lesson": "Thủ tục hành chính xưởng",
            "category": "salary_hr",
            "role": "Chủ quản",
            "hanzi": "生产紧急，周六大家统一安排加班一天。",
            "pinyin": "Shēngchǎn jǐnjí, zhōuliù dàjiā tǒngyī ānpái jiābān yì tiān.",
            "vietnamese": "Sản xuất đang rất khẩn cấp, thứ bảy cả tổ thống nhất sắp xếp tăng ca một ngày.",
            "context": "Thông báo tăng ca cuối tuần",
            "situation": "Huy động toàn chuyền làm bù tiến độ",
            "badge": "Tăng ca",
            "keywords": [{"word": "紧急", "pinyin": "jǐnjí", "meaning": "khẩn cấp, gấp rút"}, {"word": "统一", "pinyin": "tǒngyī", "meaning": "thống nhất, đồng bộ"}]
        },

        # --- DÂY CHUYỀN SẢN XUẤT ĐIỆN TỬ MỞ RỘNG (smt_prod) ---
        {
            "id": "smt_016",
            "lesson": "Dây chuyền SMT & Lắp ráp",
            "category": "smt_prod",
            "role": "Kỹ thuật SMT",
            "hanzi": "波峰焊锡炉液面偏低，需要加入无铅锡条。",
            "pinyin": "Bōfēnghàn xīlú yèmiàn piāndī, xūyào jiārù wúqiān xītáo.",
            "vietnamese": "Mức thiếc lỏng trong lò hàn sóng hơi thấp, cần thêm thanh thiếc không chì vào.",
            "context": "Lò hàn sóng DIP/THT",
            "situation": "Châm thêm thiếc hàn không chì bảo vệ môi trường",
            "badge": "Hàn sóng",
            "keywords": [{"word": "波峰焊", "pinyin": "bōfēnghàn", "meaning": "hàn sóng (wave soldering)"}, {"word": "无铅锡条", "pinyin": "wúqiān xītáo", "meaning": "thanh thiếc không chì"}]
        },
        {
            "id": "smt_017",
            "lesson": "Dây chuyền SMT & Lắp ráp",
            "category": "smt_prod",
            "role": "Kỹ thuật viên",
            "hanzi": "分板机刀片钝了，切出来的电路板边缘有毛刺。",
            "pinyin": "Fēnbǎnjī dāopiàn dùn le, qiē chūlái de diànlù bǎn biānyuán yǒu máocì.",
            "vietnamese": "Lưỡi dao máy cắt mạch bị cùn rồi, mép bo mạch cắt ra bị dăm ba via.",
            "context": "Cắt tách bảng mạch liên kết (depaneling)",
            "situation": "Mép mạch bị ba via do dao cùn",
            "badge": "Cắt mạch",
            "keywords": [{"word": "分板机", "pinyin": "fēnbǎnjī", "meaning": "máy cắt tách bo mạch (depaneler)"}, {"word": "毛刺", "pinyin": "máocì", "meaning": "ba via, gờ sắc nhọn"}]
        },
        {
            "id": "smt_018",
            "lesson": "Dây chuyền SMT & Lắp ráp",
            "category": "smt_prod",
            "role": "Công nhân SMT",
            "hanzi": "烘烤箱设定八十度，烘烤四个小时去除湿气。",
            "pinyin": "Hōngkǎoxiāng shèdìng bāshí dù, hōngkǎo sì gè xiǎoshí qùchú shīqì.",
            "vietnamese": "Lò sấy cài đặt tám mươi độ C, sấy trong bốn tiếng để khử độ ẩm cho linh kiện IC.",
            "context": "Sấy linh kiện nhạy ẩm MSD",
            "situation": "Đưa linh kiện nhạy ẩm vào tủ sấy",
            "badge": "Sấy linh kiện",
            "keywords": [{"word": "烘烤箱", "pinyin": "hōngkǎoxiāng", "meaning": "tủ sấy, lò sấy"}, {"word": "湿气", "pinyin": "shīqì", "meaning": "hơi ẩm, độ ẩm"}]
        },
        {
            "id": "smt_019",
            "lesson": "Dây chuyền SMT & Lắp ráp",
            "category": "smt_prod",
            "role": "Trưởng chuyền",
            "hanzi": "更换工单前，必须清线并核对料号。",
            "pinyin": "Gēnghuàn gōngdān qián, bìxū qīngxiàn bìng héduì liàohào.",
            "vietnamese": "Trước khi đổi đơn hàng sản xuất mới, bắt buộc phải dọn sạch dây chuyền và đối chiếu mã linh kiện.",
            "context": "Chuyển đổi mã hàng đổi model",
            "situation": "Thực hiện quy trình dọn sạch chuyền trước khi vào đơn mới",
            "badge": "Đổi đơn",
            "keywords": [{"word": "清线", "pinyin": "qīngxiàn", "meaning": "dọn sạch dây chuyền (line clearance)"}, {"word": "料号", "pinyin": "liàohào", "meaning": "mã linh kiện, part number"}]
        },
        {
            "id": "smt_020",
            "lesson": "Dây chuyền SMT & Lắp ráp",
            "category": "smt_prod",
            "role": "Kỹ thuật SMT",
            "hanzi": "钢网孔堵住了，必须用无尘纸和酒精擦拭干净。",
            "pinyin": "Gāngwǎng kǒng dǔzhù le, bìxū yòng wúchénzhǐ hé jiǔjīng cāshì gānjìng.",
            "vietnamese": "Lỗ lưới thép in kem hàn bị nghẹt rồi, bắt buộc phải dùng giấy không bụi và cồn lau sạch.",
            "context": "Vệ sinh lưới thép stencil",
            "situation": "Mực hàn nghẹt lỗ gây thiếu thiếc hàn",
            "badge": "Lưới thép",
            "keywords": [{"word": "钢网", "pinyin": "gāngwǎng", "meaning": "lưới thép in kem hàn (stencil)"}, {"word": "无尘纸", "pinyin": "wúchénzhǐ", "meaning": "giấy lau phòng sạch không bụi"}]
        },

        # --- BẢO TRÌ & CƠ KHÍ NÂNG CAO (maintenance) ---
        {
            "id": "mt_016",
            "lesson": "Cơ điện & Bảo dưỡng máy",
            "category": "maintenance",
            "role": "Thợ điện",
            "hanzi": "空气开关跳闸了，检查电路是否有短路现象。",
            "pinyin": "Kōngqì kāiguān tiàozhá le, jiǎnchá diànlù shìfǒu yǒu duǎnlù xiànxiàng.",
            "vietnamese": "Aptomat (cầu dao tự động) bị nhảy rồi, hãy kiểm tra mạch điện xem có hiện tượng ngắn mạch chập điện không.",
            "context": "Sự cố nhảy cầu dao điện",
            "situation": "Mất nguồn điện đột ngột do aptomat ngắt",
            "badge": "Aptomat",
            "keywords": [{"word": "空气开关", "pinyin": "kōngqì kāiguān", "meaning": "aptomat, cầu dao khối"}, {"word": "跳闸", "pinyin": "tiàozhá", "meaning": "nhảy cầu dao, ngắt mạch"}]
        },
        {
            "id": "mt_017",
            "lesson": "Cơ điện & Bảo dưỡng máy",
            "category": "maintenance",
            "role": "Thợ bảo dưỡng",
            "hanzi": "液压油管破裂漏油，立即关闭液压泵！",
            "pinyin": "Yèyā yóuguǎn pòliè lòuyóu, lìjí guānbì yèyābèng!",
            "vietnamese": "Ống dầu thủy lực bị nứt vỡ rò rỉ dầu, lập tức tắt bơm thủy lực ngay!",
            "context": "Sự cố vỡ ống dầu thủy lực",
            "situation": "Dầu thủy lực phun tràn sàn máy ép",
            "badge": "Thủy lực",
            "keywords": [{"word": "液压", "pinyin": "yèyā", "meaning": "thủy lực"}, {"word": "破裂", "pinyin": "pòliè", "meaning": "nứt vỡ, rách"}]
        },
        {
            "id": "mt_018",
            "lesson": "Cơ điện & Bảo dưỡng máy",
            "category": "maintenance",
            "role": "Kỹ sư tự động hóa",
            "hanzi": "触摸屏黑屏没有显示，先检查开关电源输出。",
            "pinyin": "Chùmòpíng hēipíng méiyǒu xiǎnshì, xiān jiǎnchá kāiguān diànyuán shūchū.",
            "vietnamese": "Màn hình cảm ứng HMI bị đen không hiển thị, trước hết kiểm tra đầu ra của nguồn xung 24V.",
            "context": "Sự cố màn hình điều khiển HMI",
            "situation": "Màn hình giao diện máy không sáng",
            "badge": "Màn hình",
            "keywords": [{"word": "触摸屏", "pinyin": "chùmòpíng", "meaning": "màn hình cảm ứng HMI"}, {"word": "开关电源", "pinyin": "kāiguān diànyuán", "meaning": "bộ nguồn xung"}]
        },
        {
            "id": "mt_019",
            "lesson": "Cơ điện & Bảo dưỡng máy",
            "category": "maintenance",
            "role": "Thợ cơ khí",
            "hanzi": "传送带皮带松了，需要拧紧调节螺栓。",
            "pinyin": "Chuánsòngdài pídài sōng le, xūyào nǐngjǐn tiáojié luóshuān.",
            "vietnamese": "Dây curoa băng tải bị chùng rồi, cần siết chặt bu lông tăng đơ điều chỉnh.",
            "context": "Căng đai băng chuyền",
            "situation": "Băng chuyền trượt đai không kéo được hàng",
            "badge": "Băng tải",
            "keywords": [{"word": "皮带", "pinyin": "pídài", "meaning": "dây curoa, đai truyền"}, {"word": "螺栓", "pinyin": "luóshuān", "meaning": "bu lông"}]
        },
        {
            "id": "mt_020",
            "lesson": "Cơ điện & Bảo dưỡng máy",
            "category": "maintenance",
            "role": "Thợ bảo trì",
            "hanzi": "设备维护保养记录表要每天如实填写。",
            "pinyin": "Shèbèi wéihù bǎoyǎng jìlùbiǎo yào měitiān rúshí tiánxiě.",
            "vietnamese": "Bảng ghi chép bảo trì bảo dưỡng thiết bị phải điền đầy đủ trung thực mỗi ngày.",
            "context": "Ghi chép nhật ký bảo trì",
            "situation": "Tích dấu kiểm tra dầu mỡ máy móc định kỳ",
            "badge": "Nhật ký",
            "keywords": [{"word": "保养", "pinyin": "bǎoyǎng", "meaning": "bảo dưỡng, bảo trì phòng ngừa"}, {"word": "记录表", "pinyin": "jìlùbiǎo", "meaning": "bảng ghi chép"}]
        },

        # --- KIỂM TRA CHẤT LƯỢNG KCS MỞ RỘNG (qc_qa) ---
        {
            "id": "qc_013",
            "lesson": "Kiểm định chất lượng KCS",
            "category": "qc_qa",
            "role": "Nhân viên QC",
            "hanzi": "不良品必须放在红色的不良品盒里隔离。",
            "pinyin": "Bùliángpǐn bìxū fàng zài hóngsè de bùliángpǐnhé lǐ gélí.",
            "vietnamese": "Hàng phế phẩm lỗi bắt buộc phải đặt trong khay màu đỏ để cách ly riêng biệt.",
            "context": "Cách ly hàng lỗi NG",
            "situation": "Quy tắc thùng đỏ đựng hàng phế phẩm tránh lẫn lộn",
            "badge": "Hàng lỗi",
            "keywords": [{"word": "不良品", "pinyin": "bùliángpǐn", "meaning": "sản phẩm lỗi, hàng NG"}, {"word": "隔离", "pinyin": "gélí", "meaning": "cách ly, để riêng"}]
        },
        {
            "id": "qc_014",
            "lesson": "Kiểm định chất lượng KCS",
            "category": "qc_qa",
            "role": "Kỹ sư QA",
            "hanzi": "这批物料有环保RoHS认证报告吗？",
            "pinyin": "Zhè pī wùliào yǒu huánbǎo RoHS rènzhèng bàogào ma?",
            "vietnamese": "Lô nguyên vật liệu này đã có báo cáo chứng nhận tiêu chuẩn bảo vệ môi trường RoHS chưa?",
            "context": "Tiêu chuẩn hóa chất RoHS",
            "situation": "Kiểm tra chứng chỉ hàm lượng kim loại nặng độc hại",
            "badge": "RoHS",
            "keywords": [{"word": "环保", "pinyin": "huánbǎo", "meaning": "bảo vệ môi trường"}, {"word": "认证", "pinyin": "rènzhèng", "meaning": "chứng nhận"}]
        },
        {
            "id": "qc_015",
            "lesson": "Kiểm định chất lượng KCS",
            "category": "qc_qa",
            "role": "Nhân viên IPQC",
            "hanzi": "巡检每两小时抽查一次，并记录测试数据。",
            "pinyin": "Xúnjiǎn měi liǎng xiǎoshí chōuchá yí cì, bìng jìlù cèshì shùjù.",
            "vietnamese": "Nhân viên kiểm tra lưu động (IPQC) cứ hai tiếng kiểm tra đột xuất một lần và ghi chép số liệu thử nghiệm.",
            "context": "Tuần tra chất lượng IPQC",
            "situation": "Đo đạc kiểm tra thông số ngẫu nhiên trên line",
            "badge": "Tuần kiểm",
            "keywords": [{"word": "巡检", "pinyin": "xúnjiǎn", "meaning": "tuần tra kiểm tra chất lượng (IPQC)"}, {"word": "抽查", "pinyin": "chōuchá", "meaning": "kiểm tra ngẫu nhiên"}]
        },

        # --- THUẬT NGỮ QUẢN TRỊ SẢN XUẤT CẤP CAO (abbreviations) ---
        {
            "id": "abbr_016",
            "lesson": "93 Thuật ngữ viết tắt xưởng",
            "category": "abbreviations",
            "role": "Thuật ngữ xưởng",
            "hanzi": "BOM - 物料清单",
            "pinyin": "Wùliào qīngdān",
            "vietnamese": "BOM - Danh mục định mức nguyên vật liệu sản xuất",
            "context": "Định mức vật liệu cấu thành sản phẩm",
            "situation": "Tra cứu mã linh kiện trên bảng kê BOM",
            "badge": "BOM",
            "keywords": [{"word": "物料", "pinyin": "wùliào", "meaning": "vật liệu, linh kiện"}, {"word": "清单", "pinyin": "qīngdān", "meaning": "bảng danh sách kê khai"}]
        },
        {
            "id": "abbr_017",
            "lesson": "93 Thuật ngữ viết tắt xưởng",
            "category": "abbreviations",
            "role": "Thuật ngữ xưởng",
            "hanzi": "WIP - 在制品（在途在制存货）",
            "pinyin": "Zàizhìpǐn",
            "vietnamese": "WIP - Bán thành phẩm đang gia công trên dây chuyền",
            "context": "Số lượng hàng đang làm dở trên chuyền",
            "situation": "Kiểm đếm hàng tồn dở dang giữa các công đoạn",
            "badge": "WIP",
            "keywords": [{"word": "在制品", "pinyin": "zàizhìpǐn", "meaning": "sản phẩm dở dang (work in process)"}]
        },
        {
            "id": "abbr_018",
            "lesson": "93 Thuật ngữ viết tắt xưởng",
            "category": "abbreviations",
            "role": "Thuật ngữ xưởng",
            "hanzi": "ECO / ECN - 工程变更通知单",
            "pinyin": "Gōngchéng biàngēng tōngzhīdān",
            "vietnamese": "ECO / ECN - Thông báo thay đổi thiết kế kỹ thuật công trình",
            "context": "Thay đổi phiên bản bản vẽ hoặc linh kiện",
            "situation": "Áp dụng phiên bản linh kiện mới theo thông báo ECN",
            "badge": "ECN",
            "keywords": [{"word": "变更", "pinyin": "biàngēng", "meaning": "thay đổi, biến động"}, {"word": "工程", "pinyin": "gōngchéng", "meaning": "kỹ thuật công trình"}]
        },
        {
            "id": "abbr_019",
            "lesson": "93 Thuật ngữ viết tắt xưởng",
            "category": "abbreviations",
            "role": "Thuật ngữ xưởng",
            "hanzi": "CPK - 制程能力指数",
            "pinyin": "Zhìchéng nénglì zhǐshù",
            "vietnamese": "CPK - Chỉ số năng lực quy trình công nghệ",
            "context": "Đo lường độ ổn định sai số của máy móc",
            "situation": "Đánh giá khả năng kiểm soát chất lượng đạt chuẩn 1.33+",
            "badge": "CPK",
            "keywords": [{"word": "制程", "pinyin": "zhìchéng", "meaning": "quy trình công nghệ sản xuất"}, {"word": "指数", "pinyin": "zhǐshù", "meaning": "chỉ số"}]
        },
        {
            "id": "abbr_020",
            "lesson": "93 Thuật ngữ viết tắt xưởng",
            "category": "abbreviations",
            "role": "Thuật ngữ xưởng",
            "hanzi": "OEE - 设备综合效率",
            "pinyin": "Shèbèi zōnghé xiàolǜ",
            "vietnamese": "OEE - Hiệu suất thiết bị tổng thể (tính khả dụng, hiệu suất, chất lượng)",
            "context": "Chỉ số khai thác hiệu quả máy móc thiết bị",
            "situation": "Báo cáo hiệu suất máy trong cuộc họp tổng kết",
            "badge": "OEE",
            "keywords": [{"word": "综合", "pinyin": "zōnghé", "meaning": "tổng hợp, toàn diện"}, {"word": "效率", "pinyin": "xiàolǜ", "meaning": "hiệu suất, năng suất"}]
        },

        # --- KHẨU LỆNH ĐIỀU HÀNH XƯỞNG (commands) ---
        {
            "id": "cmd_036",
            "lesson": "Khẩu lệnh nóng tại xưởng",
            "category": "commands",
            "role": "Chủ quản",
            "hanzi": "保持专注，不要在岗位上聊天玩手机！",
            "pinyin": "Bǎochí zhuānzhù, búyào zài gǎngwèi shàng liáotiān wán shǒujī!",
            "vietnamese": "Hãy giữ tập trung, không được nói chuyện phiếm hay nghịch điện thoại tại vị trí làm việc!",
            "context": "Kỷ luật tác phong công xưởng",
            "situation": "Nhắc nhở tác phong kỷ luật giờ làm việc",
            "badge": "Kỷ luật",
            "keywords": [{"word": "专注", "pinyin": "zhuānzhù", "meaning": "chú tâm, tập trung"}, {"word": "岗位", "pinyin": "gǎngwèi", "meaning": "vị trí công tác"}]
        },
        {
            "id": "cmd_037",
            "lesson": "Khẩu lệnh nóng tại xưởng",
            "category": "commands",
            "role": "Tổ trưởng",
            "hanzi": "轻拿轻放，防止撞坏精密电子元件！",
            "pinyin": "Qīng ná qīng fàng, fángzhǐ zhuànghuài jīngmì diànzǐ yuánjiàn!",
            "vietnamese": "Nhấc nhẹ đặt khẽ, phòng chống va đập làm hỏng linh kiện điện tử tinh vi!",
            "context": "Thao tác nhẹ tay linh kiện mỏng manh",
            "situation": "Nhắc nhở công nhân bê khay đựng chip",
            "badge": "Cẩn thận",
            "keywords": [{"word": "轻拿轻放", "pinyin": "qīng ná qīng fàng", "meaning": "nhấc nhẹ đặt khẽ"}, {"word": "元件", "pinyin": "yuánjiàn", "meaning": "linh kiện, phần tử"}]
        },
        {
            "id": "cmd_038",
            "lesson": "Khẩu lệnh nóng tại xưởng",
            "category": "commands",
            "role": "Thợ máy",
            "hanzi": "机器异响很严重，马上按急停按钮！",
            "pinyin": "Jīqì yìxiǎng hěn yánzhòng, mǎshàng àn jítíng ànniǔ!",
            "vietnamese": "Máy móc phát tiếng kêu lạ rất nghiêm trọng, lập tức bấm nút dừng khẩn cấp ngay!",
            "context": "Xử lý khẩn cấp tiếng kêu lạ",
            "situation": "Phát hiện tiếng rít chói tai trong buồng máy",
            "badge": "Dừng khẩn",
            "keywords": [{"word": "异响", "pinyin": "yìxiǎng", "meaning": "tiếng kêu bất thường"}, {"word": "急停按钮", "pinyin": "jítíng ànniǔ", "meaning": "nút bấm dừng khẩn cấp"}]
        },
        {
            "id": "cmd_039",
            "lesson": "Khẩu lệnh nóng tại xưởng",
            "category": "commands",
            "role": "Chủ quản",
            "hanzi": "今晚八点准时交接班，各线组长留下来开会！",
            "pinyin": "Jīnwǎn bā diǎn zhǔnshí jiāojiē bān, gè xiàn zǔzhǎng liú xiàlái kāihuì!",
            "vietnamese": "Tối nay đúng tám giờ bàn giao ca, tổ trưởng các chuyền ở lại họp giao ban!",
            "context": "Họp giao ca tổ trưởng",
            "situation": "Tập hợp các tổ trưởng tổng kết sản lượng ca ngày",
            "badge": "Giao ban",
            "keywords": [{"word": "准时", "pinyin": "zhǔnshí", "meaning": "đúng giờ"}, {"word": "组长", "pinyin": "zǔzhǎng", "meaning": "tổ trưởng"}]
        },
        {
            "id": "cmd_040",
            "lesson": "Khẩu lệnh nóng tại xưởng",
            "category": "commands",
            "role": "Tổ trưởng",
            "hanzi": "做好标记，合格品贴绿标，待检品贴黄标！",
            "pinyin": "Zuòhǎo biāojì, hégépǐn tiē lǜbiāo, dàijiǎnpǐn tiē huángbiāo!",
            "vietnamese": "Làm tốt việc đánh dấu nhận diện: hàng đạt dán tem xanh, hàng chờ kiểm dán tem vàng!",
            "context": "Phân loại tem nhãn trực quan",
            "situation": "Dán tem màu phân biệt tình trạng hàng hóa",
            "badge": "Tem nhãn",
            "keywords": [{"word": "标记", "pinyin": "biāojì", "meaning": "dấu hiệu, đánh dấu"}, {"word": "待检品", "pinyin": "dàijiǎnpǐn", "meaning": "sản phẩm chờ kiểm tra"}]
        }
    ]

    existing_ids = set(i["id"] for i in existing_items)
    added = 0
    for it in final_batch:
        if it["id"] not in existing_ids:
            existing_items.append(it)
            existing_ids.add(it["id"])
            added += 1

    data["items"] = existing_items
    data["metadata"]["totalItems"] = len(existing_items)

    with open(SENTENCES_JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    js_content = f"// Tiếng Trung Công Xưởng Thông Minh - Tự động cập nhật bởi scripts/expand_factory_database_part3.py\nwindow.FACTORY_DATA = {json.dumps(data, ensure_ascii=False, indent=2)};\n"
    with open(FACTORY_DATA_JS_PATH, "w", encoding="utf-8") as f:
        f.write(js_content)

    print(f"Đã bổ sung thành công thêm {added} mục!")
    print(f"==================================================")
    print(f"TỔNG SỐ MỤC CHÍNH THỨC HIỆN TẠI TRONG TOÀN BỘ KHO: {len(existing_items)}")
    print(f"==================================================")

if __name__ == "__main__":
    expand_part3()
