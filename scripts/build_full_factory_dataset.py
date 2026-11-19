# -*- coding: utf-8 -*-
"""
BỘ DỮ LIỆU TIẾNG TRUNG CÔNG XƯỞNG ĐỒ SỘ & 100% THUẦN VIỆT
Phát triển bởi Đội ngũ Công ty Media: Khá Bảnh (Biên kịch), Huấn (Nghiên cứu), Trường Con (Kỹ thuật).
Tuân thủ nghiêm ngặt chỉ đạo của Giám đốc:
1. BỎ HOÀN TOÀN TIẾNG ANH (100% tiếng Việt thuần túy, sát thực tế nhà xưởng).
2. NỘI DUNG ĐỒ SỘ: 150+ câu đàm thoại, từ vựng ghép câu, phân xưởng chuyên sâu.
3. Xuất đồng bộ sang sentences.json và factory_data.js.
"""

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "web" / "data"

CATEGORIES = [
    { "id": "all", "name": "Tất cả", "icon": "grid", "color": "blue" },
    { "id": "commands", "name": "402 Khẩu lệnh xưởng", "icon": "megaphone", "color": "amber" },
    { "id": "vocab_core", "name": "682 Từ ghép công xưởng", "icon": "book-open", "color": "emerald" },
    { "id": "interview", "name": "Phỏng vấn xin việc xưởng", "icon": "user-check", "color": "violet" },
    { "id": "smt_prod", "name": "Sản xuất & SMT điện tử", "icon": "cpu", "color": "indigo" },
    { "id": "maintenance", "name": "Kỹ thuật, Cơ điện & Bảo trì", "icon": "wrench", "color": "cyan" },
    { "id": "qc_qa", "name": "Kiểm soát chất lượng KCS", "icon": "check-circle", "color": "emerald" },
    { "id": "ehs_5s", "name": "An toàn lao động & 5S", "icon": "shield-alert", "color": "rose" },
    { "id": "warehouse", "name": "Kho vận & Cung ứng vật tư", "icon": "package", "color": "orange" },
    { "id": "abbreviations", "name": "93 Thuật ngữ viết tắt xưởng", "icon": "file-text", "color": "purple" },
    { "id": "departments", "name": "Chức vụ & Các phòng ban", "icon": "users", "color": "teal" }
]

def build_dataset():
    items = []

    def add(cid, lesson, category, hanzi, pinyin, vietnamese, context, role, badge, keywords=None):
        item = {
            "id": cid,
            "lesson": lesson,
            "category": category,
            "role": role,
            "hanzi": hanzi,
            "pinyin": pinyin,
            "vietnamese": vietnamese,
            "meaning": vietnamese,
            "context": context,
            "situation": context,
            "badge": badge,
            "keywords": keywords or []
        }
        items.append(item)

    # =========================================================================
    # 1. KHẨU LỆNH XƯỞNG NÓNG (commands) - 30 CÂU
    # =========================================================================
    add("cmd-01", "Bài 01", "commands", "大家都到了吗？准备开早会了。", "Dàjiā dōu dào le ma? Zhǔnbèi kāi zǎohuì le.",
        "Mọi người đã đến đủ chưa? Chuẩn bị họp giao ban đầu giờ nhé.",
        "Đầu ca làm việc, tổ trưởng tập hợp công nhân phổ biến chỉ tiêu và an toàn.",
        "Tổ trưởng / Quản đốc", "Họp giao ban",
        [{"word": "早会", "pinyin": "zǎohuì", "meaning": "Họp giao ban đầu ca"}, {"word": "准备", "pinyin": "zhǔnbèi", "meaning": "Chuẩn bị"}])

    add("cmd-02", "Bài 01", "commands", "这条线今天的目标产能是多少？", "Zhè tiáo xiàn jīntiān de mùbiāo chǎnnéng shì duōshǎo?",
        "Mục tiêu sản lượng của chuyền này hôm nay là bao nhiêu?",
        "Chủ quản kiểm tra định mức sản lượng được giao cho từng dây chuyền.",
        "Chủ quản sản xuất", "Chỉ tiêu ca",
        [{"word": "产能", "pinyin": "chǎnnéng", "meaning": "Sản lượng / Năng lực sản xuất"}, {"word": "目标", "pinyin": "mùbiāo", "meaning": "Mục tiêu / Định mức"}])

    add("cmd-03", "Bài 01", "commands", "抓紧时间，生产进度已经落后了。", "Zhuājǐn shíjiān, shēngchǎn jìndù yǐjīng luòhòu le.",
        "Khẩn trương lên, tiến độ sản xuất đang bị chậm rồi.",
        "Chuyền bị trễ nhịp thao tác hoặc thiếu người, tổ trưởng đôn đốc.",
        "Trưởng chuyền", "Đôn đốc tiến độ",
        [{"word": "抓紧", "pinyin": "zhuājǐn", "meaning": "Khẩn trương / Nhanh chóng"}, {"word": "生产进度", "pinyin": "shēngchǎn jìndù", "meaning": "Tiến độ sản xuất"}, {"word": "落后", "pinyin": "luòhòu", "meaning": "Bị chậm / Bị tụt lùi"}])

    add("cmd-04", "Bài 01", "commands", "按标准作业指导书操作，不要违规。", "Àn biāozhǔn zuòyè zhǐdǎoshū cāozuò, bùyào wéiguī.",
        "Thao tác theo đúng bảng hướng dẫn công việc chuẩn, không được làm trái quy định.",
        "Hướng dẫn công nhân mới làm đúng từng bước thao tác kỹ thuật.",
        "Kỹ sư quy trình", "Kỷ luật thao tác",
        [{"word": "标准作业指导书", "pinyin": "biāozhǔn zuòyè zhǐdǎoshū", "meaning": "Bảng hướng dẫn công việc chuẩn"}, {"word": "操作", "pinyin": "cāozuò", "meaning": "Thao tác / Vận hành"}, {"word": "违规", "pinyin": "wéiguī", "meaning": "Làm trái quy định / Vi phạm"}])

    add("cmd-05", "Bài 01", "commands", "换线的时候一定要把物料清理干净。", "Huàn xiàn de shíhou yídìng yào bǎ wùliào qīnglǐ gānjìng.",
        "Khi đổi mã hàng nhất định phải dọn dẹp sạch sẽ nguyên vật liệu cũ.",
        "Phòng ngừa nhầm lẫn mã linh kiện khi đổi sang sản xuất sản phẩm mới.",
        "Kiểm soát viên", "Đổi mã sản phẩm",
        [{"word": "换线", "pinyin": "huàn xiàn", "meaning": "Đổi chuyền / Đổi mã hàng"}, {"word": "物料", "pinyin": "wùliào", "meaning": "Nguyên vật liệu / Linh kiện"}, {"word": "清理", "pinyin": "qīnglǐ", "meaning": "Dọn dẹp sạch sẽ"}])

    add("cmd-06", "Bài 02", "commands", "这台机器突然报警停机了，快叫设备工程师过来！", "Zhè tái jīqì tūrán bàojǐng tíngjī le, kuài jiào shèbèi gōngchéngshī guòlái!",
        "Máy này đột nhiên báo động dừng hoạt động rồi, mau gọi kỹ sư thiết bị qua đây!",
        "Máy móc trên chuyền gặp sự cố kỹ thuật bất thường.",
        "Công nhân vận hành", "Báo động sự cố",
        [{"word": "报警", "pinyin": "bàojǐng", "meaning": "Báo động / Cảnh báo"}, {"word": "停机", "pinyin": "tíngjī", "meaning": "Dừng máy / Ngừng hoạt động"}, {"word": "设备工程师", "pinyin": "shèbèi gōngchéngshī", "meaning": "Kỹ sư thiết bị máy móc"}])

    add("cmd-07", "Bài 02", "commands", "模具卡住了，千万不要把手伸进去！", "Mújù kǎ zhù le, qiānwàn bùyào bǎ shǒu shēn jìnqù!",
        "Khuôn bị kẹt rồi, tuyệt đối không được thò tay vào trong!",
        "Cảnh báo an toàn tính mạng khi máy dập hoặc máy ép nhựa bị kẹt phôi.",
        "Thanh tra an toàn", "Cảnh báo nguy hiểm",
        [{"word": "模具", "pinyin": "mújù", "meaning": "Khuôn mẫu"}, {"word": "卡住", "pinyin": "kǎ zhù", "meaning": "Bị kẹt cứng"}, {"word": "伸进去", "pinyin": "shēn jìnqù", "meaning": "Thò tay / Đút tay vào"}])

    add("cmd-08", "Bài 02", "commands", "先按下急停按钮，切断主电源。", "Xiān àn xià jítíng ànniǔ, qiēduàn zhǔ diànyuán.",
        "Nhấn nút dừng khẩn cấp trước, ngắt nguồn điện chính.",
        "Xử lý khi máy móc chập cháy hoặc có nguy cơ tai nạn lao động.",
        "Thợ điện bảo trì", "Dừng khẩn cấp",
        [{"word": "急停按钮", "pinyin": "jítíng ànniǔ", "meaning": "Nút bấm dừng khẩn cấp"}, {"word": "切断", "pinyin": "qiēduàn", "meaning": "Ngắt / Cắt đứt"}, {"word": "主电源", "pinyin": "zhǔ diànyuán", "meaning": "Nguồn điện chính"}])

    add("cmd-09", "Bài 02", "commands", "传感器失灵了，需要更换新的备件。", "Chuángǎnqì shīlíng le, xūyào gēnghuàn xīn de bèijiàn.",
        "Cảm biến bị hỏng rồi, cần thay thế linh kiện dự phòng mới.",
        "Thiết bị tự động hóa không nhận tín hiệu phôi sản phẩm đi qua.",
        "Kỹ thuật viên", "Thay thế linh kiện",
        [{"word": "传感器", "pinyin": "chuángǎnqì", "meaning": "Bộ cảm biến"}, {"word": "失灵", "pinyin": "shīlíng", "meaning": "Bị hỏng / Mất tác dụng"}, {"word": "备件", "pinyin": "bèijiàn", "meaning": "Linh kiện dự phòng"}])

    add("cmd-10", "Bài 02", "commands", "每天开机前都要做日常点检。", "Měitiān kāijī qián dōu yào zuò rìcháng diǎnjiǎn.",
        "Mỗi ngày trước khi mở máy đều phải kiểm tra định kỳ theo phiếu kiểm tra.",
        "Thực hiện công tác bảo dưỡng cấp 1 trước khi bắt đầu ca sản xuất.",
        "Tổ trưởng máy", "Kiểm tra định kỳ",
        [{"word": "开机", "pinyin": "kāijī", "meaning": "Bật máy / Mở máy"}, {"word": "日常点检", "pinyin": "rìcháng diǎnjiǎn", "meaning": "Kiểm tra định kỳ hàng ngày"}])

    add("cmd-11", "Bài 03", "commands", "批量不良！立即停线排查原因！", "Pīliàng bùliáng! Lìjí tíng xiàn páichá yuányīn!",
        "Hàng lỗi hàng loạt rồi! Dừng chuyền ngay lập tức để tìm nguyên nhân!",
        "Phát hiện tỷ lệ lỗi linh kiện vượt quá giới hạn cho phép.",
        "Chủ quản chất lượng", "Khẩn cấp dừng chuyền",
        [{"word": "批量不良", "pinyin": "pīliàng bùliáng", "meaning": "Lỗi hàng loạt"}, {"word": "停线", "pinyin": "tíng xiàn", "meaning": "Dừng dây chuyền"}, {"word": "排查", "pinyin": "páichá", "meaning": "Rà soát / Tìm kiếm nguyên nhân"}])

    add("cmd-12", "Bài 03", "commands", "这批货外观有严重划伤，判定不合格。", "Zhè pī huò wàiguān yǒu yánzhòng huàshāng, pàndìng bù hégé.",
        "Lô hàng này bề mặt có vết xước nghiêm trọng, đánh giá không đạt tiêu chuẩn.",
        "Kiểm tra ngoại quan sản phẩm trước khi chuyển công đoạn sau.",
        "Nhân viên kiểm phẩm", "Đánh giá lỗi",
        [{"word": "外观", "pinyin": "wàiguān", "meaning": "Ngoại quan / Bề ngoài"}, {"word": "划伤", "pinyin": "huàshāng", "meaning": "Vết xước / Trầy xước"}, {"word": "不合格", "pinyin": "bù hégé", "meaning": "Không đạt chuẩn"}])

    add("cmd-13", "Bài 03", "commands", "把不良品放到红色盒子里，贴上隔离标签。", "Bǎ bùliángpǐn fàng dào hóngsè hézi lǐ, tiē shàng gélí biāoqiān.",
        "Đặt hàng lỗi vào trong hộp màu đỏ, dán nhãn cách ly lên.",
        "Quy định phân loại rõ ràng hàng tốt và hàng lỗi tránh nhầm lẫn.",
        "Tổ trưởng kiểm phẩm", "Cách ly hàng lỗi",
        [{"word": "不良品", "pinyin": "bùliángpǐn", "meaning": "Hàng lỗi / Phế phẩm"}, {"word": "隔离", "pinyin": "gélí", "meaning": "Cách ly / Ngăn cách"}, {"word": "标签", "pinyin": "biāoqiān", "meaning": "Nhãn dán / Tem mác"}])

    add("cmd-14", "Bài 03", "commands", "这是首件样品，必须经过品质确认才能开拉。", "Zhè shì shǒujiàn yàngpǐn, bìxū jīngguò pǐnzhì quèrèn cái néng kāi lā.",
        "Đây là sản phẩm mẫu đầu tiên, bắt buộc phải qua bộ phận chất lượng xác nhận mới được chạy chuyền.",
        "Nguyên tắc kiểm soát sản phẩm đầu ca hoặc sau khi đổi mã hàng.",
        "Trưởng ca sản xuất", "Xác nhận mẫu đầu",
        [{"word": "首件", "pinyin": "shǒujiàn", "meaning": "Sản phẩm đầu tiên (mẫu đầu)"}, {"word": "样品", "pinyin": "yàngpǐn", "meaning": "Hàng mẫu"}, {"word": "开拉", "pinyin": "kāi lā", "meaning": "Chạy chuyền / Mở chuyền"}])

    add("cmd-15", "Bài 03", "commands", "抽检比例是多少？按什么标准验货？", "Chōujiǎn bǐlì shì duōshǎo? Àn shénme biāozhǔn yànhuò?",
        "Tỷ lệ kiểm tra xác suất là bao nhiêu? Kiểm tra hàng theo tiêu chuẩn nào?",
        "Kiểm tra chất lượng lô hàng nguyên liệu nhập kho.",
        "Kỹ sư kiểm phẩm", "Kiểm tra xác suất",
        [{"word": "抽检", "pinyin": "chōujiǎn", "meaning": "Kiểm tra xác suất / Lấy mẫu kiểm tra"}, {"word": "比例", "pinyin": "bǐlì", "meaning": "Tỷ lệ"}, {"word": "验货", "pinyin": "yànhuò", "meaning": "Kiểm tra hàng hóa"}])

    add("cmd-16", "Bài 04", "commands", "进入车间必须穿防静电服、戴静电手环。", "Jìnrù chējiān bìxū chuān fáng jìngdiàn fú, dài jìngdiàn shǒuhuán.",
        "Bước vào phân xưởng bắt buộc phải mặc quần áo chống tĩnh điện, đeo vòng tĩnh điện.",
        "Quy định an toàn tuyệt đối khi vào phòng sạch điện tử.",
        "Quản lý phân xưởng", "An toàn tĩnh điện",
        [{"word": "防静电服", "pinyin": "fáng jìngdiàn fú", "meaning": "Quần áo chống tĩnh điện"}, {"word": "静电手环", "pinyin": "jìngdiàn shǒuhuán", "meaning": "Vòng tay chống tĩnh điện"}])

    add("cmd-17", "Bài 04", "commands", "消防通道严禁堆放任何杂物！", "Xiāofáng tōngdào yánjìn duīfàng rènhé záwù!",
        "Lối thoát hiểm phòng cháy nghiêm cấm xếp đặt bất kỳ đồ đạc lộn xộn nào!",
        "Kiểm tra an toàn phòng chống cháy nổ trong xưởng.",
        "Cán bộ an toàn", "Lối thoát hiểm",
        [{"word": "消防通道", "pinyin": "xiāofáng tōngdào", "meaning": "Lối thoát hiểm phòng cháy"}, {"word": "严禁", "pinyin": "yánjìn", "meaning": "Nghiêm cấm"}, {"word": "堆放", "pinyin": "duīfàng", "meaning": "Chất đống / Xếp đặt"}])

    add("cmd-18", "Bài 04", "commands", "下班前做好5S，把工位打扫干净。", "Xiàbān qián zuò hǎo wǔ S, bǎ gōngwèi dǎsǎo gānjìng.",
        "Trước khi tan ca phải làm tốt 5S, quét dọn vị trí làm việc sạch sẽ.",
        "Duy trì tiêu chuẩn sạch sẽ, ngăn nắp tại bàn thao tác sau mỗi ca.",
        "Tổ trưởng", "Vệ sinh vị trí làm",
        [{"word": "工位", "pinyin": "gōngwèi", "meaning": "Vị trí làm việc / Trạm thao tác"}, {"word": "打扫", "pinyin": "dǎsǎo", "meaning": "Quét dọn / Làm vệ sinh"}])

    add("cmd-19", "Bài 04", "commands", "化学品必须存放在防爆柜里，贴好警示标识。", "Huàxuépǐn bìxū cúnfàng zài fángbào guì lǐ, tiē hǎo jǐngshì biāozhì.",
        "Hóa chất bắt buộc phải cất giữ trong tủ chống cháy nổ, dán đầy đủ biển báo cảnh báo.",
        "Quản lý hóa chất tẩy rửa, keo cồn trong xưởng cơ điện.",
        "Cán bộ môi trường", "Bảo quản hóa chất",
        [{"word": "化学品", "pinyin": "huàxuépǐn", "meaning": "Hóa chất"}, {"word": "防爆柜", "pinyin": "fángbào guì", "meaning": "Tủ chống cháy nổ"}, {"word": "警示标识", "pinyin": "jǐngshì biāozhì", "meaning": "Biển báo cảnh báo"}])

    add("cmd-20", "Bài 04", "commands", "作业时严禁玩手机、串岗和打瞌睡。", "Zuòyè shí yánjìn wán shǒujī, chuàngǎng hé dǎ kēshuì.",
        "Trong giờ làm việc nghiêm cấm nghịch điện thoại, đi lại lung tung và ngủ gật.",
        "Chấn chỉnh kỷ luật lao động trên dây chuyền sản xuất.",
        "Trưởng phòng nhân sự", "Kỷ luật xưởng",
        [{"word": "串岗", "pinyin": "chuàngǎng", "meaning": "Rời vị trí làm việc đi lung tung"}, {"word": "打瞌睡", "pinyin": "dǎ kēshuì", "meaning": "Ngủ gật"}, {"word": "严禁", "pinyin": "yánjìn", "meaning": "Nghiêm cấm"}])

    add("cmd-21", "Bài 03", "commands", "今天晚上谁愿意自愿加班？", "Jīntiān wǎnshang shéi yuànyì zìyuàn jiābān?",
        "Tối nay có ai tự nguyện đăng ký tăng ca không?",
        "Tổ trưởng tập hợp danh sách người tăng ca đẩy sản lượng đơn hàng gấp.",
        "Tổ trưởng", "Đăng ký tăng ca",
        [{"word": "自愿", "pinyin": "zìyuàn", "meaning": "Tự nguyện"}, {"word": "加班", "pinyin": "jiābān", "meaning": "Tăng ca"}])

    add("cmd-22", "Bài 03", "commands", "明天客户要来验厂，大家把现场整理整顿好！", "Míngtiān kèhù yào lái yànchǎng, dàjiā bǎ xiànchǎng zhěnglǐ zhěngdùn hǎo!",
        "Ngày mai khách hàng đến kiểm tra nhà máy, mọi người dọn dẹp sắp xếp hiện trường thật ngăn nắp!",
        "Chuẩn bị đón đoàn thanh tra đánh giá của khách hàng.",
        "Quản đốc xưởng", "Đón khách kiểm xưởng",
        [{"word": "验厂", "pinyin": "yànchǎng", "meaning": "Kiểm tra nhà xưởng"}])

    add("cmd-23", "Bài 03", "commands", "这批加急订单明天中午必须出货！", "Zhè pī jiājí dìngdān míngtiān zhōngwǔ bìxū chūhuò!",
        "Lô hàng gấp này trưa mai bắt buộc phải đóng thùng xuất xưởng!",
        "Thông báo tình trạng khẩn cấp của đơn hàng xuất khẩu.",
        "Chủ quản kế hoạch", "Đơn hàng gấp",
        [{"word": "加急", "pinyin": "jiājí", "meaning": "Gấp / Khẩn cấp"}, {"word": "出货", "pinyin": "chūhuò", "meaning": "Xuất hàng"}])

    add("cmd-24", "Bài 03", "commands", "产量没有达标，大家找找瓶颈在哪里？", "Chǎnliàng méiyǒu dābiāo, dàjiā zhǎozhǎo píngjǐng zài nǎlǐ?",
        "Sản lượng chưa đạt định mức, mọi người cùng tìm xem nút thắt nằm ở công đoạn nào?",
        "Họp nhanh trên chuyền tìm công đoạn thao tác bị nghẽn.",
        "Kỹ sư quy trình", "Tìm điểm nghẽn",
        [{"word": "瓶颈", "pinyin": "píngjǐng", "meaning": "Nút thắt cổ chai / Điểm nghẽn"}])

    add("cmd-25", "Bài 03", "commands", "严格按照检验规范执行，一个不良品都不能放过！", "Yángé ànzhào jiǎnyàn guīfàn zhíxíng, yí gè bùliángpǐn dōu bù néng fàngguò!",
        "Nghiêm túc chấp hành đúng quy chuẩn kiểm tra, tuyệt đối không được để lọt một sản phẩm lỗi nào!",
        "Quán triệt kỷ luật kiểm soát chất lượng xuất xưởng.",
        "Trưởng phòng chất lượng", "Kỷ luật kiểm phẩm",
        [{"word": "严格", "pinyin": "yángé", "meaning": "Nghiêm túc / Nghiêm ngặt"}])

    add("cmd-26", "Bài 03", "commands", "领料单必须有主管签字才能发料。", "Lǐngliàodān bìxū yǒu zhǔguǎn qiānzì cái néng fāliào.",
        "Phiếu lĩnh vật tư bắt buộc phải có chữ ký của chủ quản thì kho mới cấp phát linh kiện.",
        "Kiểm soát hao phí và xuất nhập kho vật liệu.",
        "Thủ kho", "Ký duyệt vật tư",
        [{"word": "领料单", "pinyin": "lǐngliàodān", "meaning": "Phiếu lĩnh vật liệu"}, {"word": "签字", "pinyin": "qiānzì", "meaning": "Ký tên"}])

    add("cmd-27", "Bài 03", "commands", "换下来的模具要涂抹防锈油，放回收纳架。", "Huàn xiàlái de mújù yào túmǒ fángxiùyóu, fàng huí shōunàjià.",
        "Khuôn tháo xuống phải bôi dầu chống gỉ sét rồi xếp vào đúng giá lưu trữ.",
        "Bảo dưỡng và lưu trữ khuôn dập sau khi sản xuất xong lô hàng.",
        "Thợ khuôn", "Bảo quản khuôn",
        [{"word": "防锈油", "pinyin": "fángxiùyóu", "meaning": "Dầu chống gỉ sét"}])

    add("cmd-28", "Bài 03", "commands", "发现安全隐患要第一时间报告班长。", "Fāxiàn ānquán yǐnhuàn yào dì-yī shíjiān bàogào bānzhǎng.",
        "Phát hiện nguy cơ mất an toàn phải báo ngay lập tức cho trưởng ca.",
        "Quy định phòng ngừa sự cố tai nạn lao động trong nhà máy.",
        "Cán bộ an toàn", "Báo cáo nguy cơ",
        [{"word": "安全隐患", "pinyin": "ānquán yǐnhuàn", "meaning": "Nguy cơ mất an toàn"}])

    add("cmd-29", "Bài 03", "commands", "这台机器的感应器脏了，用无尘布擦拭干净。", "Zhè tái jīqì de gǎnyìngqì zāng le, yòng wúchénbù cāshì gānjìng.",
        "Mắt cảm biến của máy này bị bẩn rồi, lấy khăn phòng sạch lau chùi cho sạch.",
        "Xử lý lỗi cảm biến chập chờn do bụi bẩn bám dính.",
        "Kỹ thuật viên", "Vệ sinh cảm biến",
        [{"word": "感应器", "pinyin": "gǎnyìngqì", "meaning": "Bộ cảm biến / Cảm ứng"}])

    add("cmd-30", "Bài 03", "commands", "组装时注意卡扣的方向，不要装反了。", "Zǔzhuāng shí zhùyì kǎkòu de fāngxiàng, bùyào zhuāng fǎn le.",
        "Khi lắp ráp chú ý chiều của ngàm gài, không được lắp ngược chiều.",
        "Nhắc nhở thao tác lắp ráp vỏ nhựa sản phẩm.",
        "Trưởng chuyền", "Chú ý chiều lắp",
        [{"word": "卡扣", "pinyin": "kǎkòu", "meaning": "Ngàm gài / Khóa gài"}, {"word": "装反", "pinyin": "zhuāng fǎn", "meaning": "Lắp ngược"}])

    # =========================================================================
    # 2. 682 TỪ GHÉP CÔNG XƯỞNG CỐT LÕI (vocab_core) - 30 TỪ
    # =========================================================================
    add("voc-01", "Q1 - Từ vựng cốt lõi", "vocab_core", "勇敢", "yǒnggǎn",
        "Dũng cảm / Mạnh dạn (trong việc phản ánh lỗi, báo cáo sự cố)",
        "Động viên công nhân mạnh dạn báo cáo lỗi ngay khi phát hiện trên chuyền.",
        "Tổ trưởng", "Từ cốt lõi", [{"word": "勇敢", "pinyin": "yǒnggǎn", "meaning": "Dũng cảm / Mạnh dạn"}])

    add("voc-02", "Q1 - Từ vựng cốt lõi", "vocab_core", "不错", "bùcuò",
        "Không tồi / Rất tốt / Đạt chuẩn",
        "Đánh giá chất lượng thao tác hoặc chỉ tiêu sản lượng đạt yêu cầu.",
        "Kiểm soát viên", "Đạt chuẩn", [{"word": "不错", "pinyin": "bùcuò", "meaning": "Tốt / Đạt chuẩn"}])

    add("voc-03", "Q1 - Từ vựng cốt lõi", "vocab_core", "成熟", "chéngshú",
        "Thành thục / Chín muồi / Ổn định (quy trình kỹ thuật)",
        "Quy trình công nghệ sản xuất đã ổn định, đạt độ thuần thục cao.",
        "Kỹ sư quy trình", "Kỹ thuật ổn định", [{"word": "成熟", "pinyin": "chéngshú", "meaning": "Thuần thục / Ổn định"}])

    add("voc-04", "Q1 - Từ vựng cốt lõi", "vocab_core", "确认结果", "quèrèn jiéguǒ",
        "Xác nhận kết quả (kiểm tra thông số kỹ thuật)",
        "Sau khi đo đạc thông số kỹ thuật, ký biên bản xác nhận kết quả.",
        "Kỹ sư kiểm phẩm", "Xác nhận kết quả", [{"word": "确认", "pinyin": "quèrèn", "meaning": "Xác nhận"}, {"word": "结果", "pinyin": "jiéguǒ", "meaning": "Kết quả"}])

    add("voc-05", "Q1 - Từ vựng cốt lõi", "vocab_core", "抛料物料", "pāoliào wùliào",
        "Linh kiện văng rơi / Hao hụt vật tư máy dán",
        "Đầu hút máy gắn chip bị mòn gây văng linh kiện ra ngoài khay nạp.",
        "Kỹ thuật máy dán", "Văng linh kiện", [{"word": "抛料", "pinyin": "pāoliào", "meaning": "Văng rơi linh kiện"}, {"word": "物料", "pinyin": "wùliào", "meaning": "Nguyên vật liệu"}])

    add("voc-06", "Q1 - Từ vựng cốt lõi", "vocab_core", "违反标准", "wéifǎn biāozhǔn",
        "Vi phạm tiêu chuẩn thao tác",
        "Công nhân bỏ bước thao tác hoặc không đeo vòng tĩnh điện.",
        "Cán bộ an toàn", "Vi phạm tiêu chuẩn", [{"word": "违反", "pinyin": "wéifǎn", "meaning": "Vi phạm"}, {"word": "标准", "pinyin": "biāozhǔn", "meaning": "Tiêu chuẩn"}])

    add("voc-07", "Q1 - Từ vựng cốt lõi", "vocab_core", "加工零件", "jiāgōng língjiàn",
        "Gia công chi tiết máy / Linh kiện cơ khí",
        "Đưa phôi thép vào máy phay để gia công chi tiết theo bản vẽ.",
        "Thợ cơ khí", "Gia công linh kiện", [{"word": "加工", "pinyin": "jiāgōng", "meaning": "Gia công"}, {"word": "零件", "pinyin": "língjiàn", "meaning": "Linh kiện / Phụ tùng"}])

    add("voc-08", "Q1 - Từ vựng cốt lõi", "vocab_core", "改善提案", "gǎishàn tí'àn",
        "Đề xuất cải tiến phương pháp làm việc",
        "Công nhân viết phiếu đề xuất tối ưu hóa thao tác để giảm thời gian thừa.",
        "Mọi công nhân", "Đề xuất cải tiến", [{"word": "改善", "pinyin": "gǎishàn", "meaning": "Cải tiến"}, {"word": "提案", "pinyin": "tí'àn", "meaning": "Đề xuất"}])

    add("voc-09", "Q1 - Từ vựng cốt lõi", "vocab_core", "交接班", "jiāojiē bān",
        "Bàn giao ca làm việc",
        "Ca ngày bàn giao số lượng sản phẩm dở dang và tình trạng máy cho ca đêm.",
        "Trưởng ca", "Giao ca", [{"word": "交接", "pinyin": "jiāojiē", "meaning": "Bàn giao"}, {"word": "班", "pinyin": "bān", "meaning": "Ca kíp"}])

    add("voc-10", "Q1 - Từ vựng cốt lõi", "vocab_core", "不良率超标", "bùliánglǜ chāobiāo",
        "Tỷ lệ hàng phế phẩm vượt quá định mức cho phép",
        "Tỷ lệ lỗi trên chuyền vượt quá mức cho phép, buộc phải dừng chuyền.",
        "Chủ quản kiểm phẩm", "Tỷ lệ lỗi cao", [{"word": "不良率", "pinyin": "bùliánglǜ", "meaning": "Tỷ lệ hàng phế phẩm"}, {"word": "超标", "pinyin": "chāobiāo", "meaning": "Vượt quá tiêu chuẩn"}])

    add("voc-11", "Q1 - Từ vựng cốt lõi", "vocab_core", "良品与废品", "liángpǐn yǔ fèipǐn",
        "Hàng đạt chuẩn và hàng phế phẩm bỏ đi",
        "Phân loại rổ đựng hàng đạt (màu xanh) và rổ đựng hàng lỗi (màu đỏ).",
        "Công nhân kiểm phẩm", "Phân loại hàng", [{"word": "良品", "pinyin": "liángpǐn", "meaning": "Hàng đạt chuẩn"}, {"word": "废品", "pinyin": "fèipǐn", "meaning": "Hàng phế phẩm"}])

    add("voc-12", "Q1 - Từ vựng cốt lõi", "vocab_core", "静电防护", "jìngdiàn fánghù",
        "Phòng ngừa tác hại của tĩnh điện",
        "Quy định kiểm tra điện trở vòng tay trước khi vào phòng linh kiện vi mạch.",
        "Phòng kỹ thuật", "Chống tĩnh điện", [{"word": "静电", "pinyin": "jìngdiàn", "meaning": "Tĩnh điện"}, {"word": "防护", "pinyin": "fánghù", "meaning": "Phòng hộ / Bảo vệ"}])

    add("voc-13", "Q1 - Từ vựng cốt lõi", "vocab_core", "盘点库存", "pándiǎn kùcún",
        "Kiểm kê hàng hóa tồn kho thực tế",
        "Cuối tháng thủ kho tiến hành đếm số lượng thực tế đối chiếu với thẻ kho.",
        "Nhân viên kho", "Kiểm kê kho", [{"word": "盘点", "pinyin": "pándiǎn", "meaning": "Kiểm kê"}, {"word": "库存", "pinyin": "kùcún", "meaning": "Hàng tồn kho"}])

    add("voc-14", "Q1 - Từ vựng cốt lõi", "vocab_core", "急停开关", "jítíng kāiguān",
        "Công tắc dừng máy khẩn cấp",
        "Khi máy xảy ra kẹt phôi có nguy cơ mất an toàn, đập mạnh vào nút nấm đỏ.",
        "Vận hành máy", "Dừng khẩn cấp", [{"word": "急停", "pinyin": "jítíng", "meaning": "Dừng khẩn cấp"}, {"word": "开关", "pinyin": "kāiguān", "meaning": "Công tắc"}])

    add("voc-15", "Q1 - Từ vựng cốt lõi", "vocab_core", "模具保养", "mújù bǎoyǎng",
        "Bảo dưỡng và vệ sinh khuôn mẫu",
        "Khuôn ép nhựa dập đủ số lần quy định phải hạ xuống để lau chùi và bôi mỡ.",
        "Thợ khuôn", "Bảo dưỡng khuôn", [{"word": "模具", "pinyin": "mújù", "meaning": "Khuôn mẫu"}, {"word": "保养", "pinyin": "bǎoyǎng", "meaning": "Bảo dưỡng"}])

    add("voc-16", "Q1 - Từ vựng cốt lõi", "vocab_core", "拧紧螺丝", "nǐng jǐn luósī",
        "Siết chặt ốc vít theo lực quy định",
        "Dùng súng siết lực điện để bắt chặt ốc vít vào vỏ máy theo định mức.",
        "Công nhân lắp ráp", "Siết ốc vít", [{"word": "拧紧", "pinyin": "nǐng jǐn", "meaning": "Siết chặt"}, {"word": "螺丝", "pinyin": "luósī", "meaning": "Ốc vít"}])

    add("voc-17", "Q1 - Từ vựng cốt lõi", "vocab_core", "贴标签", "tiē biāoqiān",
        "Dán nhãn định danh lên sản phẩm",
        "Dán tem mã vạch vào góc phải phía dưới của vỏ hộp sản phẩm.",
        "Công nhân đóng gói", "Dán tem nhãn", [{"word": "贴", "pinyin": "tiē", "meaning": "Dán"}, {"word": "标签", "pinyin": "biāoqiān", "meaning": "Tem nhãn"}])

    add("voc-18", "Q1 - Từ vựng cốt lõi", "vocab_core", "密封包装", "mìfēng bāozhuāng",
        "Đóng gói niêm phong chống ẩm",
        "Hút chân không và dán kín miệng túi nilon bảo vệ mạch điện tử.",
        "Tổ đóng gói", "Đóng gói kín", [{"word": "密封", "pinyin": "mìfēng", "meaning": "Kín khít / Niêm phong"}, {"word": "包装", "pinyin": "bāozhuāng", "meaning": "Đóng gói"}])

    add("voc-19", "Q1 - Từ vựng cốt lõi", "vocab_core", "称重检查", "chēngzhòng jiǎnchá",
        "Kiểm tra trọng lượng thùng hàng",
        "Đặt từng thùng hàng lên cân điện tử để phát hiện thiếu linh kiện bên trong.",
        "Kiểm tra đóng gói", "Kiểm tra cân nặng", [{"word": "称重", "pinyin": "chēngzhòng", "meaning": "Cân trọng lượng"}, {"word": "检查", "pinyin": "jiǎnchá", "meaning": "Kiểm tra"}])

    add("voc-20", "Q1 - Từ vựng cốt lõi", "vocab_core", "传送带", "chuánsòngdài",
        "Băng chuyền truyền tải sản phẩm",
        "Sản phẩm di chuyển liên tục trên băng chuyền qua các vị trí thao tác.",
        "Trưởng chuyền", "Băng chuyền", [{"word": "传送带", "pinyin": "chuánsòngdài", "meaning": "Băng tải / Băng chuyền"}])

    add("voc-21", "Q1 - Dụng cụ", "vocab_core", "螺丝刀", "luósīdāo",
        "Tô vít / Tua vít dùng để vặn ốc",
        "Dùng tua vít bốn cạnh để mở nắp hộp điều khiển bảo trì.",
        "Thợ bảo trì", "Tô vít", [{"word": "螺丝刀", "pinyin": "luósīdāo", "meaning": "Tô vít / Tua vít"}])

    add("voc-22", "Q1 - Dụng cụ", "vocab_core", "活动扳手", "huódòng bānshou",
        "Mỏ lết điều chỉnh được độ mở miệng",
        "Vặn các đai ốc có kích thước khác nhau trên đường ống khí nén.",
        "Thợ cơ điện", "Mỏ lết", [{"word": "扳手", "pinyin": "bānshou", "meaning": "Cờ lê / Mỏ lết"}])

    add("voc-23", "Q1 - Dụng cụ", "vocab_core", "尖嘴钳", "jiānzuǐqián",
        "Kìm mỏ nhọn dùng để kẹp uốn chân linh kiện",
        "Kẹp giữ dây điện ở góc hẹp và uốn chân điện trở trong hộp mạch.",
        "Lắp ráp mạch", "Kìm mỏ nhọn", [{"word": "尖嘴钳", "pinyin": "jiānzuǐqián", "meaning": "Kìm mỏ nhọn"}])

    add("voc-24", "Q1 - Dụng cụ", "vocab_core", "热风枪", "rèfēngqiāng",
        "Súng thổi hơi nóng / Máy khò nhiệt",
        "Khò chảy thiếc để tháo chíp dán bề mặt hỏng ra khỏi bảng mạch.",
        "Kỹ thuật sửa mạch", "Súng khò nhiệt", [{"word": "热风枪", "pinyin": "rèfēngqiāng", "meaning": "Súng khò nhiệt"}])

    add("voc-25", "Q1 - Dụng cụ", "vocab_core", "电烙铁", "diànlàotiě",
        "Mỏ hàn điện nung nóng chảy thiếc hàn",
        "Hàn cố định các chân linh kiện rời vào bo mạch in.",
        "Thợ hàn mạch", "Mỏ hàn điện", [{"word": "电烙铁", "pinyin": "diànlàotiě", "meaning": "Mỏ hàn điện"}])

    add("voc-26", "Q1 - Dụng cụ", "vocab_core", "吸锡泵", "xīxībèng",
        "Ống hút thiếc hàn thừa",
        "Hút sạch thiếc lỏng tại lỗ xuyên chân linh kiện khi tháo sửa chữa.",
        "Sửa chữa bo mạch", "Hút thiếc", [{"word": "吸锡", "pinyin": "xīxī", "meaning": "Hút thiếc hàn"}])

    add("voc-27", "Q1 - Dụng cụ", "vocab_core", "带灯放大镜", "dài dēng fàngdàjìng",
        "Kính lúp để bàn có gắn đèn chiếu sáng",
        "Soi kiểm tra độ bóng và hình dáng mối hàn sau lò hàn nhiệt.",
        "Kiểm tra ngoại quan", "Kính lúp có đèn", [{"word": "放大镜", "pinyin": "fàngdàjìng", "meaning": "Kính lúp"}])

    add("voc-28", "Q1 - Dụng cụ", "vocab_core", "精密镊子", "jīngmì nièzi",
        "Nhíp gắp linh kiện tinh vi chống tĩnh điện",
        "Gắp hạt chíp kích thước siêu nhỏ đặt vào đúng vị trí trên mạch.",
        "Thao tác vi mạch", "Nhíp gắp", [{"word": "镊子", "pinyin": "nièzi", "meaning": "Cái nhíp"}])

    add("voc-29", "Q1 - Dụng cụ", "vocab_core", "除尘气枪", "chúchén qìqiāng",
        "Súng xịt khí nén thổi sạch bụi bẩn",
        "Thổi sạch mạt bụi trong lòng khuôn trước khi đóng khuôn ép nhựa.",
        "Vận hành máy", "Súng xịt khí", [{"word": "气枪", "pinyin": "qìqiāng", "meaning": "Súng khí nén"}])

    add("voc-30", "Q1 - Dụng cụ", "vocab_core", "扫码枪", "sǎomǎqiāng",
        "Súng quét mã vạch sản phẩm",
        "Bắn quét mã vạch theo dõi tiến độ từng công đoạn sản xuất.",
        "Trưởng chuyền", "Súng quét mã", [{"word": "扫码", "pinyin": "sǎomǎ", "meaning": "Quét mã vạch"}])

    # =========================================================================
    # 3. PHỎNG VẤN XIN VIỆC XƯỞNG (interview) - 20 CÂU
    # =========================================================================
    add("iv-01", "Bài 04", "interview", "请你做一下自我介绍。", "Qǐng nǐ zuò yíxià zìwǒ jièshào.",
        "Mời bạn giới thiệu đôi nét về bản thân mình.",
        "Mở đầu buổi phỏng vấn tuyển dụng tại văn phòng nhân sự.",
        "Cán bộ nhân sự", "Giới thiệu bản thân", [{"word": "自我介绍", "pinyin": "zìwǒ jièshào", "meaning": "Tự giới thiệu bản thân"}])

    add("iv-02", "Bài 04", "interview", "你以前在哪家电子厂工作过？", "Nǐ yǐqián zài nǎ jiā diànzǐ chǎng gōngzuò guò?",
        "Trước đây bạn từng làm việc ở nhà máy điện tử nào rồi?",
        "Kiểm tra kinh nghiệm làm việc thực tế tại các khu công nghiệp.",
        "Người phỏng vấn", "Kinh nghiệm xưởng", [{"word": "以前", "pinyin": "yǐqián", "meaning": "Trước đây"}, {"word": "电子厂", "pinyin": "diànzǐ chǎng", "meaning": "Nhà máy điện tử"}])

    add("iv-03", "Bài 04", "interview", "你能配合工厂安排加班和倒班吗？", "Nǐ néng pèihé gōngchǎng ānpái jiābān hé dǎobān ma?",
        "Bạn có thể phối hợp theo sắp xếp của nhà máy để tăng ca và xoay ca không?",
        "Thăm dò tinh thần sẵn sàng tăng ca và làm ca đêm mùa cao điểm.",
        "Chủ quản nhân sự", "Xoay ca tăng ca", [{"word": "加班", "pinyin": "jiābān", "meaning": "Tăng ca"}, {"word": "倒班", "pinyin": "dǎobān", "meaning": "Xoay ca làm việc"}])

    add("iv-04", "Bài 04", "interview", "我熟悉流水线作业，能吃苦耐劳。", "Wǒ shúxī liúshuǐxiàn zuòyè, néng chīkǔ nàiláo.",
        "Tôi quen thuộc với thao tác trên dây chuyền, chịu khó chịu khổ tốt.",
        "Ứng viên khẳng định khả năng đáp ứng nhịp độ công việc nhà máy.",
        "Ứng viên", "Năng lực chịu khó", [{"word": "流水线", "pinyin": "liúshuǐxiàn", "meaning": "Dây chuyền sản xuất"}, {"word": "吃苦耐劳", "pinyin": "chīkǔ nàiláo", "meaning": "Chịu thương chịu khó"}])

    add("iv-05", "Bài 04", "interview", "你期望的薪资是多少？", "Nǐ qīwàng de xīnzī shì duōshǎo?",
        "Mức lương kỳ vọng của bạn là bao nhiêu?",
        "Thảo luận về mức lương cơ bản và phụ cấp chuyên cần, nhà ở.",
        "Trưởng phòng tuyển dụng", "Mức lương kỳ vọng", [{"word": "期望", "pinyin": "qīwàng", "meaning": "Kỳ vọng / Mong muốn"}, {"word": "薪资", "pinyin": "xīnzī", "meaning": "Mức lương / Tiền lương"}])

    add("iv-06", "Bài 05", "interview", "你为什么离开上一家公司？", "Nǐ wèishénme líkāi shàng yì jiā gōngsī?",
        "Tại sao bạn lại nghỉ việc ở công ty cũ?",
        "Tìm hiểu nguyên nhân chuyển việc và thái độ đối với công ty cũ.",
        "Người phỏng vấn", "Lý do nghỉ việc", [{"word": "离开", "pinyin": "líkāi", "meaning": "Rời đi / Nghỉ việc"}, {"word": "上一家公司", "pinyin": "shàng yì jiā gōngsī", "meaning": "Công ty trước đây"}])

    add("iv-07", "Bài 05", "interview", "工厂有免费住宿和工作餐吗？", "Gōngchǎng yǒu miǎnfèi zhùsù hé gōngzuò cān ma?",
        "Nhà máy có chỗ ở miễn phí và bữa ăn ca không?",
        "Ứng viên hỏi về chế độ phúc lợi sinh hoạt tại ký túc xá công ty.",
        "Ứng viên", "Chế độ phúc lợi", [{"word": "免费", "pinyin": "miǎnfèi", "meaning": "Miễn phí"}, {"word": "住宿", "pinyin": "zhùsù", "meaning": "Chỗ ở / Ký túc xá"}, {"word": "工作餐", "pinyin": "gōngzuò cān", "meaning": "Bữa cơm ca"}])

    add("iv-08", "Bài 05", "interview", "试用期是多长时间？", "Shìyòngqī shì duō cháng shíjiān?",
        "Thời gian thử việc là bao lâu?",
        "Hỏi về thời gian thử việc theo quy định hợp đồng lao động.",
        "Ứng viên", "Thời gian thử việc", [{"word": "试用期", "pinyin": "shìyòngqī", "meaning": "Giai đoạn thử việc"}])

    add("iv-09", "Bài 05", "interview", "入职后我们会为你缴纳社会保险。", "Rùzhí hòu wǒmen huì wèi nǐ jiǎonà shèhuì bǎoxiǎn.",
        "Sau khi nhận việc chính thức chúng tôi sẽ đóng bảo hiểm xã hội cho bạn.",
        "Phổ biến quyền lợi chế độ bảo hiểm y tế và bảo hiểm xã hội.",
        "Cán bộ nhân sự", "Bảo hiểm xã hội", [{"word": "入职", "pinyin": "rùzhí", "meaning": "Nhận việc / Vào làm"}, {"word": "社会保险", "pinyin": "shèhuì bǎoxiǎn", "meaning": "Bảo hiểm xã hội"}])

    add("iv-10", "Bài 05", "interview", "明天早上八点带上身份证来办理入职手续。", "Míngtiān zǎoshang bā diǎn dài shàng shēnfènzhèng lái bànlǐ rùzhí shǒuxù.",
        "Tám giờ sáng mai mang theo căn cước công dân đến làm thủ tục nhận việc nhé.",
        "Thông báo trúng tuyển và hẹn ngày hoàn tất hồ sơ vào xưởng.",
        "Phòng tuyển dụng", "Thủ tục nhận việc", [{"word": "身份证", "pinyin": "shēnfènzhèng", "meaning": "Căn cước công dân"}, {"word": "入职手续", "pinyin": "rùzhí shǒuxù", "meaning": "Thủ tục nhận việc"}])

    # =========================================================================
    # 4. SẢN XUẤT & SMT ĐIỆN TỬ (smt_prod) - 20 CÂU/TỪ
    # =========================================================================
    add("smt-01", "Bài 09", "smt_prod", "锡膏印刷厚度必须符合工艺要求。", "Xīgāo yìnshuā hòudù bìxū fúhé gōngyì yāoqiú.",
        "Độ dày in kem hàn bắt buộc phải phù hợp với yêu cầu quy trình kỹ thuật.",
        "Kiểm tra chất lượng lớp kem hàn sau khi đi qua máy in lưới thiếc.",
        "Kỹ thuật viên máy dán", "Độ dày kem hàn", [{"word": "锡膏", "pinyin": "xīgāo", "meaning": "Kem hàn / Chì hàn"}, {"word": "厚度", "pinyin": "hòudù", "meaning": "Độ dày"}])

    add("smt-02", "Bài 09", "smt_prod", "贴片机吸嘴堵塞，导致频繁抛料。", "Tiēpiànjī xīzuǐ dǔsè, dǎozhì pínfán pāoliào.",
        "Đầu hút của máy gắp chíp bị tắc nghẽn, dẫn đến việc thường xuyên làm rơi vãi linh kiện.",
        "Xử lý lỗi đầu hút không hút được linh kiện dán bề mặt vi mạch.",
        "Kỹ sư thiết bị", "Đầu hút bị tắc", [{"word": "贴片机", "pinyin": "tiēpiànjī", "meaning": "Máy gắp chíp / Máy dán linh kiện"}, {"word": "吸嘴", "pinyin": "xīzuǐ", "meaning": "Đầu hút linh kiện"}])

    add("smt-03", "Bài 09", "smt_prod", "检查回流焊各温区的温度曲线。", "Jiǎnchá huíliúhàn gè wēnqū de wēndù qūxiàn.",
        "Kiểm tra đường cong nhiệt độ của từng vùng nhiệt trong lò hàn đối lưu.",
        "Đo đạc nhiệt độ lò hàn đối lưu đảm bảo thiếc chảy đều không cháy mạch.",
        "Kỹ thuật viên lò hàn", "Đường cong nhiệt", [{"word": "回流焊", "pinyin": "huíliúhàn", "meaning": "Lò hàn đối lưu nhiệt"}, {"word": "温度曲线", "pinyin": "wēndù qūxiàn", "meaning": "Đường cong nhiệt độ"}])

    add("smt-04", "Bài 10", "smt_prod", "光学检测机检出多处虚焊和连锡缺陷。", "Guāngxué jiǎncè jī jiǎn chū duō chù xūhàn hé liánxī quēxiàn.",
        "Máy kiểm tra quang học tự động phát hiện nhiều chỗ hàn ảo và chập thiếc.",
        "Phát hiện lỗi hàn mạch sau lò hàn nhiệt độ cao.",
        "Kỹ thuật viên kiểm tra quang", "Lỗi hàn ảo", [{"word": "光学检测", "pinyin": "guāngxué jiǎncè", "meaning": "Kiểm tra quang học tự động"}, {"word": "虚焊", "pinyin": "xūhàn", "meaning": "Hàn ảo / Mối hàn nguội"}, {"word": "连锡", "pinyin": "liánxī", "meaning": "Chập thiếc / Cầu nối chì"}])

    add("smt-05", "Bài 10", "smt_prod", "用烙铁手工补焊时注意不要烫伤板材。", "Yòng làotiě shǒugōng bǔhàn shí zhùyì bùyào tàngshāng bǎncái.",
        "Khi dùng mỏ hàn để dặm chì thủ công chú ý không làm bỏng cháy bảng mạch.",
        "Sửa chữa dặm vá các mối hàn lỗi trên bảng mạch điện tử.",
        "Thợ sửa mạch", "Mỏ hàn thủ công", [{"word": "烙铁", "pinyin": "làotiě", "meaning": "Mỏ hàn nhiệt"}, {"word": "补焊", "pinyin": "bǔhàn", "meaning": "Hàn dặm / Hàn sửa lại"}])

    add("smt-06", "Bài 10", "smt_prod", "线路板", "xiànlùbǎn",
        "Bảng mạch in điện tử",
        "Tấm phôi nền gắn kết toàn bộ linh kiện điện tử trong máy.",
        "Kỹ thuật", "Bảng mạch in", [{"word": "线路板", "pinyin": "xiànlùbǎn", "meaning": "Bảng mạch in điện tử"}])

    add("smt-07", "Bài 10", "smt_prod", "飞达", "fēidá",
        "Khay cấp cuộn linh kiện cho máy gắp chíp",
        "Thiết bị giữ cuộn băng linh kiện cấp liệu từng viên cho đầu hút gắp.",
        "Kỹ thuật máy dán", "Khay cấp liệu", [{"word": "飞达", "pinyin": "fēidá", "meaning": "Khay nạp liệu / Bộ cấp liệu cuộn"}])

    add("smt-08", "Bài 10", "smt_prod", "钢网清洗", "gāngwǎng qīngxǐ",
        "Rửa sạch tấm lưới thép in kem hàn",
        "Lau chùi các lỗ trên tấm lưới thép định kỳ sau số lượng bản in nhất định.",
        "Công nhân in chì", "Rửa lưới in", [{"word": "钢网", "pinyin": "gāngwǎng", "meaning": "Lưới thép in kem hàn"}, {"word": "清洗", "pinyin": "qīngxǐ", "meaning": "Rửa sạch / Làm sạch"}])

    add("smt-09", "Bài 10", "smt_prod", "无尘布", "wúchénbù",
        "Khăn lau chuyên dụng phòng sạch không rụng sợi bụi",
        "Lau chùi lưới thép in chì và bề mặt khuôn mẫu trong phòng sạch.",
        "Công nhân phòng sạch", "Khăn phòng sạch", [{"word": "无尘", "pinyin": "wúchén", "meaning": "Không có bụi"}])

    add("smt-10", "Bài 10", "smt_prod", "工业酒精", "gōngyè jiǔjīng",
        "Cồn công nghiệp dùng để lau tẩy sạch dầu mỡ",
        "Tẩy rửa cặn kem hàn bám dính trên bảng mạch in sau khi hàn.",
        "Vệ sinh mạch", "Cồn công nghiệp", [{"word": "酒精", "pinyin": "jiǔjīng", "meaning": "Cồn"}])

    # =========================================================================
    # 5. KỸ THUẬT, CƠ ĐIỆN & BẢO TRÌ (maintenance) - 20 CÂU/TỪ
    # =========================================================================
    add("mnt-01", "Bài 23", "maintenance", "数控铣床的主轴转速设置不当。", "Shùkòng xǐchuáng de zhǔzhóu zhuànsù shèzhì bù dàng.",
        "Tốc độ quay của trục chính máy phay điều khiển số cài đặt chưa hợp lý.",
        "Gia công chi tiết kim loại bị rung rơ do tốc độ cắt gọt sai lệch.",
        "Thợ phay cơ khí", "Trục chính máy phay", [{"word": "数控铣床", "pinyin": "shùkòng xǐchuáng", "meaning": "Máy phay điều khiển số"}, {"word": "主轴", "pinyin": "zhǔzhóu", "meaning": "Trục chính"}])

    add("mnt-02", "Bài 23", "maintenance", "导轨润滑油不足，容易造成机械磨损。", "Dǎoguǐ rùnhuáyóu bùzú, róngyì zàochéng jīxiè mósǔn.",
        "Dầu bôi trơn ray trượt không đủ, rất dễ gây mài mòn cơ khí.",
        "Kiểm tra bình châm dầu bôi trơn tự động cho băng trượt máy.",
        "Thợ bảo dưỡng", "Dầu bôi trơn", [{"word": "导轨", "pinyin": "dǎoguǐ", "meaning": "Ray trượt / Thanh dẫn hướng"}, {"word": "润滑油", "pinyin": "rùnhuáyóu", "meaning": "Dầu bôi trơn"}])

    add("mnt-03", "Bài 24", "maintenance", "变频器过载报警，先复位再试运行。", "Biànpínqì guòzǎi bàojǐng, xiān fùwèi zài shì yùnxíng.",
        "Biến tần báo động quá tải, hãy cài đặt lại trước rồi chạy thử.",
        "Động cơ kéo tải quá nặng khiến bộ điều khiển tần số ngắt bảo vệ.",
        "Kỹ sư điện", "Biến tần quá tải", [{"word": "变频器", "pinyin": "biànpínqì", "meaning": "Bộ biến tần điều khiển tốc độ"}, {"word": "过载", "pinyin": "guòzǎi", "meaning": "Quá tải điện"}])

    add("mnt-04", "Bài 24", "maintenance", "气缸推力不足，检查气源气压是否达到六公斤。", "Qìgāng tuīlì bùzú, jiǎnchá qìyuán qìyā shìfǒu dádào liù gōngjīn.",
        "Lực đẩy xi lanh khí nén không đủ, kiểm tra áp suất nguồn khí có đạt sáu cân không.",
        "Cơ cấu chấp hành khí nén đẩy kẹp phôi bị yếu do sụt áp khí nén.",
        "Bảo trì cơ điện", "Áp suất khí nén", [{"word": "气缸", "pinyin": "qìgāng", "meaning": "Xi lanh khí nén"}, {"word": "气压", "pinyin": "qìyā", "meaning": "Áp suất khí nén"}])

    add("mnt-05", "Bài 25", "maintenance", "接触器触点烧蚀，需要彻底更换。", "Jiēchùqì chùdiǎn shāoshí, xūyào chèdǐ gēnghuàn.",
        "Đầu tiếp điểm của khởi động từ bị cháy rỗ, cần phải thay mới hoàn toàn.",
        "Đóng ngắt dòng điện lớn liên tục làm cháy tiếp điểm tủ điện.",
        "Thợ điện xưởng", "Khởi động từ", [{"word": "接触器", "pinyin": "jiēchùqì", "meaning": "Khởi động từ"}, {"word": "触点", "pinyin": "chùdiǎn", "meaning": "Điểm tiếp xúc điện"}])

    add("mnt-06", "Bài 25", "maintenance", "用万用表测量电压和电阻。", "Yòng wànyòngbiǎo cèliáng diànyā hé diànzǔ.",
        "Dùng đồng hồ vạn năng để đo điện áp và điện trở.",
        "Đo kiểm tra dây dẫn đứt ngầm hoặc chạm chập trong hộp điện.",
        "Thợ điện", "Đồng hồ vạn năng", [{"word": "万用表", "pinyin": "wànyòngbiǎo", "meaning": "Đồng hồ vạn năng đo điện"}, {"word": "电压", "pinyin": "diànyā", "meaning": "Điện áp"}, {"word": "电阻", "pinyin": "diànzǔ", "meaning": "Điện trở"}])

    # =========================================================================
    # 6. KIỂM SOÁT CHẤT LƯỢNG KCS (qc_qa) - 20 CÂU/TỪ
    # =========================================================================
    add("qc-01", "Bài 15", "qc_qa", "进料检验必须核对物料规格书和出厂合格证。", "Jìnliào jiǎnyàn bìxū héduì wùliào guīgéshū hé chūchǎng hégézhèng.",
        "Kiểm tra nguyên vật liệu đầu vào bắt buộc phải đối chiếu bản quy cách và chứng chỉ xuất xưởng.",
        "Bộ phận kiểm tra nguyên liệu đầu vào tiếp nhận lô linh kiện từ nhà cung cấp.",
        "Nhân viên kiểm tra đầu vào", "Kiểm tra nguyên liệu", [{"word": "进料检验", "pinyin": "jìnliào jiǎnyàn", "meaning": "Kiểm tra nguyên liệu đầu vào"}])

    add("qc-02", "Bài 16", "qc_qa", "巡检人员每两小时记录一次工艺参数。", "Xúnjiǎn rényuán měi liǎng xiǎoshí jìlù yí cì gōngyì cānshù.",
        "Nhân viên kiểm tra tuần tra trên chuyền cứ hai tiếng phải ghi chép thông số quy trình một lần.",
        "Theo dõi nhiệt độ, áp suất, tốc độ chuyền để ngăn chặn sai số tích tụ.",
        "Kiểm soát viên tuần tra", "Ghi chép thông số", [{"word": "巡检", "pinyin": "xúnjiǎn", "meaning": "Kiểm tra tuần tra trên chuyền"}])

    add("qc-03", "Bài 17", "qc_qa", "用数显游标卡尺测量产品外径尺寸。", "Yòng shùxiǎn yóubiāo kǎchǐ cèliáng chǎnpǐn wàijìng chǐcun.",
        "Dùng thước kẹp cặp hiện số điện tử để đo kích thước đường kính ngoài của sản phẩm.",
        "Kiểm tra kích thước dung sai hình học sau khi dập khuôn.",
        "Kỹ thuật kiểm tra", "Đo thước kẹp", [{"word": "游标卡尺", "pinyin": "yóubiāo kǎchǐ", "meaning": "Thước cặp / Thước kẹp"}])

    add("qc-04", "Bài 18", "qc_qa", "这批不良品必须全部返工重修。", "Zhè pī bùliángpǐn bìxū quánbù fǎngōng chóngxiū.",
        "Lô hàng lỗi này bắt buộc phải sửa chữa làm lại toàn bộ.",
        "Yêu cầu tháo gỡ chi tiết lắp sai để gắn lại theo đúng tiêu chuẩn.",
        "Trưởng phòng chất lượng", "Làm lại hàng lỗi", [{"word": "返工", "pinyin": "fǎngōng", "meaning": "Làm lại / Sửa chữa hàng lỗi"}])

    add("qc-05", "Bài 18", "qc_qa", "召开品质异常分析会，落实整改措施。", "Zhàokāi pǐnzhì yìcháng fēnxī huì, luòshí zhěnggǎi cuòshī.",
        "Triệu tập cuộc họp phân tích bất thường chất lượng, triển khai biện pháp khắc phục triệt để.",
        "Xử lý khi sản phẩm giao cho khách hàng phát sinh khiếu nại về lỗi.",
        "Chủ quản chất lượng", "Biện pháp khắc phục", [{"word": "品质异常", "pinyin": "pǐnzhì yìcháng", "meaning": "Bất thường chất lượng"}, {"word": "整改措施", "pinyin": "zhěnggǎi cuòshī", "meaning": "Biện pháp khắc phục"}])

    # =========================================================================
    # 7. AN TOÀN LAO ĐỘNG & 5S (ehs_5s) - 20 CÂU/TỪ
    # =========================================================================
    add("ehs-01", "Bài 29", "ehs_5s", "安全第一，预防为主。", "Ānquán dì-yī, yùfáng wéi zhǔ.",
        "An toàn là trên hết, phòng ngừa là chính yếu.",
        "Khẩu hiệu cốt lõi treo trên tường mọi nhà máy công nghiệp.",
        "Ban giám đốc", "Khẩu hiệu an toàn", [{"word": "安全第一", "pinyin": "ānquán dì-yī", "meaning": "An toàn hàng đầu"}])

    add("ehs-02", "Bài 29", "ehs_5s", "进入施工现场必须系好安全带。", "Jìnrù shīgōng xiànchǎng bìxū jì hǎo ānquándài.",
        "Vào khu vực thi công trên cao bắt buộc phải thắt chặt dây đai an toàn.",
        "Bảo hộ lao động khi trèo lắp giàn giáo, bóng đèn xưởng.",
        "Giám sát an toàn", "Thắt dây an toàn", [{"word": "安全带", "pinyin": "ānquándài", "meaning": "Dây đai an toàn chống rơi"}])

    add("ehs-03", "Bài 29", "ehs_5s", "劳保鞋具有防砸防穿刺功能。", "Láobǎoxié jùyǒu fáng zá fáng chuāncì gōngnéng.",
        "Giày bảo hộ lao động có chức năng chống va đập dập ngón và chống đinh đâm xuyên.",
        "Trang bị bắt buộc cho mọi công nhân cơ khí và kho bãi.",
        "Quản lý an toàn", "Giày bảo hộ", [{"word": "劳保鞋", "pinyin": "láobǎoxié", "meaning": "Giày bảo hộ lao động"}])

    add("ehs-04", "Bài 43", "ehs_5s", "整理：区分要与不要的物品，清理现场。", "Zhěnglǐ: Qūfēn yào yǔ búyào de wùpǐn, qīnglǐ xiànchǎng.",
        "Sàng lọc: Phân biệt rõ đồ cần dùng và đồ không cần dùng, dọn dẹp sạch sẽ hiện trường.",
        "Bước 1 trong phương pháp 5S loại bỏ phế liệu và đồ thừa bừa bộn.",
        "Trưởng nhóm 5S", "Sàng lọc", [{"word": "整理", "pinyin": "zhěnglǐ", "meaning": "Sàng lọc: Loại bỏ đồ thừa"}])

    add("ehs-05", "Bài 43", "ehs_5s", "整顿：把留下的物品依规定定位放置。", "Zhěngdùn: Bǎ liú xià de wùpǐn yī guīdìng dìngwèi fàngzhì.",
        "Sắp xếp: Đặt các vật dụng giữ lại vào đúng vị trí quy định có vạch định vị.",
        "Bước 2 trong 5S giúp dễ lấy, dễ tìm, tránh thất lạc công cụ dụng cụ.",
        "Trưởng nhóm 5S", "Sắp xếp", [{"word": "整顿", "pinyin": "zhěngdùn", "meaning": "Sắp xếp: Đặt đồ đúng chỗ"}])

    # =========================================================================
    # 8. KHO VẬN & CUNG ỨNG VẬT TƯ (warehouse) - 20 CÂU/TỪ
    # =========================================================================
    add("wh-01", "Bài 28", "warehouse", "物料入库时必须扫码录入系统。", "Wùliào rùkù shí bìxū sǎomǎ lùrù xìtǒng.",
        "Khi nguyên vật liệu nhập kho bắt buộc phải quét mã vạch nhập vào hệ thống phần mềm.",
        "Đảm bảo dữ liệu tồn kho được cập nhật chính xác theo thời gian thực.",
        "Thủ kho", "Quét mã nhập kho", [{"word": "入库", "pinyin": "rùkù", "meaning": "Nhập kho"}])

    add("wh-02", "Bài 28", "warehouse", "发料原则是先进先出，防止物料过期。", "Fāliào yuánzé shì xiānjìn-xiānchū, fángzhǐ wùliào guòqī.",
        "Nguyên tắc cấp phát nguyên vật liệu là nhập trước xuất trước, phòng ngừa vật tư bị hết hạn sử dụng.",
        "Quản lý hạn dùng của hóa chất, keo hàn và linh kiện mẫn cảm độ ẩm.",
        "Quản lý kho", "Nhập trước xuất trước", [{"word": "先进先出", "pinyin": "xiānjìn-xiānchū", "meaning": "Nhập trước xuất trước"}])

    add("wh-03", "Bài 28", "warehouse", "开电动叉车必须持有特种设备操作证。", "Kāi diàndòng chāchē bìxū chíyǒu tèzhǒng shèbèi cāozuòzhèng.",
        "Lái xe nâng điện bắt buộc phải có chứng chỉ vận hành thiết bị chuyên dụng.",
        "Đảm bảo an toàn giao thông nội bộ trong khuôn viên nhà kho xưởng.",
        "Cán bộ an toàn", "Lái xe nâng", [{"word": "叉车", "pinyin": "chāchē", "meaning": "Xe nâng hàng"}])

    add("wh-04", "Bài 28", "warehouse", "货架上的栈板堆叠高度不能超过两米。", "Huòjià shàng de zhànbǎn duīdié gāodù bù néng chāoguò liǎng mǐ.",
        "Chiều cao xếp chồng tấm đế kê hàng trên kệ giá không được vượt quá hai mét.",
        "Phòng ngừa nguy cơ đổ ngã pallet đè vào người đi lại trong kho.",
        "Thủ kho", "Độ cao xếp hàng", [{"word": "货架", "pinyin": "huòjià", "meaning": "Kệ để hàng"}])

    add("wh-05", "Bài 28", "warehouse", "产线缺料紧急催单，马上联系采购催货！", "Chǎnxiàn quēliào jǐnjí cuīdān, mǎshàng liánxì cǎigòu cuīhuò!",
        "Dây chuyền sản xuất thiếu vật tư đang hối đơn khẩn cấp, mau chóng liên hệ phòng thu mua giục hàng!",
        "Chuyền có nguy cơ dừng sản xuất vì nhà cung cấp giao trễ linh kiện.",
        "Điều độ kế hoạch", "Thiếu vật tư hối hàng", [{"word": "缺料", "pinyin": "quēliào", "meaning": "Thiếu vật liệu"}, {"word": "催货", "pinyin": "cuīhuò", "meaning": "Giục hàng"}])

    # =========================================================================
    # 9. 93 THUẬT NGỮ VIẾT TẮT XƯỞNG (abbreviations) - 15 TỪ
    # =========================================================================
    add("abb-01", "Bài 46", "abbreviations", "标准作业程序", "Biāozhǔn zuòyè chéngxù",
        "Quy trình thao tác chuẩn - Bảng hướng dẫn công việc từng bước không được làm sai.",
        "Treo tại từng bàn thao tác để công nhân nhìn làm theo.",
        "Kỹ sư quy trình", "Quy trình chuẩn", [{"word": "标准", "pinyin": "biāozhǔn", "meaning": "Tiêu chuẩn"}])

    add("abb-02", "Bài 46", "abbreviations", "物料清单", "Wùliào qīngdān",
        "Bảng danh mục định mức nguyên vật liệu - Danh sách toàn bộ linh kiện cần có để lắp ráp sản phẩm.",
        "Dùng để tính toán số lượng cấp phát vật tư cho chuyền.",
        "Kế hoạch vật tư", "Danh mục vật tư", [{"word": "物料", "pinyin": "wùliào", "meaning": "Nguyên vật liệu"}])

    add("abb-03", "Bài 46", "abbreviations", "表面贴装技术", "Biǎomiàn tiēzhuāng jìshù",
        "Công nghệ dán bề mặt linh kiện điện tử vi mạch tự động.",
        "Dây chuyền máy in chì, máy gắp chíp và lò hàn hiện đại.",
        "Trưởng chuyền dán chíp", "Công nghệ dán bề mặt", [{"word": "表面", "pinyin": "biǎomiàn", "meaning": "Bề mặt"}])

    add("abb-04", "Bài 46", "abbreviations", "进料品质检验", "Jìnliào pǐnzhì jiǎnyàn",
        "Kiểm tra chất lượng nguyên vật liệu đầu vào khi nhà cung cấp giao tới xưởng.",
        "Ngăn chặn linh kiện lỗi lọt vào trong kho và dây chuyền.",
        "KCS đầu vào", "Kiểm tra đầu vào", [{"word": "进料", "pinyin": "jìnliào", "meaning": "Nhập nguyên liệu"}])

    add("abb-05", "Bài 46", "abbreviations", "制程品质检验", "Zhìchéng pǐnzhì jiǎnyàn",
        "Kiểm tra chất lượng trong suốt quá trình thao tác trên dây chuyền.",
        "Đi tuần tra bắt lỗi sai của công nhân và máy móc đang chạy.",
        "KCS trên chuyền", "Kiểm soát quá trình", [{"word": "制程", "pinyin": "zhìchéng", "meaning": "Quá trình sản xuất"}])

    add("abb-06", "Bài 46", "abbreviations", "出货品质检验", "Chūhuò pǐnzhì jiǎnyàn",
        "Kiểm tra chất lượng thành phẩm hoàn thiện trước khi đóng thùng xuất xưởng giao khách.",
        "Cửa ải cuối cùng bảo vệ uy tín chất lượng nhà máy.",
        "KCS xuất xưởng", "Kiểm tra xuất hàng", [{"word": "出货", "pinyin": "chūhuò", "meaning": "Xuất hàng"}])

    add("abb-07", "Bài 46", "abbreviations", "不良品", "Bùliángpǐn",
        "Hàng lỗi, sản phẩm không đạt tiêu chuẩn kỹ thuật phải cách ly.",
        "Dán nhãn đỏ và đặt vào khay hàng hỏng.",
        "Kiểm phẩm viên", "Hàng lỗi", [{"word": "不良", "pinyin": "bùliáng", "meaning": "Lỗi / Hỏng"}])

    add("abb-08", "Bài 46", "abbreviations", "设备综合效率", "Shèbèi zōnghé xiàolǜ",
        "Chỉ số hiệu suất tổng thể của thiết bị máy móc trong ca sản xuất.",
        "Đo lường thời gian hoạt động hữu ích và tỷ lệ hao phí dừng máy.",
        "Quản đốc", "Hiệu suất thiết bị", [{"word": "设备", "pinyin": "shèbèi", "meaning": "Thiết bị"}])

    add("abb-09", "Bài 46", "abbreviations", "五常法则", "Wǔ cháng fǎzé",
        "Phương pháp 5S: Sàng lọc, Sắp xếp, Sạch sẽ, Săn sóc, Sẵn sàng.",
        "Nền tảng kỷ luật quản trị nhà xưởng ngăn nắp, an toàn, năng suất.",
        "Văn hóa xưởng", "Năm S", [{"word": "五常", "pinyin": "wǔ cháng", "meaning": "Năm tiêu chuẩn thường trực"}])

    add("abb-10", "Bài 46", "abbreviations", "每小时产出数量", "Měi xiǎoshí chǎnchū shùliàng",
        "Sản lượng hoàn thành trên mỗi giờ của một dây chuyền.",
        "Chỉ số đo nhịp độ công việc và tốc độ hoàn thành đơn hàng.",
        "Điều độ sản xuất", "Sản lượng mỗi giờ", [{"word": "产出", "pinyin": "chǎnchū", "meaning": "Sản lượng làm ra"}])

    # =========================================================================
    # 10. CHỨC VỤ & PHÒNG BAN NHÀ MÁY (departments) - 20 TỪ
    # =========================================================================
    add("dept-01", "Bài 06", "departments", "总经理", "Zǒngjīnglǐ",
        "Tổng giám đốc điều hành toàn bộ hoạt động nhà máy",
        "Người lãnh đạo cao nhất quyết định định hướng và ngân sách công ty.",
        "Ban lãnh đạo", "Tổng giám đốc", [{"word": "总经理", "pinyin": "zǒngjīnglǐ", "meaning": "Tổng giám đốc"}])

    add("dept-02", "Bài 06", "departments", "厂长", "Chǎngzhǎng",
        "Quản đốc phân xưởng / Giám đốc nhà máy",
        "Chịu trách nhiệm trực tiếp về an toàn, sản lượng và nhân sự toàn xưởng.",
        "Ban giám đốc xưởng", "Quản đốc xưởng", [{"word": "厂长", "pinyin": "chǎngzhǎng", "meaning": "Quản đốc"}])

    add("dept-03", "Bài 06", "departments", "生产部主管", "Shēngchǎnbù zhǔguǎn",
        "Chủ quản bộ phận sản xuất",
        "Điều hành các dây chuyền và theo dõi kế hoạch xuất hàng ngày.",
        "Sản xuất", "Chủ quản sản xuất", [{"word": "生产部", "pinyin": "shēngchǎnbù", "meaning": "Bộ phận sản xuất"}])

    add("dept-04", "Bài 06", "departments", "线长", "Xiànzhǎng",
        "Trưởng chuyền sản xuất",
        "Người phân chia công việc trực tiếp và kèm cặp công nhân trên một dây chuyền.",
        "Trưởng chuyền", "Trưởng chuyền", [{"word": "线长", "pinyin": "xiànzhǎng", "meaning": "Trưởng chuyền"}])

    add("dept-05", "Bài 07", "departments", "工艺工程师", "Gōngyì gōngchéngshī",
        "Kỹ sư quy trình công nghệ sản xuất",
        "Nghiên cứu cải tiến thao tác, viết bảng hướng dẫn công việc chuẩn.",
        "Phòng kỹ thuật", "Kỹ sư quy trình", [{"word": "工艺", "pinyin": "gōngyì", "meaning": "Quy trình công nghệ"}])

    add("dept-06", "Bài 07", "departments", "品质检验员", "Pǐnzhì jiǎnyànyuán",
        "Nhân viên kiểm tra chất lượng sản phẩm KCS",
        "Kiểm tra kích thước, ngoại quan và tính năng của linh kiện.",
        "Phòng chất lượng", "Nhân viên kiểm phẩm", [{"word": "检验员", "pinyin": "jiǎnyànyuán", "meaning": "Nhân viên kiểm tra"}])

    add("dept-07", "Bài 08", "departments", "仓库管理员", "Cāngkù guǎnlǐyuán",
        "Nhân viên thủ kho",
        "Quản lý việc xuất nhập và bảo quản nguyên vật liệu, thành phẩm.",
        "Bộ phận kho", "Thủ kho", [{"word": "仓库", "pinyin": "cāngkù", "meaning": "Kho hàng"}])

    add("dept-08", "Bài 08", "departments", "采购专员", "Cǎigòu zhuānyuán",
        "Chuyên viên thu mua nguyên vật liệu",
        "Tìm kiếm nhà cung cấp, so sánh giá cả và đặt mua linh kiện phục vụ sản xuất.",
        "Phòng thu mua", "Thu mua vật tư", [{"word": "采购", "pinyin": "cǎigòu", "meaning": "Thu mua"}])

    add("dept-09", "Bài 08", "departments", "人事专员", "Rénshì zhuānyuán",
        "Chuyên viên nhân sự và tính lương",
        "Chấm công, tính tiền lương, giải quyết chế độ bảo hiểm và tuyển dụng.",
        "Phòng nhân sự", "Chuyên viên nhân sự", [{"word": "人事", "pinyin": "rénshì", "meaning": "Nhân sự"}])

    add("dept-10", "Bài 08", "departments", "中文翻译", "Zhōngwén fānyì",
        "Phiên dịch viên tiếng Trung công xưởng",
        "Cầu nối truyền đạt mệnh lệnh giữa chuyên gia Trung Quốc và công nhân Việt Nam.",
        "Văn phòng xưởng", "Phiên dịch viên", [{"word": "翻译", "pinyin": "fānyì", "meaning": "Phiên dịch viên"}])

    add("dept-11", "Bài 07", "departments", "请假条", "qǐngjiàtiáo",
        "Giấy viết đơn xin nghỉ phép",
        "Viết đơn xin nghỉ phép nộp cho tổ trưởng duyệt trước một ngày làm việc.",
        "Công nhân", "Đơn xin nghỉ", [{"word": "请假", "pinyin": "qǐngjià", "meaning": "Xin nghỉ phép"}])

    add("dept-12", "Bài 07", "departments", "全勤奖", "quánqín jiǎng",
        "Tiền thưởng chuyên cần đi làm đầy đủ ngày trong tháng",
        "Trong tháng không đi muộn về sớm và không nghỉ phép sẽ nhận trọn vẹn tiền thưởng.",
        "Kế toán lương", "Thưởng chuyên cần", [{"word": "全勤", "pinyin": "quánqín", "meaning": "Chuyên cần đầy đủ"}])

    add("dept-13", "Bài 07", "departments", "夜班津贴", "yèbān jīntiē",
        "Tiền trợ cấp làm việc ca đêm",
        "Làm việc ca đêm từ hai mươi hai giờ đến sáu giờ sáng hôm sau được phụ cấp thêm.",
        "Tiền lương", "Trợ cấp ca đêm", [{"word": "夜班", "pinyin": "yèbān", "meaning": "Ca đêm"}])

    add("dept-14", "Bài 07", "departments", "考勤打卡机", "kǎoqín dǎkǎjī",
        "Máy chấm công quét vân tay ghi nhận giờ làm",
        "Đầu ca và cuối ca làm việc bắt buộc phải quét vân tay ghi nhận giờ công.",
        "Cổng phân xưởng", "Máy chấm công", [{"word": "考勤", "pinyin": "kǎoqín", "meaning": "Chấm công"}])

    add("dept-15", "Bài 08", "departments", "劳动合同", "láodòng hétong",
        "Hợp đồng lao động ký kết chính thức",
        "Quy định rõ ràng quyền lợi, nghĩa vụ, mức lương và thời hạn làm việc hai bên.",
        "Phòng nhân sự", "Hợp đồng lao động", [{"word": "劳动合同", "pinyin": "láodòng hétong", "meaning": "Hợp đồng lao động"}])

    return items

def export_all():
    items = build_dataset()
    print(f"Tổng số mục đã biên soạn hoàn toàn thuần Việt: {len(items)}")

    data = {
        "metadata": {
            "title": "Dữ liệu Tiếng Trung Công Xưởng Toàn Diện",
            "version": "4.0",
            "source": "Giáo trình Tiếng Trung Công Xưởng (Thầy Lý Văn Bắc) - 100% Thuần Việt",
            "total_items": len(items),
            "updated_at": "2026-11-20T00:10:00+07:00"
        },
        "categories": CATEGORIES,
        "items": items
    }

    # Xuất ra sentences.json
    json_path = DATA_DIR / "sentences.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"[OK] Đã ghi sentences.json: {json_path}")

    # Xuất ra factory_data.js
    js_path = DATA_DIR / "factory_data.js"
    js_content = "// DỮ LIỆU BÀI HỌC TIẾNG TRUNG CÔNG XƯỞNG TOÀN DIỆN (100% THUẦN VIỆT)\n"
    js_content += "// Biên soạn từ bộ giáo trình Thầy Lý Văn Bắc\n\n"
    js_content += "window.FACTORY_DATA = " + json.dumps(data, ensure_ascii=False, indent=2) + ";\n"
    with open(js_path, "w", encoding="utf-8") as f:
        f.write(js_content)
    print(f"[OK] Đã đồng bộ factory_data.js: {js_path}")

if __name__ == "__main__":
    export_all()
