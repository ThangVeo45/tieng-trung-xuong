# -*- coding: utf-8 -*-
"""
BỔ SUNG TRỌN BỘ CÂU & TỪ VỰNG CHUYÊN NGÀNH THỰC CHIẾN TỪ CÁC FILE PDF (Q1 - Q4)
Giáo trình Tiếng Trung Công Xưởng (Thầy Lý Văn Bắc):
- Quyển 1: 682 Từ ghép & Khẩu lệnh xưởng nòng cốt
- Quyển 2: Kỹ thuật khuôn mẫu, Đúc ép nhựa, Dập kim loại, Cơ điện & Lắp ráp
- Quyển 3: Quản lý sản xuất điều độ PMC, Quản trị kho bãi & Chuỗi cung ứng
- Quyển 4: Kiểm soát chất lượng toàn diện QA/QC, Phương pháp 8D & An toàn lao động EHS
"""

import json
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SENTENCES_JSON_PATH = os.path.join(BASE_DIR, "web", "data", "sentences.json")
FACTORY_DATA_JS_PATH = os.path.join(BASE_DIR, "web", "data", "factory_data.js")

def get_new_curriculum_items():
    items = []

    def it(cid, lesson, cat, role, hanzi, pinyin, vi, context, badge, kw):
        items.append({
            "id": cid,
            "lesson": lesson,
            "category": cat,
            "role": role,
            "hanzi": hanzi,
            "pinyin": pinyin,
            "vietnamese": vi,
            "meaning": vi,
            "context": context,
            "situation": context,
            "badge": badge,
            "keywords": kw
        })

    # =========================================================================
    # PHẦN 1: QUYỂN 1 - TỪ GHÉP & KHẨU LỆNH NÒNG CỐT (15 MỤC)
    # =========================================================================
    it("q1_core_01", "Q1 - 682 Từ ghép nòng cốt", "vocab_core", "Tổ trưởng sản xuất",
       "严格执行操作规程，严禁违章作业。",
       "Yángé zhíxíng cāozuò guīchéng, yánjìn wéizhāng zuòyè.",
       "Nghiêm túc chấp hành quy trình thao tác, tuyệt đối cấm làm việc sai quy định.",
       "Đầu ca sản xuất, tổ trưởng nhắc nhở toàn thể công nhân tuân thủ đúng bảng hướng dẫn công việc.",
       "Kỷ luật thao tác",
       [{"word": "严格执行", "pinyin": "yángé zhíxíng", "meaning": "nghiêm túc chấp hành"},
        {"word": "规程", "pinyin": "guīchéng", "meaning": "quy trình quy phạm"},
        {"word": "严禁", "pinyin": "yánjìn", "meaning": "nghiêm cấm"},
        {"word": "违章", "pinyin": "wéizhāng", "meaning": "vi phạm quy tắc"}])

    it("q1_core_02", "Q1 - 682 Từ ghép nòng cốt", "vocab_core", "Kỹ sư PE",
       "各工序之间要保持节奏一致，避免堆料。",
       "Gè gōngxù zhījiān yào bǎochí jiézòu yīzhì, bìmiǎn duīliào.",
       "Giữa các công đoạn phải duy trì nhịp độ đồng đều, tránh để dồn ứ hàng trên chuyền.",
       "Kỹ sư điều chỉnh thời gian chu kỳ giữa các vị trí để đảm bảo cân bằng chuyền.",
       "Cân bằng chuyền",
       [{"word": "工序", "pinyin": "gōngxù", "meaning": "công đoạn sản xuất"},
        {"word": "节奏", "pinyin": "jiézòu", "meaning": "nhịp độ thao tác"},
        {"word": "堆料", "pinyin": "duīliào", "meaning": "dồn ứ vật tư"}])

    it("q1_core_03", "Q1 - 682 Từ ghép nòng cốt", "vocab_core", "Quản đốc xưởng",
       "落实责任到人，谁的工位出问题谁负责整改。",
       "Luòshí zérèn dào rén, shuí de gōngwèi chū wèntí shuí fùzé zhěnggǎi.",
       "Phân rõ trách nhiệm tới từng người, vị trí của ai phát sinh sự cố thì người đó phải cải thiện.",
       "Quán triệt trách nhiệm cá nhân trong cuộc họp rút kinh nghiệm sự cố chất lượng.",
       "Trách nhiệm vị trí",
       [{"word": "落实", "pinyin": "luòshí", "meaning": "thực hiện triển khai"},
        {"word": "责任到人", "pinyin": "zérèn dào rén", "meaning": "trách nhiệm tới từng người"},
        {"word": "工位", "pinyin": "gōngwèi", "meaning": "vị trí thao tác"},
        {"word": "整改", "pinyin": "zhěnggǎi", "meaning": "chỉnh đốn sửa đổi"}])

    it("q1_core_04", "Q1 - 682 Từ ghép nòng cốt", "vocab_core", "Kiểm soát viên IPQC",
       "严把质量关，不合格的半成品绝不能流入下一道工序。",
       "Yán bǎ zhìliàng guān, bù hégé de bànchéngpǐn jué bùnéng liúrù xià yí dào gōngxù.",
       "Kiểm soát chặt chẽ cửa ải chất lượng, bán thành phẩm không đạt chuẩn tuyệt đối không được chuyển sang công đoạn tiếp theo.",
       "IPQC phát hiện lô linh kiện bị xước vỏ và yêu cầu chặn lại trên chuyền lắp ráp.",
       "Chặn hàng lỗi",
       [{"word": "把关", "pinyin": "bǎguān", "meaning": "chắn giữ kiểm soát"},
        {"word": "半成品", "pinyin": "bànchéngpǐn", "meaning": "bán thành phẩm"},
        {"word": "流入", "pinyin": "liúrù", "meaning": "chảy vào chuyển sang"}])

    it("q1_core_05", "Q1 - 682 Từ ghép nòng cốt", "vocab_core", "Thủ kho",
       "物料进出必须做到账物一致，杜绝少报漏报。",
       "Wùliào jìnchū bìxū zuòdào zhàng wù yīzhì, dùjué shǎobào lòubào.",
       "Vật tư nhập xuất phải đảm bảo sổ sách và hiện vật khớp nhau, tuyệt đối không được báo thiếu báo sót.",
       "Thủ kho rà soát phiếu xuất nhập vật tư cuối ngày.",
       "Sổ sách khớp hiện vật",
       [{"word": "账物一致", "pinyin": "zhàng wù yīzhì", "meaning": "sổ sách khớp hiện vật"},
        {"word": "杜绝", "pinyin": "dùjué", "meaning": "triệt để ngăn chặn"},
        {"word": "漏报", "pinyin": "lòubào", "meaning": "báo sót bỏ quên"}])

    it("q1_core_06", "Q1 - 682 Từ ghép nòng cốt", "commands", "Tổ trưởng sản xuất",
       "各线长注意，马上检查首件确认记录，没签名的立即补齐！",
       "Gè xiànzhǎng zhùyì, mǎshàng jiǎnchá shǒujiàn quèrèn jìlù, méi qiānmíng de lìjí bǔqí!",
       "Các trưởng chuyền chú ý, kiểm tra ngay biên bản xác nhận sản phẩm đầu ca, chỗ nào chưa ký phải bổ sung ngay!",
       "Tổ trưởng kiểm tra bàn giao hồ sơ đầu giờ ca sáng.",
       "Xác nhận đầu ca",
       [{"word": "首件确认", "pinyin": "shǒujiàn quèrèn", "meaning": "xác nhận sản phẩm đầu chuyền"},
        {"word": "签名", "pinyin": "qiānmíng", "meaning": "ký tên xác nhận"},
        {"word": "补齐", "pinyin": "bǔqí", "meaning": "bổ sung cho đủ"}])

    it("q1_core_07", "Q1 - 682 Từ ghép nòng cốt", "commands", "Kỹ sư PE",
       "新产品试产阶段，所有测试数据每小时汇报一次。",
       "Xīn chǎnpǐn shìchǎn jiēduàn, suǒyǒu cèshì shùjù měi xiǎoshí huìbào yí cì.",
       "Giai đoạn chạy thử nghiệm sản phẩm mới, toàn bộ số liệu đo kiểm phải báo cáo mỗi giờ một lần.",
       "Kỹ sư phụ trách theo dõi mẻ chạy thử nghiệm pilot run sản phẩm mới.",
       "Chạy thử sản phẩm",
       [{"word": "试产", "pinyin": "shìchǎn", "meaning": "sản xuất thử nghiệm"},
        {"word": "阶段", "pinyin": "jiēduàn", "meaning": "giai đoạn bước"},
        {"word": "测试数据", "pinyin": "cèshì shùjù", "meaning": "số liệu thử nghiệm"}])

    it("q1_core_08", "Q1 - 682 Từ ghép nòng cốt", "commands", "Quản đốc xưởng",
       "下午客户来厂审核，大家做好工位整理和静电防护！",
       "Xiàwǔ kèhù lái chǎng shěnhé, dàjiā zuòhǎo gōngwèi zhěnglǐ hé jìngdiàn fánghù!",
       "Chiều nay khách hàng đến xưởng đánh giá, mọi người chuẩn bị tốt việc dọn dẹp vị trí và phòng chống tĩnh điện!",
       "Thông báo đột xuất chuẩn bị đón đoàn kiểm tra của đối tác nhà máy.",
       "Đánh giá khách hàng",
       [{"word": "审核", "pinyin": "shěnhé", "meaning": "thẩm tra đánh giá audit"},
        {"word": "整理", "pinyin": "zhěnglǐ", "meaning": "sắp xếp gọn gàng"},
        {"word": "静电防护", "pinyin": "jìngdiàn fánghù", "meaning": "phòng chống tĩnh điện"}])

    it("q1_core_09", "Q1 - 682 Từ ghép nòng cốt", "vocab_core", "Kỹ thuật viên SMT",
       "吸嘴堵塞会导致抛料率上升，必须定期用酒精清洗。",
       "Xīzuǐ dǔsè huì dǎozhì pāoliàolǜ shàngshēng, bìxū dìngqī yòng jiǔjīng qīngxǐ.",
       "Đầu hút bị tắc sẽ khiến tỷ lệ văng rơi linh kiện tăng vọt, phải định kỳ dùng cồn vệ sinh sạch sẽ.",
       "Kỹ thuật viên SMT bảo dưỡng định kỳ đầu hút của máy gắn chip.",
       "Bảo dưỡng đầu hút",
       [{"word": "吸嘴", "pinyin": "xīzuǐ", "meaning": "đầu hút linh kiện"},
        {"word": "堵塞", "pinyin": "dǔsè", "meaning": "tắc nghẽn"},
        {"word": "抛料率", "pinyin": "pāoliàolǜ", "meaning": "tỷ lệ văng rơi linh kiện"}])

    it("q1_core_10", "Q1 - 682 Từ ghép nòng cốt", "vocab_core", "Trưởng phòng QA",
       "质量是企业的生命，绝不能为了赶产量而降低标准。",
       "Zhìliàng shì qǐyè de shēngmìng, jué bùnéng wèile gǎn chǎnliàng ér jiàngdī biāozhǔn.",
       "Chất lượng là sinh mệnh của doanh nghiệp, tuyệt đối không được vì chạy sản lượng mà hạ thấp tiêu chuẩn.",
       "Trưởng phòng QA phát biểu chấn chỉnh tư tưởng tại cuộc họp giao ban nhà máy.",
       "Chất lượng là sinh mệnh",
       [{"word": "赶产量", "pinyin": "gǎn chǎnliàng", "meaning": "chạy đuổi sản lượng"},
        {"word": "降低", "pinyin": "jiàngdī", "meaning": "hạ thấp giảm bớt"},
        {"word": "标准", "pinyin": "biāozhǔn", "meaning": "tiêu chuẩn định mức"}])

    it("q1_core_11", "Q1 - 682 Từ ghép nòng cốt", "vocab_core", "Tổ trưởng sản xuất",
       "换线前必须清线，将上一张订单的多余物料全部退回仓库。",
       "Huànxiàn qián bìxū qīngxiàn, jiāng shàng yì zhāng dìngdān de duōyú wùliào quánbù tuìhuí cāngkù.",
       "Trước khi đổi chuyền bắt buộc phải dọn sạch chuyền, trả toàn bộ vật tư dư thừa của đơn hàng trước về kho.",
       "Quy tắc đổi mã sản phẩm trên dây chuyền để tránh lẫn lộn vật tư.",
       "Dọn sạch chuyền đổi mã",
       [{"word": "清线", "pinyin": "qīngxiàn", "meaning": "dọn dẹp làm sạch dây chuyền"},
        {"word": "多余", "pinyin": "duōyú", "meaning": "dư thừa dôi ra"},
        {"word": "退回", "pinyin": "tuìhuí", "meaning": "trả về hoàn trả"}])

    it("q1_core_12", "Q1 - 682 Từ ghép nòng cốt", "vocab_core", "Kỹ sư PE",
       "标准化作业是提高生产效率和稳定产品质量的基础。",
       "Biāozhǔnhuà zuòyè shì tígāo shēngchǎn xiàolǜ hé wěndìng chǎnpǐn zhìliàng de jīchǔ.",
       "Thao tác chuẩn hóa là nền tảng để nâng cao hiệu suất sản xuất và ổn định chất lượng sản phẩm.",
       "Đào tạo phương pháp làm việc theo tiêu chuẩn công nghiệp.",
       "Thao tác chuẩn hóa",
       [{"word": "标准化", "pinyin": "biāozhǔnhuà", "meaning": "chuẩn hóa tiêu chuẩn hóa"},
        {"word": "稳定", "pinyin": "wěndìng", "meaning": "ổn định vững chắc"},
        {"word": "基础", "pinyin": "jīchǔ", "meaning": "nền tảng cơ sở"}])

    it("q1_core_13", "Q1 - 682 Từ ghép nòng cốt", "vocab_core", "Kiểm soát viên IPQC",
       "检验人员必须熟练掌握产品缺陷分类和判定准则。",
       "Jiǎnyàn rényuán bìxū shúliàn zhǎngwò chǎnpǐn quēxiàn fēnlèi hé pàndìng zhǔnzé.",
       "Nhân viên kiểm tra bắt buộc phải nắm vững thành thạo việc phân loại khuyết tật sản phẩm và tiêu chí đánh giá.",
       "Tiêu chuẩn nghiệp vụ dành cho nhân viên kiểm tra chất lượng KCS.",
       "Nắm vững tiêu chí lỗi",
       [{"word": "熟练", "pinyin": "shúliàn", "meaning": "thuần thục thành thạo"},
        {"word": "掌握", "pinyin": "zhǎngwò", "meaning": "nắm vững làm chủ"},
        {"word": "准则", "pinyin": "zhǔnzé", "meaning": "chuẩn tắc tiêu chí"}])

    it("q1_core_14", "Q1 - 682 Từ ghép nòng cốt", "vocab_core", "Quản đốc xưởng",
       "班前会讲安全，班中会抓进度，班后会总结问题。",
       "Bānqiánhuì jiǎng ānquán, bānzhōnghuì zhuā jìndù, bānhòuhuì zǒngjié wèntí.",
       "Đầu ca họp nhắc nhở an toàn, giữa ca kiểm soát tiến độ, cuối ca đúc kết rút kinh nghiệm vấn đề.",
       "Nguyên tắc điều hành ca sản xuất tiêu chuẩn của quản đốc nhà máy.",
       "Quản lý ca 3 giai đoạn",
       [{"word": "班前会", "pinyin": "bānqiánhuì", "meaning": "họp giao ban đầu ca"},
        {"word": "抓进度", "pinyin": "zhuā jìndù", "meaning": "bám sát đôn đốc tiến độ"},
        {"word": "总结", "pinyin": "zǒngjié", "meaning": "tổng kết đúc kết"}])

    it("q1_core_15", "Q1 - 682 Từ ghép nòng cốt", "vocab_core", "Kỹ sư PE",
       "持续推行精益生产，消除现场的一切搬运与等待浪费。",
       "Chíxù tuīxíng jīngyì shēngchǎn, xiāochú xiànchǎng de yíqiè bānyùn yǔ děngdài làngfèi.",
       "Liên tục đẩy mạnh sản xuất tinh gọn (Lean), loại bỏ mọi lãng phí bốc vác vận chuyển và chờ đợi tại hiện trường.",
       "Triển khai dự án cải tiến loại bỏ 7 loại lãng phí trong nhà xưởng.",
       "Sản xuất tinh gọn",
       [{"word": "精益生产", "pinyin": "jīngyì shēngchǎn", "meaning": "sản xuất tinh gọn Lean Manufacturing"},
        {"word": "消除", "pinyin": "xiāochú", "meaning": "loại trừ xóa bỏ"},
        {"word": "搬运", "pinyin": "bānyùn", "meaning": "vận chuyển bốc dỡ"},
        {"word": "浪费", "pinyin": "làngfèi", "meaning": "lãng phí hao phí"}])

    # =========================================================================
    # PHẦN 2: QUYỂN 2 - KỸ THUẬT XƯỞNG, KHUÔN MẪU, ÉP NHỰA, DẬP & CƠ ĐIỆN (20 MỤC)
    # =========================================================================
    it("q2_tech_01", "Q2 - Kỹ thuật khuôn mẫu & Đúc ép", "tools_molds", "Kỹ sư khuôn mẫu",
       "注塑机射胶压力不足，导致胶件边缘出现缺胶缺陷。",
       "Zhùsùjī shèjiāo yālì bùzú, dǎozhì jiāojiàn biānyuán chūxiàn quējiāo quēxiàn.",
       "Áp lực bắn keo của máy ép nhựa không đủ, dẫn đến mép chi tiết nhựa bị lỗi thiếu keo.",
       "Kỹ sư ép nhựa kiểm tra nguyên nhân sản phẩm nhựa đúc ra bị hụt góc.",
       "Lỗi thiếu keo",
       [{"word": "注塑机", "pinyin": "zhùsùjī", "meaning": "máy ép nhựa"},
        {"word": "射胶压力", "pinyin": "shèjiāo yālì", "meaning": "áp lực tiêm keo bắn keo"},
        {"word": "缺胶", "pinyin": "quējiāo", "meaning": "thiếu keo hụt nhựa"}])

    it("q2_tech_02", "Q2 - Kỹ thuật khuôn mẫu & Đúc ép", "tools_molds", "Thợ chỉnh khuôn",
       "顶针回位不良容易顶坏模具，开模前必须仔细确认。",
       "Dǐngzhēn huíwèi bùliáng róngyì dǐnghuài mújù, kāimó qián bìxū zǐxì quèrèn.",
       "Ty lừa hồi vị không tốt rất dễ làm cấn vỡ hỏng khuôn, trước khi mở khuôn phải kiểm tra kỹ.",
       "Thợ bảo trì khuôn hướng dẫn công nhân quan sát hành trình ty lừa.",
       "Hành trình ty lừa",
       [{"word": "顶针", "pinyin": "dǐngzhēn", "meaning": "ty lừa chốt đẩy sản phẩm"},
        {"word": "回位", "pinyin": "huíwèi", "meaning": "hồi vị quay về vị trí cũ"},
        {"word": "开模", "pinyin": "kāimó", "meaning": "mở khuôn"}])

    it("q2_tech_03", "Q2 - Kỹ thuật khuôn mẫu & Đúc ép", "tools_molds", "Kỹ sư PE ép nhựa",
       "模具分型面上有铁屑残留，合模时把模仁压伤了。",
       "Mújù fēnxíngmiàn shàng yǒu tiěxiè cánliú, hémó shí bǎ mórén yāshāng le.",
       "Mặt phân khuôn còn dính mạt sắt, lúc khép khuôn đã làm cấn trầy xước lõi khuôn.",
       "Sự cố cấn khuôn do không vệ sinh mặt phân khuôn trước khi ép.",
       "Cấn trầy lõi khuôn",
       [{"word": "分型面", "pinyin": "fēnxíngmiàn", "meaning": "mặt phân khuôn PL"},
        {"word": "铁屑", "pinyin": "tiěxiè", "meaning": "mạt sắt vụn sắt"},
        {"word": "模仁", "pinyin": "mórén", "meaning": "lõi khuôn insert"}])

    it("q2_tech_04", "Q2 - Kỹ thuật khuôn mẫu & Đúc ép", "qc_qa", "Kiểm soát viên IPQC",
       "这批胶件表面有明显的缩水和气花，需要调整模温和保压时间。",
       "Zhè pī jiāojiàn biǎomiàn yǒu míngxiǎn de suōshuǐ hé qìhuā, xūyào tiáozhěng mówēn hé bǎoyā shíjiān.",
       "Lô linh kiện nhựa này bề mặt có vết lõm co rút và tia bạc bóng khí rất rõ, cần điều chỉnh nhiệt độ khuôn và thời gian giữ áp.",
       "QC phát hiện ngoại quan vỏ nhựa không đạt chuẩn và yêu cầu kỹ thuật viên ép nhựa chỉnh máy.",
       "Vết co rút & bóng khí",
       [{"word": "缩水", "pinyin": "suōshuǐ", "meaning": "co rút lõm bề mặt"},
        {"word": "气花", "pinyin": "qìhuā", "meaning": "vết vằn tia bạc bóng khí"},
        {"word": "模温", "pinyin": "mówēn", "meaning": "nhiệt độ khuôn"},
        {"word": "保压", "pinyin": "bǎoyā", "meaning": "giữ áp lực định hình"}])

    it("q2_tech_05", "Q2 - Kỹ thuật dập & Cơ khí", "tools_molds", "Kỹ thuật viên máy dập",
       "冲床冲头磨损严重，冲出来的铁片毛刺超过了允许范围。",
       "Chòngchuáng chòngtóu mósǔn yánzhòng, chōng chūlái de tiěpiàn máocì chāoguò le yǔnxǔ fànwéi.",
       "Chày dập của máy dập mòn nghiêm trọng, miếng sắt dập ra có ba via vượt quá phạm vi cho phép.",
       "Kiểm tra chất lượng chi tiết dập kim loại tại xưởng cơ khí đột dập.",
       "Ba via dập kim loại",
       [{"word": "冲床", "pinyin": "chòngchuáng", "meaning": "máy đột dập kim loại"},
        {"word": "冲头", "pinyin": "chòngtóu", "meaning": "chày dập mũi dập"},
        {"word": "毛刺", "pinyin": "máocì", "meaning": "ba via bavia gờ sắc nhọn"}])

    it("q2_tech_06", "Q2 - Kỹ thuật dập & Cơ khí", "maintenance", "Thợ khuôn cơ khí",
       "连续模送料步距偏差了一毫米，导致冲孔位置全部偏移。",
       "Liánxù mú sòngliào bùjù piānchā le yì háomǐ, dǎozhì chōngkǒng wèizhì quánbù piānyí.",
       "Bước tiếp liệu của khuôn liên hoàn bị lệch một milimet, dẫn đến vị trí đột lỗ bị lệch toàn bộ.",
       "Thợ bảo dưỡng khuôn dập căn chỉnh lại bộ nạp phôi tự động feeder.",
       "Lệch bước dập",
       [{"word": "连续模", "pinyin": "liánxù mú", "meaning": "khuôn liên hoàn dập tiến bước"},
        {"word": "步距", "pinyin": "bùjù", "meaning": "bước dập khoảng cách nạp liệu"},
        {"word": "偏移", "pinyin": "piānyí", "meaning": "lệch vị trí xê dịch"}])

    it("q2_tech_07", "Q2 - Kỹ thuật dập & Cơ khí", "tools_molds", "Kỹ sư vận hành CNC",
       "数控车床切削主轴转速过高，刀具磨损太快且工件表面粗糙。",
       "Shùkòng chēchuáng qiēxiāo zhǔzhóu zhuànsù guò gāo, dāojù mósǔn tài kuài qiě gōngjiàn biǎomiàn cūcāo.",
       "Tốc độ trục chính cắt gọt của máy tiện CNC quá cao, khiến dao mòn quá nhanh và bề mặt chi tiết thô nhám.",
       "Kỹ sư CNC tinh chỉnh bảng mã chương trình G-code cho gia công tinh.",
       "Tốc độ trục chính CNC",
       [{"word": "数控车床", "pinyin": "shùkòng chēchuáng", "meaning": "máy tiện điều khiển số CNC"},
        {"word": "主轴", "pinyin": "zhǔzhóu", "meaning": "trục chính gia công"},
        {"word": "粗糙", "pinyin": "cūcāo", "meaning": "thô ráp nhám ráp"}])

    it("q2_tech_08", "Q2 - Kỹ thuật dập & Cơ khí", "tools_molds", "Kỹ sư đo lường QC",
       "用游标卡尺和千分尺复测该尺寸，确保在公差正负零点零二以内。",
       "Yòng yóubiāo kǎchǐ hé qiānfēnrchǐ fùcè gāi chǐcun, quèbǎo zài gōngchā zhèngfù líng diǎn líng èr yǐnèi.",
       "Dùng thước kẹp và panme đo lại kích thước này, đảm bảo nằm trong dung sai cộng trừ không phẩy không hai.",
       "Phòng đo lường kiểm tra kích thước then chốt theo bản vẽ kỹ thuật 2D.",
       "Đo dung sai chính xác",
       [{"word": "游标卡尺", "pinyin": "yóubiāo kǎchǐ", "meaning": "thước cặp thước kẹp cơ học"},
        {"word": "千分尺", "pinyin": "qiānfēnrchǐ", "meaning": "thước panme vi sai"},
        {"word": "公差", "pinyin": "gōngchā", "meaning": "dung sai sai số cho phép"}])

    it("q2_tech_09", "Q2 - Kỹ thuật cơ điện & Bảo trì", "maintenance", "Kỹ sư cơ điện",
       "电箱里的空气开关跳闸了，先排查是否有短路或漏电故障。",
       "Diànxiāng lǐ de kōngqì kāiguān tiàozhá le, xiān páichá shìfǒu yǒu duǎnlù huò lòudiàn gùzhàng.",
       "Aptomat trong tủ điện bị nhảy rồi, trước tiên phải kiểm tra xem có sự cố đoản mạch hay rò điện không.",
       "Thợ điện nhà máy xử lý sự cố mất điện cục bộ trên dây chuyền sản xuất.",
       "Nhảy aptomat",
       [{"word": "空气开关", "pinyin": "kōngqì kāiguān", "meaning": "aptomat ngắt điện tự động"},
        {"word": "跳闸", "pinyin": "tiàozhá", "meaning": "nhảy cầu dao ngắt mạch"},
        {"word": "短路", "pinyin": "duǎnlù", "meaning": "đoản mạch chập điện"},
        {"word": "漏电", "pinyin": "lòudiàn", "meaning": "rò rỉ điện"}])

    it("q2_tech_10", "Q2 - Kỹ thuật cơ điện & Bảo trì", "maintenance", "Thợ bảo trì",
       "气缸动作迟缓，检查减压阀气压是否达到六个兆帕。",
       "Qìgāng dòngzuò chíhuǎn, jiǎnchá jiǎnyāfá qìyā shìfǒu dádào liù gè zhàopà.",
       "Xi lanh khí nén chuyển động chậm chạp, kiểm tra áp suất khí của van giảm áp có đạt không phẩy sáu megapascal không.",
       "Bảo dưỡng hệ thống khí nén cấp cho đồ gá tự động hóa chuyền lắp ráp.",
       "Áp suất xi lanh khí",
       [{"word": "气缸", "pinyin": "qìgāng", "meaning": "xi lanh khí nén"},
        {"word": "减压阀", "pinyin": "jiǎnyāfá", "meaning": "van giảm áp van điều áp"},
        {"word": "气压", "pinyin": "qìyā", "meaning": "áp suất khí nén"}])

    it("q2_tech_11", "Q2 - Kỹ thuật hàn & Lắp ráp", "smt_prod", "Kỹ thuật viên hàn",
       "电烙铁温度设定太低会导致虚焊，设定过高又会烫坏焊盘。",
       "Diànlàotiě wēndù shèdìng tài dī huì dǎozhì xūhàn, shèdìng guò gāo yòu huì tànghuài hànpán.",
       "Nhiệt độ mỏ hàn thiếc cài đặt quá thấp sẽ gây hàn nguội hàn giả, cài quá cao lại làm bong tróc hỏng chân pad hàn.",
       "Kỹ thuật viên đào tạo thao tác hàn tay cho công nhân lắp ráp bo mạch.",
       "Nhiệt độ mỏ hàn",
       [{"word": "电烙铁", "pinyin": "diànlàotiě", "meaning": "mỏ hàn thiếc"},
        {"word": "虚焊", "pinyin": "xūhàn", "meaning": "hàn giả hàn nguội tiếp xúc kém"},
        {"word": "焊盘", "pinyin": "hànpán", "meaning": "chân pad hàn trên mạch"}])

    it("q2_tech_12", "Q2 - Kỹ thuật hàn & Lắp ráp", "smt_prod", "Tổ trưởng lắp ráp",
       "电动起子必须每天用扭力计校验扭矩，防止螺丝打滑或没打紧。",
       "Diàndòng qǐzi bìxū měitiān yòng niǔlìjì jiàoyàn niǔjù, fángzhǐ luósī dǎhuá huò méi dǎjǐn.",
       "Tua vít điện mỗi ngày đều phải dùng đồng hồ đo lực siết để hiệu chuẩn mô-men xoắn, chống trờn ren hoặc vặn chưa chặt.",
       "Kiểm soát lực siết ốc vít theo bảng thông số quy định trong SOP.",
       "Hiệu chuẩn lực siết",
       [{"word": "电动起子", "pinyin": "diàndòng qǐzi", "meaning": "tua vít điện súng bắn ốc"},
        {"word": "扭力计", "pinyin": "niǔlìjì", "meaning": "máy đo mô men xoắn lực siết"},
        {"word": "扭矩", "pinyin": "niǔjù", "meaning": "mô-men xoắn lực vặn"},
        {"word": "打滑", "pinyin": "dǎhuá", "meaning": "trượt ren trờn ren"}])

    it("q2_tech_13", "Q2 - Đồ gá & Thiết bị tự động", "tools_molds", "Kỹ sư tự động hóa",
       "治具上增加了防呆设计，产品反方向放不进去，有效避免反向装配。",
       "Zhìjù shàng zēngjiā le fángdāi shèjì, chǎnpǐn fǎn fāngxiàng fàng bù jìnqù, yǒuxiào bìmiǎn fǎnxiàng zhuāngpèi.",
       "Trên đồ gá đã bổ sung thiết kế chống cắm ngược Poka-Yoke, sản phẩm quay ngược chiều không thể nhét vào được, tránh hiệu quả việc lắp ngược.",
       "Cải tiến đồ gá gia công theo phương pháp chống sai lỗi Poka-Yoke.",
       "Thiết kế chống cắm ngược",
       [{"word": "治具", "pinyin": "zhìjù", "meaning": "đồ gá gá kẹp fixture"},
        {"word": "防呆", "pinyin": "fángdāi", "meaning": "chống lỗi ngớ ngẩn Poka-Yoke"},
        {"word": "装配", "pinyin": "zhuāngpèi", "meaning": "lắp ráp tổ hợp"}])

    it("q2_tech_14", "Q2 - Dây chuyền SMT", "smt_prod", "Kỹ sư SMT",
       "回流焊温区温度曲线不合格，锡膏融化不均匀，产生了锡珠。",
       "Huíliúhàn wēnqū wēndù qūxiàn bù hégé, xīgāo rónghuà bù jūnyún, chǎnshēng le xīzhū.",
       "Đường cong nhiệt độ các vùng trong lò hàn đối lưu không đạt chuẩn, kem thiếc chảy không đều sinh ra hạt thiếc bắn.",
       "Kỹ sư SMT dùng thiết bị đo nhiệt độ profiler đo lại đường cong nhiệt lò hàn.",
       "Đường cong nhiệt độ lò hàn",
       [{"word": "回流焊", "pinyin": "huíliúhàn", "meaning": "lò hàn đối lưu reflow oven"},
        {"word": "温度曲线", "pinyin": "wēndù qūxiàn", "meaning": "đường cong nhiệt độ nhiệt đồ"},
        {"word": "锡膏", "pinyin": "xīgāo", "meaning": "kem hàn thiếc hàn chì hàn"},
        {"word": "锡珠", "pinyin": "xīzhū", "meaning": "hạt thiếc bắn ra ngoài chân hàn"}])

    it("q2_tech_15", "Q2 - Dây chuyền SMT", "smt_prod", "Kiểm soát viên AOI",
       "光学检测仪报出大量少锡和短路报警，立即通知印刷机工程师清洗钢网！",
       "Guāngxué jiǎncèyí bàochū dàliàng shǎoxī hé duǎnlù bàojǐng, lìjí tōngzhī yìnshuājī gōngchéngshī qīngxǐ gāngwǎng!",
       "Máy kiểm tra quang học AOI báo lỗi thiếu thiếc và chập mạch hàng loạt, lập tức thông báo kỹ sư máy in kem thiếc vệ sinh lưới thép!",
       "Nhân viên vận hành máy kiểm tra AOI phát hiện lỗi bất thường ở khâu in kem hàn.",
       "Báo lỗi AOI",
       [{"word": "光学检测仪", "pinyin": "guāngxué jiǎncèyí", "meaning": "máy kiểm tra quang học tự động AOI"},
        {"word": "少锡", "pinyin": "shǎoxī", "meaning": "thiếu thiếc hàn mỏng thiếc"},
        {"word": "短路", "pinyin": "duǎnlù", "meaning": "dính thiếc chập mạch cầu thiếc"},
        {"word": "钢网", "pinyin": "gāngwǎng", "meaning": "lưới thép in kem hàn stencil"}])

    it("q2_tech_16", "Q2 - Gia công CNC", "tools_molds", "Thợ phay CNC",
       "切削液的浓度和流量要足够，否则会导致工件烧焦和刀具崩刃。",
       "Qiēxiāoyè de nóngdù hé liúliàng yào zúgòu, fǒuzé huì dǎozhì gōngjiàn shāojiāo hé dāojù bēngrèn.",
       "Nồng độ và lưu lượng dung dịch tưới nguội phải đủ, nếu không sẽ dẫn đến cháy khét phôi và mẻ lưỡi dao.",
       "Vận hành máy gia công cơ khí trung tâm gia công CNC.",
       "Dung dịch tưới nguội",
       [{"word": "切削液", "pinyin": "qiēxiāoyè", "meaning": "dung dịch tưới nguội làm mát"},
        {"word": "浓度", "pinyin": "nóngdù", "meaning": "nồng độ đậm đặc"},
        {"word": "崩刃", "pinyin": "bēngrèn", "meaning": "mẻ lưỡi dao mẻ góc cắt"}])

    it("q2_tech_17", "Q2 - Kỹ thuật khuôn mẫu", "tools_molds", "Kỹ sư thiết kế khuôn",
       "模具水路设计不合理会导致冷却不均，塑件脱模后产生严重翘曲变形。",
       "Mújù shuǐlù shèjì bù hélǐ huì dǎozhì lěngquè bùjūn, sùjiàn tuōmó hòu chǎnshēng yánzhòng qiàoqū biànxíng.",
       "Đường nước làm mát khuôn thiết kế không hợp lý khiến nguội không đều, chi tiết nhựa sau khi đẩy khỏi khuôn bị cong vênh biến dạng nghiêm trọng.",
       "Kỹ sư thiết kế khuôn phân tích dòng chảy nhựa Moldflow.",
       "Cong vênh biến dạng",
       [{"word": "水路", "pinyin": "shuǐlù", "meaning": "đường nước làm mát cooling channel"},
        {"word": "冷却", "pinyin": "lěngquè", "meaning": "làm mát hạ nhiệt"},
        {"word": "翘曲", "pinyin": "qiàoqū", "meaning": "cong vênh vênh váo warpage"}])

    it("q2_tech_18", "Q2 - Kỹ thuật cơ điện", "maintenance", "Kỹ sư bảo trì",
       "伺服电机的编码器受到干扰，导致机械臂定位不准。",
       "Sìfú diànjī de biānmǎqì shòudào gānrǎo, dǎozhì jīxièbì dìngwèi bùzhǔn.",
       "Bộ mã hóa xung của động cơ servo bị nhiễu tín hiệu, dẫn đến cánh tay robot gắp sản phẩm định vị không chuẩn.",
       "Xử lý lỗi định vị tự động hóa trên robot gắp linh kiện.",
       "Động cơ servo định vị",
       [{"word": "伺服电机", "pinyin": "sìfú diànjī", "meaning": "động cơ servo điều khiển vị trí"},
        {"word": "编码器", "pinyin": "biānmǎqì", "meaning": "bộ mã hóa encoder"},
        {"word": "机械臂", "pinyin": "jīxièbì", "meaning": "cánh tay robot cánh tay máy"}])

    it("q2_tech_19", "Q2 - Kỹ thuật dập", "tools_molds", "Kỹ thuật viên dập",
       "模具上下模间隙过小容易啃模，间隙过大产品毛刺又太多。",
       "Mújù shàngxiàmó jiànxì guò xiǎo róngyì kěnmó, jiànxì guò dà chǎnpǐn máocì yòu tài duō.",
       "Khe hở giữa cối trên và cối dưới quá nhỏ dễ gây cấn cắn khuôn, khe hở quá lớn thì ba via sản phẩm lại quá nhiều.",
       "Căn chỉnh khe hở khuôn dập kim loại chính xác.",
       "Khe hở cối dập",
       [{"word": "间隙", "pinyin": "jiànxì", "meaning": "khe hở khoảng hở clearance"},
        {"word": "啃模", "pinyin": "kěnmó", "meaning": "cắn khuôn cọ xát hỏng khuôn"},
        {"word": "上模", "pinyin": "shàngmó", "meaning": "khuôn trên cối trên"}])

    it("q2_tech_20", "Q2 - Kỹ thuật lắp ráp", "smt_prod", "Tổ trưởng đóng gói",
       "外箱打包必须贴平条码标签，封箱胶带要粘紧实无气泡。",
       "Wàixiāng dǎbāo bìxū tiēpíng tiáomǎ biāoqiān, fēngxiāng jiāodài yào zhānjǐn shí wú qìpào.",
       "Đóng gói thùng carton bên ngoài phải dán phẳng tem nhãn mã vạch, băng dính dán thùng phải miết chặt không có bọt khí.",
       "Kiểm tra chất lượng đóng thùng carton thành phẩm xuất khẩu.",
       "Quy chuẩn đóng thùng",
       [{"word": "打包", "pinyin": "dǎbāo", "meaning": "đóng gói đóng thùng"},
        {"word": "条码", "pinyin": "tiáomǎ", "meaning": "mã vạch barcode"},
        {"word": "胶带", "pinyin": "jiāodài", "meaning": "băng dính băng keo"}])

    # =========================================================================
    # PHẦN 3: QUYỂN 3 - ĐIỀU ĐỘ SẢN XUẤT PMC, KHO BÃI & CHUỖI CUNG ỨNG (20 MỤC)
    # =========================================================================
    it("q3_pmc_01", "Q3 - Quản lý sản xuất PMC", "commands", "Chuyên viên kế hoạch PMC",
       "这个月的出货订单排得很满，两条生产线必须两班倒满负荷运转。",
       "Zhè gè yuè de chūhuò dìngdān pái de hěn mǎn, liǎng tiáo shēngchǎnxiàn bìxū liǎngbāndǎo mǎnfùhè yùnzhuǎn.",
       "Đơn hàng xuất trong tháng này kín lịch, hai dây chuyền sản xuất phải chạy hai ca hết công suất.",
       "Bộ phận PMC công bố bảng kế hoạch điều độ sản lượng tháng.",
       "Kế hoạch chạy kín tải",
       [{"word": "出货订单", "pinyin": "chūhuò dìngdān", "meaning": "đơn hàng xuất khẩu giao hàng"},
        {"word": "两班倒", "pinyin": "liǎngbāndǎo", "meaning": "làm việc 2 ca đổi ca ngày đêm"},
        {"word": "满负荷", "pinyin": "mǎnfùhè", "meaning": "đầy tải hết công suất"}])

    it("q3_pmc_02", "Q3 - Quản lý sản xuất PMC", "commands", "Chuyên viên kế hoạch PMC",
       "包装工序是目前的瓶颈工序，需要增加两名操作工支援以提升线平衡率。",
       "Bāozhuāng gōngxù shì mùqián de píngjǐng gōngxù, xūyào zēngjiā liǎng míng cāozuògōng zhīyuán yǐ tíshēng xiàn pínghénglǜ.",
       "Công đoạn đóng gói hiện là nút thắt cổ chai, cần bổ sung hai công nhân tăng cường để nâng cao tỷ lệ cân bằng chuyền.",
       "Phân tích lưu lượng sản xuất để giải quyết khâu tắc nghẽn.",
       "Nút thắt cổ chai",
       [{"word": "瓶颈工序", "pinyin": "píngjǐng gōngxù", "meaning": "công đoạn thắt nút cổ chai"},
        {"word": "支援", "pinyin": "zhīyuán", "meaning": "tăng cường chi viện trợ giúp"},
        {"word": "线平衡率", "pinyin": "xiàn pínghénglǜ", "meaning": "tỷ lệ cân bằng dây chuyền"}])

    it("q3_pmc_03", "Q3 - Quản lý sản xuất PMC", "commands", "Quản đốc xưởng",
       "因为供应商送错原材料规格，导致一号线停工待料三个小时。",
       "Yīnwèi gōngyìngshāng sòngcuò yuáncáiliào guīgé, dǎozhì yīhàoxiàn tínggōng dàiliào sān gè xiǎoshí.",
       "Do nhà cung cấp giao nhầm quy cách nguyên vật liệu, dẫn đến chuyền số một phải dừng việc chờ vật tư mất ba tiếng.",
       "Lập biên bản sự cố dừng chuyền do gián đoạn chuỗi cung ứng.",
       "Dừng việc chờ vật tư",
       [{"word": "供应商", "pinyin": "gōngyìngshāng", "meaning": "nhà cung cấp nguyên vật liệu"},
        {"word": "规格", "pinyin": "guīgé", "meaning": "quy cách thông số kích cỡ"},
        {"word": "停工待料", "pinyin": "tínggōng dàiliào", "meaning": "dừng sản xuất ngồi chờ vật liệu"}])

    it("q3_pmc_04", "Q3 - Quản lý sản xuất PMC", "commands", "Tổ trưởng sản xuất",
       "今天白班计划产出三千台，实际完成三千两百台，达成率百分之一百零六！",
       "Jīntiān báibān jìhuà chǎnchū sānqiān tái, shíjì wánchéng sānqiān liǎngbǎi tái, dáchénglǜ bǎifēnzhī yībǎi líng liù!",
       "Hôm nay ca ngày kế hoạch sản xuất ba nghìn chiếc, thực tế hoàn thành ba nghìn hai trăm chiếc, tỷ lệ đạt mục tiêu một trăm linh sáu phần trăm!",
       "Báo cáo kết quả giao ca cuối ngày trước bảng hiệu suất sản xuất.",
       "Tỷ lệ đạt sản lượng",
       [{"word": "白班", "pinyin": "báibān", "meaning": "ca ngày ca sáng"},
        {"word": "产出", "pinyin": "chǎnchū", "meaning": "sản lượng đầu ra hoàn thành"},
        {"word": "达成率", "pinyin": "dáchénglǜ", "meaning": "tỷ lệ hoàn thành mục tiêu"}])

    it("q3_wh_05", "Q3 - Quản trị kho bãi & Logistics", "warehouse", "Thủ kho",
       "物料入库必须严格按照先进先出的原则摆放，严禁新料压旧料。",
       "Wùliào rùkù bìxū yángé ànzhào xiānjìn xiānchū de yuánzé bǎifàng, yánjìn xīnliào yā jiùliào.",
       "Vật tư nhập kho phải nghiêm túc sắp xếp theo nguyên tắc nhập trước xuất trước (FIFO), tuyệt đối cấm đè vật tư mới lên vật tư cũ.",
       "Thủ kho phổ biến quy chuẩn sắp xếp kho hàng nguyên phụ liệu.",
       "Nguyên tắc FIFO nhập trước xuất trước",
       [{"word": "先进先出", "pinyin": "xiānjìn xiānchū", "meaning": "nhập trước xuất trước FIFO"},
        {"word": "原则", "pinyin": "yuánzé", "meaning": "nguyên tắc quy tắc"},
        {"word": "摆放", "pinyin": "bǎifàng", "meaning": "bài trí sắp xếp đặt để"}])

    it("q3_wh_06", "Q3 - Quản trị kho bãi & Logistics", "warehouse", "Thủ kho",
       "仓库月底进行全面盘点，核对实物数量与系统账目是否一致。",
       "Cāngkù yuèdǐ jìnxíng quánmiàn pándiǎn, héduì shíwù shùliàng yǔ xìtǒng zhàngmù shìfǒu yīzhì.",
       "Kho cuối tháng tiến hành kiểm kê toàn diện, đối chiếu số lượng thực tế với số liệu sổ sách trên hệ thống xem có khớp không.",
       "Kế hoạch kiểm kê tài sản và vật tư cuối tháng tại tổng kho.",
       "Kiểm kê kho cuối tháng",
       [{"word": "盘点", "pinyin": "pándiǎn", "meaning": "kiểm kê hàng hóa tài sản"},
        {"word": "核对", "pinyin": "héduì", "meaning": "đối chiếu rà soát kiểm tra chéo"},
        {"word": "账目", "pinyin": "zhàngmù", "meaning": "mục sổ sách kế toán"}])

    it("q3_wh_07", "Q3 - Quản trị kho bãi & Logistics", "warehouse", "Nhân viên kho",
       "这批胶水属于易燃化学品，必须单独存放在防爆柜里并做好标识。",
       "Zhè pī jiāoshuǐ shǔyú yìrán huàxuépǐn, bìxū dāndú cúnfàng zài fángbàoguì lǐ bìng zuòhǎo biāozhì.",
       "Lô keo này thuộc hóa chất dễ cháy, bắt buộc phải lưu kho riêng trong tủ chống cháy nổ và gắn tem nhãn rõ ràng.",
       "Lưu kho và quản lý vật tư hóa chất công nghiệp theo quy định an toàn.",
       "Tủ chứa chống cháy nổ",
       [{"word": "易燃", "pinyin": "yìrán", "meaning": "dễ bắt lửa dễ cháy"},
        {"word": "化学品", "pinyin": "huàxuépǐn", "meaning": "hóa chất hóa phẩm"},
        {"word": "防爆柜", "pinyin": "fángbàoguì", "meaning": "tủ chống cháy nổ chuyên dụng"},
        {"word": "标识", "pinyin": "biāozhì", "meaning": "tem nhãn biển báo nhận diện"}])

    it("q3_wh_08", "Q3 - Quản trị kho bãi & Logistics", "warehouse", "Tài xế xe nâng",
       "开叉车在车间通道行驶不能超速，拐弯处必须减速鸣笛！",
       "Kāi chāchē zài chējiān tōngdào xíngshǐ bùnéng chāosù, guǎiwānchù bìxū jiǎnsù míngdí!",
       "Lái xe nâng di chuyển trong lối đi xưởng không được chạy quá tốc độ, chỗ rẽ bắt buộc phải giảm tốc độ và bấm còi!",
       "Quy tắc an toàn vận hành xe nâng hàng trong nhà xưởng sản xuất.",
       "An toàn xe nâng",
       [{"word": "叉车", "pinyin": "chāchē", "meaning": "xe nâng hàng forklift"},
        {"word": "通道", "pinyin": "tōngdào", "meaning": "lối đi đường nội bộ xưởng"},
        {"word": "减速", "pinyin": "jiǎnsù", "meaning": "giảm tốc độ đi chậm lại"},
        {"word": "鸣笛", "pinyin": "míngdí", "meaning": "bấm còi còi xe"}])

    it("q3_wh_09", "Q3 - Quản trị kho bãi & Logistics", "warehouse", "Thủ kho",
       "请生产部凭主管签名的领料单来领料，口头报数概不发料。",
       "Qǐng shēngchǎnbù píng zhǔguǎn qiānmíng de lǐngliàodān lái lǐngliào, kǒutóu bàoshù gài bù fāliào.",
       "Xin bộ phận sản xuất mang phiếu lĩnh vật tư có chữ ký của chủ quản đến nhận vật tư, báo miệng tuyệt đối không cấp phát.",
       "Thủ kho giải thích nguyên tắc xuất kho vật tư theo đúng quy trình.",
       "Phiếu lĩnh vật tư hợp lệ",
       [{"word": "凭", "pinyin": "píng", "meaning": "dựa vào căn cứ vào theo"},
        {"word": "领料单", "pinyin": "lǐngliàodān", "meaning": "phiếu lĩnh vật tư phiếu xuất vật tư"},
        {"word": "发料", "pinyin": "fāliào", "meaning": "cấp phát vật tư phát liệu"}])

    it("q3_wh_10", "Q3 - Xuất nhập khẩu & Hải quan", "warehouse", "Nhân viên xuất nhập khẩu",
       "报关单和装箱单上的净重与毛重必须核算准确，以免海关查验扣留。",
       "Bàoguāndān hé zhuāngxiāngdān shàng de jìngzhòng yǔ máozhòng bìxū hésuàn zhǔnquè, yǐmiǎn hǎiguān cháyàn kòuliú.",
       "Trọng lượng tịnh và trọng lượng cả bì trên tờ khai hải quan và danh sách đóng gói phải tính toán chuẩn xác, tránh bị hải quan kiểm hóa giữ hàng.",
       "Lập chứng từ khai báo hải quan cho lô hàng xuất khẩu sang đối tác.",
       "Chứng từ khai hải quan",
       [{"word": "报关单", "pinyin": "bàoguāndān", "meaning": "tờ khai hải quan"},
        {"word": "装箱单", "pinyin": "zhuāngxiāngdān", "meaning": "danh sách đóng gói packing list"},
        {"word": "净重", "pinyin": "jìngzhòng", "meaning": "trọng lượng tịnh net weight"},
        {"word": "毛重", "pinyin": "máozhòng", "meaning": "trọng lượng cả bì gross weight"},
        {"word": "查验", "pinyin": "cháyàn", "meaning": "kiểm tra kiểm hóa rà soát"}])

    it("q3_pmc_11", "Q3 - Quản lý sản xuất PMC", "commands", "Chuyên viên điều độ PMC",
       "紧急插单必须先评估物料齐套率和产能负荷，避免打乱既定排产。",
       "Jǐnjí chādān bìxū xiān pínggū wùliào qítàolǜ hé chǎnnéng fùhè, bìmiǎn dǎluàn jìdìng páichǎn.",
       "Chèn đơn hàng khẩn cấp bắt buộc phải đánh giá tỷ lệ đồng bộ vật tư và phụ tải công suất trước, tránh làm xáo trộn lịch sản xuất đã định.",
       "Họp điều độ phản ứng nhanh khi có đơn hàng khẩn từ ban giám đốc.",
       "Đánh giá chèn đơn khẩn",
       [{"word": "插单", "pinyin": "chādān", "meaning": "chèn đơn hàng chen ngang đơn"},
        {"word": "评估", "pinyin": "pínggū", "meaning": "đánh giá định giá"},
        {"word": "齐套率", "pinyin": "qítàolǜ", "meaning": "tỷ lệ đồng bộ vật tư đủ bộ"}])

    it("q3_pmc_12", "Q3 - Quản lý sản xuất PMC", "commands", "Tổ trưởng sản xuất",
       "换模时间必须控制在三十分钟以内，严格按照快速换模标准流程操作。",
       "Huànmó shíjiān bìxū kòngzhì zài sānshí fēnzhōng yǐnèi, yángé ànzhào kuàisù huànmó biāozhǔn liúchéng cāozuò.",
       "Thời gian thay khuôn phải khống chế trong vòng ba mươi phút, nghiêm túc thao tác theo lưu trình thay khuôn nhanh SMED chuẩn.",
       "Rút ngắn thời gian chuyển đổi mã hàng trên máy ép và dập.",
       "Thay khuôn nhanh SMED",
       [{"word": "换模", "pinyin": "huànmó", "meaning": "thay khuôn đổi khuôn mold change"},
        {"word": "控制", "pinyin": "kòngzhì", "meaning": "khống chế kiểm soát kìm giữ"},
        {"word": "快速换模", "pinyin": "kuàisù huànmó", "meaning": "thay khuôn nhanh SMED"}])

    it("q3_wh_13", "Q3 - Quản trị kho bãi & Logistics", "warehouse", "Thủ kho",
       "长期不动的呆滞料要及时上报处理，释放仓储库位和资金占压。",
       "Chángqī búdòng de dāizhìliào yào jíshí shàngbào chǔlǐ, shìfàng cāngchǔ kùwèi hé zījīn zhànyā.",
       "Vật tư ứ đọng lâu ngày không dùng phải kịp thời báo cáo cấp trên xử lý, giải phóng vị trí kho và giảm tồn đọng vốn.",
       "Báo cáo phân loại vật tư tồn đọng chậm luân chuyển hàng quý.",
       "Xử lý vật tư ứ đọng",
       [{"word": "呆滞料", "pinyin": "dāizhìliào", "meaning": "vật tư ứ đọng hàng chậm luân chuyển"},
        {"word": "库位", "pinyin": "kùwèi", "meaning": "vị trí kho ngăn kho ô để hàng"},
        {"word": "占压", "pinyin": "zhànyā", "meaning": "chiếm dụng đọng vốn giam vốn"}])

    it("q3_wh_14", "Q3 - Quản trị kho bãi & Logistics", "warehouse", "Nhân viên xuất hàng",
       "装柜前必须对集装箱进行六面检查，确认箱体无破损、无异味、无漏水。",
       "Zhuāngguì qián bìxū duì jízhuāngxiāng jìnxíng liùmiàn jiǎnchá, quèrèn xiāngtǐ wú pòsǔn, wú yìwèi, wú lòushuǐ.",
       "Trước khi đóng hàng vào container bắt buộc phải kiểm tra sáu mặt thùng, xác nhận thân thùng không bị thủng rách, không mùi lạ, không dột nước.",
       "Tiêu chuẩn kiểm tra thùng container trước khi xếp hàng xuất khẩu.",
       "Kiểm tra container xuất khẩu",
       [{"word": "装柜", "pinyin": "zhuāngguì", "meaning": "đóng hàng vào container xếp hàng"},
        {"word": "集装箱", "pinyin": "jízhuāngxiāng", "meaning": "thùng container công ten nơ"},
        {"word": "破损", "pinyin": "pòsǔn", "meaning": "rách nát thủng hỏng vỡ nứt"}])

    it("q3_wh_15", "Q3 - Quản trị kho bãi & Logistics", "warehouse", "Tài xế giao nhận",
       "提货凭单必须由双方核对箱数无误后签字交接，作为结算运费的依据。",
       "Tíhuò píngdān bìxū yóu shuāngfāng héduì xiāngshù wúwù hòu qiānzì jiāojiē, zuòwéi jiésuàn yùnfèi de yījù.",
       "Phiếu giao nhận hàng phải được hai bên đối chiếu số lượng kiện chuẩn xác rồi mới ký tên bàn giao, làm căn cứ thanh toán cước vận tải.",
       "Bàn giao chứng từ giao nhận vận chuyển hàng hóa giữa lái xe và thủ kho.",
       "Ký nhận phiếu giao hàng",
       [{"word": "提货凭单", "pinyin": "tíhuò píngdān", "meaning": "phiếu giao nhận hàng biên nhận rút hàng"},
        {"word": "交接", "pinyin": "jiāojiē", "meaning": "bàn giao chuyển giao"},
        {"word": "结算", "pinyin": "jiésuàn", "meaning": "thanh toán quyết toán"}])

    # =========================================================================
    # PHẦN 4: QUYỂN 4 - QUẢN LÝ CHẤT LƯỢNG QA/QC, PHƯƠNG PHÁP 8D & EHS (20 MỤC)
    # =========================================================================
    it("q4_qa_01", "Q4 - Kiểm soát chất lượng QA/QC", "qc_qa", "Kỹ sư QA",
       "出现批量性质量异常时，必须在二十四小时内提交8D改善报告。",
       "Chūxiàn pīliàngxìng zhìliàng yìcháng shí, bìxū zài èrshísì xiǎoshí nèi tíjiāo bā-D gǎishàn bàogào.",
       "Khi phát sinh sự cố chất lượng mang tính hàng loạt, bắt buộc phải nộp báo cáo cải tiến 8D trong vòng hai mươi tư giờ.",
       "QA triển khai quy trình xử lý sự cố chất lượng nghiêm trọng.",
       "Báo cáo 8D",
       [{"word": "批量性", "pinyin": "pīliàngxìng", "meaning": "tính hàng loạt quy mô lớn"},
        {"word": "异常", "pinyin": "yìcháng", "meaning": "bất thường sự cố lỗi"},
        {"word": "8D报告", "pinyin": "bā-D bàogào", "meaning": "báo cáo giải quyết vấn đề 8 bước 8D"}])

    it("q4_qa_02", "Q4 - Kiểm soát chất lượng QA/QC", "qc_qa", "Kỹ sư QA",
       "不仅要找出问题的直接原因，更要深挖管理层面的根本原因并制定纠正预防措施。",
       "Bùjǐn yào zhǎochū wèntí de zhíjiē yuányīn, gèng yào shēnwā guǎnlǐ céngmiàn de gēnběn yuányīn bìng zhìdìng jiūzhèng yùfáng cuòshī.",
       "Không những phải tìm ra nguyên nhân trực tiếp của vấn đề, mà còn phải đào sâu nguyên nhân gốc rễ ở tầng quản lý và đề ra biện pháp khắc phục phòng ngừa.",
       "Phân tích nguyên nhân sự cố theo mô hình 5 Why trong báo cáo chất lượng.",
       "Biện pháp khắc phục phòng ngừa CAPA",
       [{"word": "根本原因", "pinyin": "gēnběn yuányīn", "meaning": "nguyên nhân gốc rễ root cause"},
        {"word": "深挖", "pinyin": "shēnwā", "meaning": "đào sâu phân tích kỹ"},
        {"word": "纠正预防措施", "pinyin": "jiūzhèng yùfáng cuòshī", "meaning": "biện pháp khắc phục và phòng ngừa CAPA"}])

    it("q4_qa_03", "Q4 - Kiểm soát chất lượng QA/QC", "qc_qa", "Kiểm soát viên IQC",
       "根据抽样检验标准，这批来料的不良率超过了接收质量限，作整批退货处理。",
       "Gēnjù chōuyàng jiǎnyàn biāozhǔn, zhè pī láiliào de bùliánglǜ chāoguò le jiēshōu zhìliàng xiàn, zuò zhěngpī tuìhuò chǔlǐ.",
       "Căn cứ theo tiêu chuẩn kiểm tra lấy mẫu, tỷ lệ lỗi của lô nguyên liệu nhập về này đã vượt quá giới hạn chất lượng chấp nhận (AQL), xử lý trả lại toàn bộ lô hàng.",
       "IQC lập biên bản từ chối nhận nguyên vật liệu không đạt chuẩn đầu vào.",
       "Trả lại cả lô hàng",
       [{"word": "抽样检验", "pinyin": "chōuyàng jiǎnyàn", "meaning": "kiểm tra lấy mẫu xác suất AQL"},
        {"word": "不良率", "pinyin": "bùliánglǜ", "meaning": "tỷ lệ hàng phế tỷ lệ lỗi defect rate"},
        {"word": "整批退货", "pinyin": "zhěngpī tuìhuò", "meaning": "trả lại nguyên cả lô hàng"}])

    it("q4_qa_04", "Q4 - Kiểm soát chất lượng QA/QC", "qc_qa", "Trưởng phòng QC",
       "所有检验员必须使用经过工程部签字盖章的封样件进行外观对比。",
       "Suǒyǒu jiǎnyànyuán bìxū shǐyòng jīngguò gōngchéngbù qiānzì gàizhāng de fēngyàngjiàn jìnxíng wàiguān duìbǐ.",
       "Tất cả kiểm soát viên bắt buộc phải sử dụng mẫu chuẩn đã được phòng kỹ thuật ký tên đóng dấu để so sánh đối chiếu ngoại quan.",
       "Quy chuẩn kiểm tra ngoại quan bằng mẫu niêm phong Golden Sample.",
       "Mẫu chuẩn niêm phong",
       [{"word": "检验员", "pinyin": "jiǎnyànyuán", "meaning": "nhân viên kiểm nghiệm KCS"},
        {"word": "封样件", "pinyin": "fēngyàngjiàn", "meaning": "sản phẩm mẫu chuẩn đã niêm phong phê duyệt"},
        {"word": "对比", "pinyin": "duìbǐ", "meaning": "so sánh đối chiếu"}])

    it("q4_qa_05", "Q4 - Kiểm soát chất lượng QA/QC", "qc_qa", "Kỹ sư độ tin cậy",
       "外壳零件必须通过四十八小时的盐雾测试，表面不能有任何生锈起泡现象。",
       "Wàiké língjiàn bìxū tōngguò sìshíbā xiǎoshí de yánwù cèshì, biǎomiàn bùnéng yǒu rènhé shēngxiù qǐpào xiànxiàng.",
       "Chi tiết vỏ ngoài bắt buộc phải vượt qua bài kiểm tra phun sương muối bốn mươi tám giờ, bề mặt không được có hiện tượng rỉ sét hay phồng rộp nào.",
       "Kiểm tra độ bền ăn mòn và độ tin cậy của lớp mạ bề mặt.",
       "Thử nghiệm phun sương muối",
       [{"word": "盐雾测试", "pinyin": "yánwù cèshì", "meaning": "thử nghiệm phun sương muối salt spray test"},
        {"word": "生锈", "pinyin": "shēngxiù", "meaning": "rỉ sét hoen gỉ"},
        {"word": "起泡", "pinyin": "qǐpào", "meaning": "phồng rộp rộp bọt khí"}])

    it("q4_ehs_06", "Q4 - An toàn vệ sinh lao động EHS", "ehs_5s", "Cán bộ an toàn EHS",
       "进入生产车间必须按规定穿戴劳保用品：防静电服、防砸鞋、防护手套。",
       "Jìnrù shēngchǎn chējiān bìxū àn guīdìng chuāndài láobǎo yòngpǐn: fángjìngdiàn fú, fángzá xié, fánghù shǒutào.",
       "Bước vào xưởng sản xuất phải trang bị đồ bảo hộ lao động đúng quy định: quần áo chống tĩnh điện, giày chống dập ngón, găng tay bảo hộ.",
       "Cán bộ an toàn nhắc nhở công nhân tại cửa kiểm soát an ninh vào xưởng.",
       "Trang bị bảo hộ lao động",
       [{"word": "劳保用品", "pinyin": "láobǎo yòngpǐn", "meaning": "đồ bảo hộ lao động PPE"},
        {"word": "防静电服", "pinyin": "fángjìngdiàn fú", "meaning": "quần áo bảo hộ chống tĩnh điện"},
        {"word": "防砸鞋", "pinyin": "fángzá xié", "meaning": "giày bảo hộ mũi thép chống dập ngón"}])

    it("q4_ehs_07", "Q4 - An toàn vệ sinh lao động EHS", "ehs_5s", "Cán bộ an toàn EHS",
       "消防栓和灭火器周围一米范围内严禁堆放任何物品，确保应急通道畅通！",
       "Xiāofángshuān hé mièhuǒqì zhōuwéi yī mǐ fànwéi nèi yánjìn duīfàng rènhé wùpǐn, quèbǎo yìngjí tōngdào chàngtōng!",
       "Trong phạm vi một mét xung quanh trụ cứu hỏa và bình chữa cháy nghiêm cấm xếp bất kỳ đồ đạc nào, đảm bảo lối thoát nạn khẩn cấp luôn thông thoáng!",
       "Kiểm tra an toàn phòng cháy chữa cháy định kỳ trong toàn nhà máy.",
       "Lối thoát nạn thông thoáng",
       [{"word": "消防栓", "pinyin": "xiāofángshuān", "meaning": "trụ nước chữa cháy họng cứu hỏa"},
        {"word": "灭火器", "pinyin": "mièhuǒqì", "meaning": "bình chữa cháy bình cứu hỏa"},
        {"word": "应急通道", "pinyin": "yìngjí tōngdào", "meaning": "lối thoát nạn khẩn cấp"},
        {"word": "畅通", "pinyin": "chàngtōng", "meaning": "thông suốt không bị cản trở"}])

    it("q4_ehs_08", "Q4 - An toàn vệ sinh lao động EHS", "ehs_5s", "Thanh tra an toàn EHS",
       "化学品液体发生泄漏时，立即用吸油棉吸收并向安全主管汇报，严禁用手直接接触！",
       "Huàxuépǐn yètǐ fāshēng xièlòu shí, lìjí yòng xīyóumián xīshōu bìng xiàng ānquán zhǔguǎn huìbào, yánjìn yòng shǒu zhíjiē jiēchù!",
       "Khi chất lỏng hóa chất bị rò rỉ tràn đổ, lập tức dùng bông thấm dầu thấm gom và báo cáo lên chủ quản an toàn, tuyệt đối cấm dùng tay trần tiếp xúc trực tiếp!",
       "Ứng phó sự cố tràn đổ hóa chất dung môi nguy hại trong khu vực pha chế.",
       "Xử lý tràn đổ hóa chất",
       [{"word": "泄漏", "pinyin": "xièlòu", "meaning": "rò rỉ chảy tràn thoát ra ngoài"},
        {"word": "吸油棉", "pinyin": "xīyóumián", "meaning": "bông xốp hút dầu hút hóa chất"},
        {"word": "接触", "pinyin": "jiēchù", "meaning": "tiếp xúc chạm vào"}])

    it("q4_ehs_09", "Q4 - An toàn vệ sinh lao động EHS", "ehs_5s", "Tổ trưởng sản xuất",
       "下班前各工位必须做好5S整理整顿，垃圾分类扔入指定垃圾桶，关闭工位电源。",
       "Xiàbān qián gè gōngwèi bìxū zuòhǎo wǔ-S zhěnglǐ zhěngdùn, lājī fēnlèi rēngrù zhǐdìng lājītǒng, guānbì gōngwèi diànyuán.",
       "Trước khi tan ca các vị trí làm việc phải thực hiện tốt 5S sàng lọc và sắp xếp, rác thải phân loại vứt vào đúng thùng quy định, tắt nguồn điện vị trí làm việc.",
       "Quy định dọn dẹp vệ sinh và an toàn năng lượng khi kết thúc ca làm việc.",
       "Dọn dẹp 5S tan ca",
       [{"word": "整理整顿", "pinyin": "zhěnglǐ zhěngdùn", "meaning": "sàng lọc và sắp xếp 5S Seiri Seiton"},
        {"word": "垃圾分类", "pinyin": "lājī fēnlèi", "meaning": "phân loại rác rưởi phế liệu"},
        {"word": "电源", "pinyin": "diànyuán", "meaning": "nguồn điện công tắc điện"}])

    it("q4_ehs_10", "Q4 - An toàn vệ sinh lao động EHS", "ehs_5s", "Cán bộ an toàn EHS",
       "高空作业必须系好安全带，并在地面设置安全警示隔离区。",
       "Gāokōng zuòyè bìxū jìhǎo ānquándài, bìng zài dìmiàn shèzhì ānquán jǐngshì gélíqū.",
       "Làm việc trên cao bắt buộc phải thắt dây đai an toàn, và thiết lập khu vực cách ly cảnh báo an toàn dưới mặt đất.",
       "Thực hiện công tác bảo dưỡng lắp đặt hệ thống thông gió trên cao.",
       "Làm việc trên cao an toàn",
       [{"word": "高空作业", "pinyin": "gāokōng zuòyè", "meaning": "làm việc trên cao thao tác trên cao"},
        {"word": "安全带", "pinyin": "ānquándài", "meaning": "dây đai an toàn đai bảo hộ ngã cao"},
        {"word": "隔离区", "pinyin": "gélíqū", "meaning": "khu vực cách ly rào chắn an toàn"}])

    it("q4_qa_11", "Q4 - Kiểm soát chất lượng QA/QC", "qc_qa", "Kỹ sư QA",
       "这批产品必须做全尺寸检验和跌落测试，确保包装防护强度达到运输标准。",
       "Zhè pī chǎnpǐn bìxū zuò quánchǐcun jiǎnyàn hé diēluò cèshì, quèbǎo bāozhuāng fánghù qiángdù dádào yùnshū biāozhǔn.",
       "Lô sản phẩm này bắt buộc phải đo toàn bộ kích thước và thử nghiệm rơi tự do, đảm bảo độ bền bảo vệ của bao bì đạt tiêu chuẩn vận chuyển.",
       "Kiểm tra độ tin cậy đóng gói xuất khẩu đường dài.",
       "Thử nghiệm rơi tự do Drop Test",
       [{"word": "全尺寸检验", "pinyin": "quánchǐcun jiǎnyàn", "meaning": "kiểm tra toàn bộ kích thước bản vẽ"},
        {"word": "跌落测试", "pinyin": "diēluò cèshì", "meaning": "thử nghiệm thả rơi drop test"},
        {"word": "强度", "pinyin": "qiángdù", "meaning": "cường độ độ bền sức chịu tải"}])

    it("q4_qa_12", "Q4 - Kiểm soát chất lượng QA/QC", "qc_qa", "Kiểm soát viên IPQC",
       "每两小时必须巡检一次，并在工位检验看板上记录实时不良率趋势图。",
       "Měi liǎng xiǎoshí bìxū xúnjiǎn yí cì, bìng zài gōngwèi jiǎnyàn kànbǎn shàng jìlù shíshí bùliánglǜ qūshìtú.",
       "Cứ hai tiếng bắt buộc phải kiểm tra tuần tra một lần, và ghi lại biểu đồ xu hướng tỷ lệ lỗi thời gian thực lên bảng thông tin kiểm tra tại vị trí.",
       "Quy định tuần tra giám sát chất lượng trực quan IPQC trên dây chuyền.",
       "Kiểm tra tuần tra IPQC",
       [{"word": "巡检", "pinyin": "xúnjiǎn", "meaning": "kiểm tra tuần tra tuần kiểm"},
        {"word": "看板", "pinyin": "kànbǎn", "meaning": "bảng hiển thị trực quan kanban"},
        {"word": "趋势图", "pinyin": "qūshìtú", "meaning": "biểu đồ xu hướng đồ thị"}])

    it("q4_ehs_13", "Q4 - An toàn vệ sinh lao động EHS", "ehs_5s", "Thanh tra an toàn EHS",
       "所有进入防静电车间的人员，必须在门口静电测试仪前检测静电手环和静电鞋！",
       "Suǒyǒu jìnrù fángjìngdiàn chējiān de rényuán, bìxū zài ménkǒu jìngdiàn cèshìyí qián jiǎncè jìngdiàn shǒuhuán hé jìngdiàn xié!",
       "Tất cả nhân sự bước vào xưởng chống tĩnh điện, bắt buộc phải đo kiểm tra vòng đeo tay chống tĩnh điện và giày chống tĩnh điện trước máy đo ở cửa ra vào!",
       "Quy định bắt buộc trước khi bước qua cửa kiểm soát vào phân xưởng điện tử SMT.",
       "Kiểm tra vòng tĩnh điện ESD",
       [{"word": "静电手环", "pinyin": "jìngdiàn shǒuhuán", "meaning": "vòng đeo tay chống tĩnh điện"},
        {"word": "静电鞋", "pinyin": "jìngdiàn xié", "meaning": "giày bảo hộ chống tĩnh điện"},
        {"word": "测试仪", "pinyin": "cèshìyí", "meaning": "máy đo máy thử nghiệm"}])

    it("q4_ehs_14", "Q4 - An toàn vệ sinh lao động EHS", "ehs_5s", "Cán bộ an toàn EHS",
       "化学品仓库外的紧急洗眼器每周必须试水一次，确保水压充足管路畅通。",
       "Huàxuépǐn cāngkù wài de jǐnjí xǐyǎnqì měizhōu bìxū shìshuǐ yí cì, quèbǎo shuǐyā chōngzú guǎnlù chàngtōng.",
       "Bồn rửa mắt khẩn cấp ngoài kho hóa chất mỗi tuần phải xả thử nước một lần, đảm bảo áp lực nước đầy đủ và đường ống thông suốt.",
       "Bảo dưỡng thiết bị cấp cứu y tế sự cố hóa chất nhà máy.",
       "Bồn rửa mắt khẩn cấp",
       [{"word": "洗眼器", "pinyin": "xǐyǎnqì", "meaning": "bồn rửa mắt vòi rửa mắt khẩn cấp"},
        {"word": "试水", "pinyin": "shìshuǐ", "meaning": "xả thử nước kiểm tra nước"},
        {"word": "管路", "pinyin": "guǎnlù", "meaning": "đường ống dẫn"}])

    it("q4_ehs_15", "Q4 - An toàn vệ sinh lao động EHS", "ehs_5s", "Cán bộ an toàn EHS",
       "车间内进行电焊或气割等动火作业，必须提前办理动火许可证并配备灭火器。",
       "Chējiān nèi jìnxíng diànhàn huò qìgē děng dònghuǒ zuòyè, bìxū tíqián bànlǐ dònghuǒ xǔkězhèng bìng pèibèi mièhuǒqì.",
       "Trong xưởng khi tiến hành hàn điện hoặc cắt hơi sinh lửa nhiệt, bắt buộc phải làm thủ tục cấp phép làm việc có lửa trước và bố trí bình chữa cháy đi kèm.",
       "Thủ tục an toàn nghiêm ngặt đối với công việc sinh lửa trong nhà máy.",
       "Giấy phép làm việc có lửa",
       [{"word": "动火作业", "pinyin": "dònghuǒ zuòyè", "meaning": "làm việc có sinh lửa nhiệt hot work"},
        {"word": "许可证", "pinyin": "xǔkězhèng", "meaning": "giấy phép chứng chỉ cho phép"},
        {"word": "气割", "pinyin": "qìgē", "meaning": "cắt kim loại bằng khí gas oxy"}])

    return items

def expand_database():
    print("=" * 60)
    print("NẠP BỔ SUNG CÂU & TỪ VỰNG TỪ GIÁO TRÌNH PDF (Q1 - Q4)")
    print("=" * 60)

    # 1. Đọc file sentences.json hiện có
    with open(SENTENCES_JSON_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    existing_items = data.get("items", [])
    categories = data.get("categories", [])
    existing_ids = {it["id"] for it in existing_items}
    print(f"-> Hiện có trong cơ sở dữ liệu: {len(existing_items)} mục")

    # 2. Lấy danh sách mục mới
    new_items = get_new_curriculum_items()
    print(f"-> Danh sách mới chuẩn bị thêm: {len(new_items)} mục")

    # 3. Lọc trùng lặp
    added_count = 0
    for item in new_items:
        if item["id"] not in existing_ids:
            existing_items.append(item)
            existing_ids.add(item["id"])
            added_count += 1

    print(f"-> Đã bổ sung thành công: {added_count} mục mới!")
    total_count = len(existing_items)
    print(f"-> Tổng quy mô kho dữ liệu sau nâng cấp: {total_count} mục")

    # 4. Cập nhật metadata
    data["metadata"]["total_items"] = total_count
    data["metadata"]["totalItems"] = total_count
    data["metadata"]["version"] = "5.0"
    data["metadata"]["updated_at"] = datetime.now().isoformat()
    data["items"] = existing_items

    # 5. Ghi lại file sentences.json
    with open(SENTENCES_JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"[OK] Đã ghi sentences.json: {SENTENCES_JSON_PATH}")

    # 6. Đồng bộ sang factory_data.js
    js_content = f"""// Tiếng Trung Công Xưởng Thông Minh - Tự động đồng bộ chuẩn hóa
window.FACTORY_DATA = {json.dumps(data, ensure_ascii=False, indent=2)};
"""
    with open(FACTORY_DATA_JS_PATH, "w", encoding="utf-8") as f:
        f.write(js_content)
    print(f"[OK] Đã ghi factory_data.js: {FACTORY_DATA_JS_PATH}")
    print("=" * 60)
    print("ĐỒNG BỘ DỮ LIỆU HOÀN TẤT THÀNH CÔNG 100%!")

if __name__ == "__main__":
    expand_database()
