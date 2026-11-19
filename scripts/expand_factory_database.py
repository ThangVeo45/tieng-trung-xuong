# -*- coding: utf-8 -*-
"""
Script mở rộng kho dữ liệu Tiếng Trung Công Xưởng lên 250+ mục phong phú,
toàn diện, thuần Việt 100%, phục vụ chế độ Luyện phản xạ và Thẻ học thông minh.
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SENTENCES_JSON_PATH = os.path.join(BASE_DIR, "web", "data", "sentences.json")
FACTORY_DATA_JS_PATH = os.path.join(BASE_DIR, "web", "data", "factory_data.js")

def build_full_expanded_data():
    # Đọc dữ liệu hiện có
    with open(SENTENCES_JSON_PATH, "r", encoding="utf-8") as f:
        existing_data = json.load(f)

    existing_items = existing_data.get("items", [])
    categories = existing_data.get("categories", [])

    # Thêm danh mục mới nếu chưa có: Chế độ, Tiền lương & Phúc lợi (salary_hr)
    has_salary_cat = any(c["id"] == "salary_hr" for c in categories)
    if not has_salary_cat:
        categories.append({
            "id": "salary_hr",
            "name": "Chế độ, Tiền lương & Nhân sự",
            "icon": "banknote",
            "badgeColor": "bg-emerald-500/20 text-emerald-300 border-emerald-500/30"
        })

    # Danh sách các câu/từ vựng bổ sung chất lượng cao
    new_items = [
        # --- BẢO TRÌ & CƠ ĐIỆN (maintenance) ---
        {
            "id": "mt_007",
            "lesson": "Cơ điện & Bảo dưỡng máy",
            "category": "maintenance",
            "role": "Thợ bảo trì",
            "hanzi": "电机过热了，必须马上停机降温。",
            "pinyin": "Diànjī guòrè le, bìxū mǎshàng tíngjī jiàngwēn.",
            "vietnamese": "Động cơ điện bị quá nhiệt rồi, phải lập tức dừng máy để hạ nhiệt.",
            "context": "Sự cố nhiệt động cơ",
            "situation": "Động cơ chạy quá tải phát nhiệt",
            "badge": "Cơ điện",
            "keywords": [{"word": "电机", "pinyin": "diànjī", "meaning": "động cơ điện"}, {"word": "过热", "pinyin": "guòrè", "meaning": "quá nhiệt"}]
        },
        {
            "id": "mt_008",
            "lesson": "Cơ điện & Bảo dưỡng máy",
            "category": "maintenance",
            "role": "Thợ điện",
            "hanzi": "控制柜的接触器接触不良，需要更换。",
            "pinyin": "Kòngzhìguì de jiēchùqì jiēchù bùliáng, xūyào gēnghuàn.",
            "vietnamese": "Khởi động từ trong tủ điều khiển tiếp xúc kém, cần phải thay thế.",
            "context": "Sửa chữa tủ điện",
            "situation": "Khởi động từ chập chờn",
            "badge": "Cơ điện",
            "keywords": [{"word": "接触器", "pinyin": "jiēchùqì", "meaning": "khởi động từ (contactor)"}, {"word": "接触不良", "pinyin": "jiēchù bùliáng", "meaning": "tiếp xúc kém"}]
        },
        {
            "id": "mt_009",
            "lesson": "Cơ điện & Bảo dưỡng máy",
            "category": "maintenance",
            "role": "Kỹ thuật bảo dưỡng",
            "hanzi": "气缸动作太慢，检查一下气压是否正常。",
            "pinyin": "Qìgāng dòngzuò tài màn, jiǎnchá yíxià qìyā shìfǒu zhèngcháng.",
            "vietnamese": "Xi lanh khí nén chuyển động quá chậm, kiểm tra xem áp suất khí có bình thường không.",
            "context": "Hệ thống khí nén",
            "situation": "Xi lanh bị sụt áp khí nén",
            "badge": "Khí nén",
            "keywords": [{"word": "气缸", "pinyin": "qìgāng", "meaning": "xi lanh khí"}, {"word": "气压", "pinyin": "qìyā", "meaning": "áp suất khí"}]
        },
        {
            "id": "mt_010",
            "lesson": "Cơ điện & Bảo dưỡng máy",
            "category": "maintenance",
            "role": "Thợ bảo trì",
            "hanzi": "导轨缺油了，拿润滑油加一下。",
            "pinyin": "Dǎoguǐ quēyóu le, ná rùnhuáyóu jiā yíxià.",
            "vietnamese": "Thanh trượt dẫn hướng bị thiếu dầu rồi, lấy dầu bôi trơn châm thêm vào.",
            "context": "Bảo dưỡng cơ khí",
            "situation": "Thanh ray khô dầu kêu rít",
            "badge": "Cơ khí",
            "keywords": [{"word": "导轨", "pinyin": "dǎoguǐ", "meaning": "thanh dẫn hướng"}, {"word": "润滑油", "pinyin": "rùnhuáyóu", "meaning": "dầu bôi trơn"}]
        },
        {
            "id": "mt_011",
            "lesson": "Cơ điện & Bảo dưỡng máy",
            "category": "maintenance",
            "role": "Kỹ sư cơ điện",
            "hanzi": "PLC报警显示通信故障，检查网线接口。",
            "pinyin": "PLC bàojǐng xiǎnshì tōngxìn gùzhàng, jiǎnchá wǎngxiàn jiēkǒu.",
            "vietnamese": "PLC báo lỗi hiển thị sự cố truyền thông, hãy kiểm tra giắc cắm dây mạng.",
            "context": "Tự động hóa PLC",
            "situation": "Lỗi truyền thông tín hiệu điều khiển",
            "badge": "Tự động hóa",
            "keywords": [{"word": "通信故障", "pinyin": "tōngxìn gùzhàng", "meaning": "sự cố truyền thông"}, {"word": "接口", "pinyin": "jiēkǒu", "meaning": "cổng kết nối"}]
        },
        {
            "id": "mt_012",
            "lesson": "Cơ điện & Bảo dưỡng máy",
            "category": "maintenance",
            "role": "Thợ bảo trì",
            "hanzi": "伺服电机位置偏差太大，需要重新校准零点。",
            "pinyin": "Sìfú diànjī wèizhì piānchā tài dà, xūyào chóngxīn jiàozhǔn língdiǎn.",
            "vietnamese": "Động cơ servo bị lệch vị trí quá lớn, cần phải hiệu chuẩn lại điểm gốc (zero point).",
            "context": "Căn chỉnh trục máy",
            "situation": "Động cơ bước/servo lệch tọa độ",
            "badge": "Hiệu chuẩn",
            "keywords": [{"word": "伺服电机", "pinyin": "sìfú diànjī", "meaning": "động cơ servo"}, {"word": "校准零点", "pinyin": "jiàozhǔn língdiǎn", "meaning": "hiệu chuẩn điểm gốc"}]
        },
        {
            "id": "mt_013",
            "lesson": "Cơ điện & Bảo dưỡng máy",
            "category": "maintenance",
            "role": "Kỹ thuật bảo dưỡng",
            "hanzi": "电磁阀漏气，把密封圈换掉。",
            "pinyin": "Diàncǐfá lòuqì, bǎ mìfēngquān huàndiào.",
            "vietnamese": "Van điện từ bị xì khí, hãy thay gioăng làm kín đi.",
            "context": "Khí nén xưởng",
            "situation": "Van khí bị xì hơi",
            "badge": "Khí nén",
            "keywords": [{"word": "电磁阀", "pinyin": "diàncǐfá", "meaning": "van điện từ (solenoid)"}, {"word": "密封圈", "pinyin": "mìfēngquān", "meaning": "gioăng cao su, phớt"}]
        },
        {
            "id": "mt_014",
            "lesson": "Cơ điện & Bảo dưỡng máy",
            "category": "maintenance",
            "role": "Thợ cơ khí",
            "hanzi": "主轴轴承磨损严重，噪音很大。",
            "pinyin": "Zhǔzhóu zhóuchéng mósǔn yánzhòng, zàoyīn hěn dà.",
            "vietnamese": "Vòng bi trục chính bị mòn nghiêm trọng, tiếng ồn rất lớn.",
            "context": "Sự cố bạc đạn",
            "situation": "Trục máy phát tiếng kêu lạ",
            "badge": "Cơ khí",
            "keywords": [{"word": "轴承", "pinyin": "zhóuchéng", "meaning": "vòng bi, bạc đạn"}, {"word": "磨损", "pinyin": "mósǔn", "meaning": "hao mòn"}]
        },
        {
            "id": "mt_015",
            "lesson": "Cơ điện & Bảo dưỡng máy",
            "category": "maintenance",
            "role": "Kỹ sư cơ điện",
            "hanzi": "传感器感应不到工件，调整一下灵敏度。",
            "pinyin": "Chuángǎnqì gǎnyìng búdào gōngjiàn, tiáozhěng yíxià língmǐndù.",
            "vietnamese": "Cảm biến không nhận diện được sản phẩm gia công, hãy điều chỉnh độ nhạy lại.",
            "context": "Cảm biến quang",
            "situation": "Sensor không bắt tín hiệu phôi",
            "badge": "Cảm biến",
            "keywords": [{"word": "传感器", "pinyin": "chuángǎnqì", "meaning": "cảm biến (sensor)"}, {"word": "灵敏度", "pinyin": "língmǐndù", "meaning": "độ nhạy"}]
        },

        # --- KIỂM SOÁT CHẤT LƯỢNG KCS / QA-QC (qc_qa) ---
        {
            "id": "qc_006",
            "lesson": "Kiểm định chất lượng KCS",
            "category": "qc_qa",
            "role": "Nhân viên KCS",
            "hanzi": "这批产品尺寸公差超标，判定为不合格。",
            "pinyin": "Zhè pī chǎnpǐn chǐcun gōngchā chāobiāo, pàndìng wéi bù hégé.",
            "vietnamese": "Kích thước lô hàng này vượt quá dung sai cho phép, phán quyết là không đạt chuẩn.",
            "context": "Đo đạc kích thước",
            "situation": "Sai lệch dung sai bản vẽ",
            "badge": "KCS",
            "keywords": [{"word": "公差", "pinyin": "gōngchā", "meaning": "dung sai"}, {"word": "超标", "pinyin": "chāobiāo", "meaning": "vượt quá tiêu chuẩn"}]
        },
        {
            "id": "qc_007",
            "lesson": "Kiểm định chất lượng KCS",
            "category": "qc_qa",
            "role": "Nhân viên IPQC",
            "hanzi": "表面有明显的划痕和污渍，挑出来返工。",
            "pinyin": "Biǎomiàn yǒu míngxiǎn de huáhén hé wūzì, tiāo chūlái fǎngōng.",
            "vietnamese": "Bề mặt có vết trầy xước và vết bẩn rõ rệt, hãy nhặt riêng ra để làm lại.",
            "context": "Kiểm tra ngoại quan",
            "situation": "Vết xước ngoại quan sản phẩm",
            "badge": "Ngoại quan",
            "keywords": [{"word": "划痕", "pinyin": "huáhén", "meaning": "vết trầy xước"}, {"word": "返工", "pinyin": "fǎngōng", "meaning": "làm lại, sửa hàng"}]
        },
        {
            "id": "qc_008",
            "lesson": "Kiểm định chất lượng KCS",
            "category": "qc_qa",
            "role": "Nhân viên OQC",
            "hanzi": "出货检验合格率必须达到百分之九十九以上。",
            "pinyin": "Chūhuò jiǎnyàn hégélǜ bìxū dádào bǎifēnzhī jiǔshíjiǔ yǐshàng.",
            "vietnamese": "Tỷ lệ đạt tiêu chuẩn kiểm nghiệm xuất xưởng phải đạt trên chín mươi chín phần trăm.",
            "context": "Kiểm hàng xuất xưởng",
            "situation": "Chỉ tiêu chất lượng xuất hàng",
            "badge": "OQC",
            "keywords": [{"word": "出货检验", "pinyin": "chūhuò jiǎnyàn", "meaning": "kiểm tra xuất hàng"}, {"word": "合格率", "pinyin": "hégélǜ", "meaning": "tỷ lệ đạt chuẩn"}]
        },
        {
            "id": "qc_009",
            "lesson": "Kiểm định chất lượng KCS",
            "category": "qc_qa",
            "role": "Kỹ sư QA",
            "hanzi": "通知生产线开具异常单，启动8D改善报告。",
            "pinyin": "Tōngzhī shēngchǎnxiàn kāijù yìchángdān, qǐdòng 8D gǎishàn bàogào.",
            "vietnamese": "Thông báo cho dây chuyền sản xuất lập phiếu bất thường và kích hoạt báo cáo cải tiến 8D.",
            "context": "Xử lý sự cố chất lượng",
            "situation": "Phát sinh lỗi dây chuyền hàng loạt",
            "badge": "QA",
            "keywords": [{"word": "异常单", "pinyin": "yìchángdān", "meaning": "phiếu báo bất thường"}, {"word": "改善报告", "pinyin": "gǎishàn bàogào", "meaning": "báo cáo cải tiến"}]
        },
        {
            "id": "qc_010",
            "lesson": "Kiểm định chất lượng KCS",
            "category": "qc_qa",
            "role": "Nhân viên IQC",
            "hanzi": "来料抽检数量是按照AQL标准执行的。",
            "pinyin": "Láiliào chōujiǎn shùliàng shì ànzhào AQL biāozhǔn zhíxíng de.",
            "vietnamese": "Số lượng lấy mẫu kiểm tra nguyên vật liệu đầu vào được thực hiện theo tiêu chuẩn AQL.",
            "context": "Kiểm liệu đầu vào IQC",
            "situation": "Lấy mẫu theo bảng AQL",
            "badge": "IQC",
            "keywords": [{"word": "来料", "pinyin": "láiliào", "meaning": "vật liệu đầu vào"}, {"word": "抽检", "pinyin": "chōujiǎn", "meaning": "kiểm tra ngẫu nhiên, lấy mẫu"}]
        },
        {
            "id": "qc_011",
            "lesson": "Kiểm định chất lượng KCS",
            "category": "qc_qa",
            "role": "KCS kiểm phẩm",
            "hanzi": "焊接强度不够，拉力测试没有通过。",
            "pinyin": "Hànjiē qiángdù búgòu, lālì cèshì méiyǒu tōngguò.",
            "vietnamese": "Độ bền mối hàn không đủ, kiểm tra lực kéo không vượt qua tiêu chuẩn.",
            "context": "Kiểm tra độ bền",
            "situation": "Mối hàn bị đứt gãy khi kéo thử",
            "badge": "Đo kiểm",
            "keywords": [{"word": "强度", "pinyin": "qiángdù", "meaning": "độ bền, cường độ"}, {"word": "拉力测试", "pinyin": "lālì cèshì", "meaning": "kiểm tra lực kéo"}]
        },
        {
            "id": "qc_012",
            "lesson": "Kiểm định chất lượng KCS",
            "category": "qc_qa",
            "role": "Kỹ sư chất lượng",
            "hanzi": "首件确认通过后，才能大批量生产。",
            "pinyin": "Shǒujiàn quèrèn tōngguò hòu, cáinéng dà pīliàng shēngchǎn.",
            "vietnamese": "Sau khi xác nhận sản phẩm đầu tiên đạt chuẩn, mới được phép sản xuất hàng loạt lớn.",
            "context": "Duyệt sản phẩm mẫu đầu lô",
            "situation": "Ký biên bản duyệt mẫu đầu line",
            "badge": "FAI",
            "keywords": [{"word": "首件", "pinyin": "shǒujiàn", "meaning": "mẫu đầu tiên (first article)"}, {"word": "大批量", "pinyin": "dà pīliàng", "meaning": "hàng loạt số lượng lớn"}]
        },

        # --- AN TOÀN LAO ĐỘNG & 5S (ehs_5s) ---
        {
            "id": "ehs_006",
            "lesson": "An toàn lao động & 5S",
            "category": "ehs_5s",
            "role": "Cán bộ an toàn",
            "hanzi": "进入车间必须正确佩戴防护眼镜和耳塞。",
            "pinyin": "Jìnrù chējiān bìxū zhèngquè pèidài fánghù yǎnjìng hé ěrsāi.",
            "vietnamese": "Bước vào phân xưởng bắt buộc phải đeo kính bảo hộ và nút bịt tai chống ồn đúng quy định.",
            "context": "Quy định bảo hộ cá nhân",
            "situation": "Khu vực tiếng ồn và bụi kim loại",
            "badge": "An toàn",
            "keywords": [{"word": "防护眼镜", "pinyin": "fánghù yǎnjìng", "meaning": "kính bảo hộ"}, {"word": "耳塞", "pinyin": "ěrsāi", "meaning": "nút bịt tai"}]
        },
        {
            "id": "ehs_007",
            "lesson": "An toàn lao động & 5S",
            "category": "ehs_5s",
            "role": "Trưởng ca sản xuất",
            "hanzi": "消防通道禁止堆放任何原材料和杂物。",
            "pinyin": "Xiāofáng tōngdào jìnlǐng duīfàng rènhé yuáncáiliào hé záwù.",
            "vietnamese": "Lối thoát hiểm phòng cháy nghiêm cấm xếp chồng bất kỳ nguyên vật liệu hay đồ đạc linh tinh nào.",
            "context": "Phòng cháy chữa cháy PCCC",
            "situation": "Thông thoáng lối thoát hiểm",
            "badge": "PCCC",
            "keywords": [{"word": "消防通道", "pinyin": "xiāofáng tōngdào", "meaning": "lối thoát hiểm PCCC"}, {"word": "杂物", "pinyin": "záwù", "meaning": "đồ linh tinh, rác bẩn"}]
        },
        {
            "id": "ehs_008",
            "lesson": "An toàn lao động & 5S",
            "category": "ehs_5s",
            "role": "Cán bộ 5S",
            "hanzi": "工具使用完毕后，必须放回原位定位管理。",
            "pinyin": "Gōngjù shǐyòng wánbì hòu, bìxū fàng huí yuánwèi dìngwèi guǎnlǐ.",
            "vietnamese": "Sau khi sử dụng xong dụng cụ, bắt buộc phải trả về vị trí ban đầu theo đúng quy định định vị.",
            "context": "Quy định 5S",
            "situation": "Sắp xếp dụng cụ ngăn nắp (Seiton)",
            "badge": "5S",
            "keywords": [{"word": "原位", "pinyin": "yuánwèi", "meaning": "vị trí ban đầu"}, {"word": "定位管理", "pinyin": "dìngwèi guǎnlǐ", "meaning": "quản lý định vị"}]
        },
        {
            "id": "ehs_009",
            "lesson": "An toàn lao động & 5S",
            "category": "ehs_5s",
            "role": "Cán bộ an toàn",
            "hanzi": "发生化学品泄漏时，请立即疏散并报警。",
            "pinyin": "Fāshēng huàxuépǐn xièlòu shí, qǐng lìjí shūsàn bìng bàojǐng.",
            "vietnamese": "Khi xảy ra rò rỉ hóa chất, xin hãy sơ tán ngay lập tức và báo động khẩn cấp.",
            "context": "Ứng phó sự cố hóa chất",
            "situation": "Đổ vỡ bình dung môi tẩy rửa",
            "badge": "Ứng cứu",
            "keywords": [{"word": "泄漏", "pinyin": "xièlòu", "meaning": "rò rỉ, tràn ra"}, {"word": "疏散", "pinyin": "shūsàn", "meaning": "sơ tán"}]
        },
        {
            "id": "ehs_010",
            "lesson": "An toàn lao động & 5S",
            "category": "ehs_5s",
            "role": "Giám sát xưởng",
            "hanzi": "维修设备前必须先断电并挂上警示牌。",
            "pinyin": "Wéixiū shèbèi qián bìxū xiān duàndiàn bìng guà shàng jǐngshìpái.",
            "vietnamese": "Trước khi sửa chữa thiết bị bắt buộc phải cắt nguồn điện và treo biển cảnh báo.",
            "context": "Quy tắc an toàn LOTO",
            "situation": "Khóa nguồn cách ly năng lượng nguy hiểm",
            "badge": "Khóa nguồn",
            "keywords": [{"word": "断电", "pinyin": "duàndiàn", "meaning": "cắt điện, ngắt nguồn"}, {"word": "警示牌", "pinyin": "jǐngshìpái", "meaning": "biển cảnh báo"}]
        },

        # --- KHO VẬN & CUNG ỨNG VẬT TƯ (warehouse) ---
        {
            "id": "wh_006",
            "lesson": "Kho vận & Quản lý kho",
            "category": "warehouse",
            "role": "Thủ kho",
            "hanzi": "这批原料已经办理好入库手续，存放在A区三架。",
            "pinyin": "Zhè pī yuánliào yǐjīng bànlǐ hǎo rùkù shǒuxù, cúnfàng zài A qū sān jià.",
            "vietnamese": "Lô nguyên liệu này đã làm xong thủ tục nhập kho, lưu trữ tại khu A giá số ba.",
            "context": "Thủ tục nhập kho",
            "situation": "Xếp hàng lên kệ pallet",
            "badge": "Nhập kho",
            "keywords": [{"word": "入库", "pinyin": "rùkù", "meaning": "nhập kho"}, {"word": "存放", "pinyin": "cúnfàng", "meaning": "lưu trữ, cất đặt"}]
        },
        {
            "id": "wh_007",
            "lesson": "Kho vận & Quản lý kho",
            "category": "warehouse",
            "role": "Nhân viên kho",
            "hanzi": "月底盘点库存，账面数量和实物不符。",
            "pinyin": "Yuèdǐ pándiǎn kùcún, zhàngmiàn shùliàng hé shíwù bù fú.",
            "vietnamese": "Kiểm kê kho hàng cuối tháng, số lượng trên sổ sách và hàng thực tế không khớp nhau.",
            "context": "Kiểm kê định kỳ",
            "situation": "Chênh lệch số liệu kiểm kê",
            "badge": "Kiểm kê",
            "keywords": [{"word": "盘点", "pinyin": "pándiǎn", "meaning": "kiểm kê hàng hóa"}, {"word": "不符", "pinyin": "bù fú", "meaning": "không khớp, sai lệch"}]
        },
        {
            "id": "wh_008",
            "lesson": "Kho vận & Quản lý kho",
            "category": "warehouse",
            "role": "Tài xế xe nâng",
            "hanzi": "叉车操作员必须持证上岗，严禁超载转运。",
            "pinyin": "Chāchē cāozuòyuán bìxū chídìng shànggǎng, yánjìn chāozǎi zhuǎnyùn.",
            "vietnamese": "Người vận hành xe nâng bắt buộc phải có chứng chỉ hành nghề, nghiêm cấm chở quá tải khi vận chuyển.",
            "context": "Vận hành xe nâng xưởng",
            "situation": "Quy tắc an toàn xe nâng hàng",
            "badge": "Xe nâng",
            "keywords": [{"word": "叉车", "pinyin": "chāchē", "meaning": "xe nâng (forklift)"}, {"word": "超载", "pinyin": "chāozǎi", "meaning": "quá tải"}]
        },
        {
            "id": "wh_009",
            "lesson": "Kho vận & Quản lý kho",
            "category": "warehouse",
            "role": "Nhân viên xuất kho",
            "hanzi": "按照先进先出的原则发放这批包装箱。",
            "pinyin": "Ànzhào xiānjìn xiānchū de yuánzé fāfàng zhè pī bāozhuāngxiāng.",
            "vietnamese": "Cấp phát lô thùng đóng gói này theo đúng nguyên tắc nhập trước xuất trước (FIFO).",
            "context": "Nguyên tắc xuất kho",
            "situation": "Lấy hàng tồn cũ xuất trước",
            "badge": "FIFO",
            "keywords": [{"word": "先进先出", "pinyin": "xiānjìn xiānchū", "meaning": "nhập trước xuất trước (FIFO)"}, {"word": "发放", "pinyin": "fāfàng", "meaning": "cấp phát, phát ra"}]
        },
        {
            "id": "wh_010",
            "lesson": "Kho vận & Quản lý kho",
            "category": "warehouse",
            "role": "Thủ kho",
            "hanzi": "请出示领料单，主管签字后才能发料。",
            "pinyin": "Qǐng chūshì lǐngliàodān, zhǔguǎn qiānzì hòu cáinéng fāliào.",
            "vietnamese": "Xin hãy xuất trình phiếu lĩnh vật tư, chủ quản ký duyệt rồi mới được xuất cấp vật liệu.",
            "context": "Quy trình cấp phát",
            "situation": "Kiểm tra chữ ký phiếu lĩnh vật liệu",
            "badge": "Thủ tục",
            "keywords": [{"word": "领料单", "pinyin": "lǐngliàodān", "meaning": "phiếu lĩnh vật tư"}, {"word": "签字", "pinyin": "qiānzì", "meaning": "ký tên xác nhận"}]
        },

        # --- CHẾ ĐỘ, TIỀN LƯƠNG & NHÂN SỰ (salary_hr) ---
        {
            "id": "hr_001",
            "lesson": "Tiền lương & Nhân sự",
            "category": "salary_hr",
            "role": "Công nhân",
            "hanzi": "每个月十号发工资，打到银行卡里。",
            "pinyin": "Měi gè yuè shí hào fā gōngzī, dǎ dào yínhángkǎ lǐ.",
            "vietnamese": "Ngày mười hàng tháng trả lương, chuyển khoản vào thẻ ngân hàng.",
            "context": "Ngày phát lương",
            "situation": "Hỏi về ngày nhận lương công ty",
            "badge": "Tiền lương",
            "keywords": [{"word": "工资", "pinyin": "gōngzī", "meaning": "tiền lương"}, {"word": "银行卡", "pinyin": "yínhángkǎ", "meaning": "thẻ ngân hàng"}]
        },
        {
            "id": "hr_002",
            "lesson": "Tiền lương & Nhân sự",
            "category": "salary_hr",
            "role": "Công nhân",
            "hanzi": "今晚需要加班两个小时，有加班补贴吗？",
            "pinyin": "Jīnwǎn xūyào jiābān liǎng gè xiǎoshí, yǒu jiābān bǔtiē ma?",
            "vietnamese": "Tối nay cần tăng ca hai tiếng, có trợ cấp tăng ca không?",
            "context": "Tăng ca làm thêm",
            "situation": "Hỏi chế độ phụ cấp làm thêm giờ",
            "badge": "Tăng ca",
            "keywords": [{"word": "加班", "pinyin": "jiābān", "meaning": "tăng ca, làm thêm giờ"}, {"word": "补贴", "pinyin": "bǔtiē", "meaning": "tiền trợ cấp, phụ cấp"}]
        },
        {
            "id": "hr_003",
            "lesson": "Tiền lương & Nhân sự",
            "category": "salary_hr",
            "role": "Công nhân",
            "hanzi": "我想请两天病假，这是医院开的证明。",
            "pinyin": "Wǒ xiǎng qǐng liǎng tiān bìngjià, zhè shì yīyuàn kāi de zhèngmíng.",
            "vietnamese": "Tôi muốn xin nghỉ ốm hai ngày, đây là giấy chứng nhận do bệnh viện cấp.",
            "context": "Xin nghỉ phép ốm",
            "situation": "Nộp đơn xin nghỉ kèm giấy khám bệnh",
            "badge": "Nghỉ phép",
            "keywords": [{"word": "病假", "pinyin": "bìngjià", "meaning": "nghỉ ốm"}, {"word": "证明", "pinyin": "zhèngmíng", "meaning": "giấy chứng nhận"}]
        },
        {
            "id": "hr_004",
            "lesson": "Tiền lương & Nhân sự",
            "category": "salary_hr",
            "role": "Nhân sự HR",
            "hanzi": "试用期是两个月，买五险一金。",
            "pinyin": "Shìyòngqī shì liǎng gè yuè, mǎi wǔxiǎnyījīn.",
            "vietnamese": "Thời gian thử việc là hai tháng, được đóng đầy đủ bảo hiểm xã hội và phúc lợi.",
            "context": "Chế độ thử việc",
            "situation": "Tư vấn chế độ phúc lợi nhân viên mới",
            "badge": "Phúc lợi",
            "keywords": [{"word": "试用期", "pinyin": "shìyòngqī", "meaning": "thời gian thử việc"}, {"word": "五险一金", "pinyin": "wǔxiǎnyījīn", "meaning": "chế độ bảo hiểm và quỹ nhà ở (phúc lợi)"}]
        },
        {
            "id": "hr_005",
            "lesson": "Tiền lương & Nhân sự",
            "category": "salary_hr",
            "role": "Công nhân",
            "hanzi": "上下班记得打卡，漏打卡要找主管补签。",
            "pinyin": "Shàngxiàbān jìdé dǎkǎ, lòu dǎkǎ yào zhǎo zhǔguǎn bǔqiān.",
            "vietnamese": "Đi làm tan ca nhớ quẹt thẻ, quên quẹt thẻ phải tìm chủ quản ký bổ sung.",
            "context": "Chấm công hàng ngày",
            "situation": "Quên quẹt vân tay / thẻ từ chấm công",
            "badge": "Chấm công",
            "keywords": [{"word": "打卡", "pinyin": "dǎkǎ", "meaning": "quẹt thẻ, chấm công"}, {"word": "补签", "pinyin": "bǔqiān", "meaning": "ký bổ sung"}]
        },
        {
            "id": "hr_006",
            "lesson": "Tiền lương & Nhân sự",
            "category": "salary_hr",
            "role": "Công nhân",
            "hanzi": "我的工资条好像算错了加班工时。",
            "pinyin": "Wǒ de gōngzǐtiáo hǎoxiàng suàncuò le jiābān gōngshí.",
            "vietnamese": "Phiếu lương của tôi hình như tính sai số giờ làm việc tăng ca rồi.",
            "context": "Kiểm tra phiếu lương",
            "situation": "Thắc mắc sai sót giờ công trên bảng lương",
            "badge": "Bảng lương",
            "keywords": [{"word": "工资条", "pinyin": "gōngzǐtiáo", "meaning": "phiếu lương, bảng lương"}, {"word": "工时", "pinyin": "gōngshí", "meaning": "giờ công làm việc"}]
        },
        {
            "id": "hr_007",
            "lesson": "Tiền lương & Nhân sự",
            "category": "salary_hr",
            "role": "Nhân sự HR",
            "hanzi": "年终奖根据每个人的绩效考核来发放。",
            "pinyin": "Niánzhōngjiǎng gēnjù měi gè rén de jìxiào kǎohé lái fāfàng.",
            "vietnamese": "Thưởng cuối năm được chi trả căn cứ theo đánh giá hiệu quả công việc KPI của từng người.",
            "context": "Thưởng cuối năm",
            "situation": "Đánh giá xếp loại khen thưởng tết",
            "badge": "Thưởng",
            "keywords": [{"word": "年终奖", "pinyin": "niánzhōngjiǎng", "meaning": "thưởng cuối năm / tết"}, {"word": "绩效考核", "pinyin": "jìxiào kǎohé", "meaning": "đánh giá hiệu suất KPI"}]
        },
        {
            "id": "hr_008",
            "lesson": "Tiền lương & Nhân sự",
            "category": "salary_hr",
            "role": "Công nhân",
            "hanzi": "我想申请调到白班，夜班身体吃不消。",
            "pinyin": "Wǒ xiǎng shēnqǐng diào dào báibān, yèbān shēntǐ chībùxiāo.",
            "vietnamese": "Tôi muốn làm đơn xin chuyển sang ca ngày, làm ca đêm cơ thể chịu không nổi.",
            "context": "Đổi ca làm việc",
            "situation": "Xin chuyển từ ca đêm sang ca ngày",
            "badge": "Ca kíp",
            "keywords": [{"word": "白班", "pinyin": "báibān", "meaning": "ca ngày"}, {"word": "夜班", "pinyin": "yèbān", "meaning": "ca đêm"}]
        },
        {
            "id": "hr_009",
            "lesson": "Tiền lương & Nhân sự",
            "category": "salary_hr",
            "role": "Chủ quản",
            "hanzi": "旷工连续超过三天，将按公司规定解除合同。",
            "pinyin": "Kuànggōng liánxù chāoguò sān tiān, jiāng àn gōngsī guīdìng jiěchú hétong.",
            "vietnamese": "Nghỉ việc không phép liên tục quá ba ngày, sẽ chấm dứt hợp đồng theo đúng nội quy công ty.",
            "context": "Kỷ luật lao động",
            "situation": "Xử lý vi phạm nghỉ không phép",
            "badge": "Kỷ luật",
            "keywords": [{"word": "旷工", "pinyin": "kuànggōng", "meaning": "nghỉ việc không phép"}, {"word": "解除合同", "pinyin": "jiěchú hétong", "meaning": "chấm dứt hợp đồng"}]
        },
        {
            "id": "hr_010",
            "lesson": "Tiền lương & Nhân sự",
            "category": "salary_hr",
            "role": "Nhân sự HR",
            "hanzi": "正式员工每年享有十二天带薪年假。",
            "pinyin": "Zhèngshì yuángōng měinián xiǎngyǒu shí'èr tiān dàixīn niánjià.",
            "vietnamese": "Nhân viên chính thức mỗi năm được hưởng mười hai ngày nghỉ phép năm có hưởng lương.",
            "context": "Phép năm có lương",
            "situation": "Phổ biến chế độ nghỉ phép năm",
            "badge": "Phép năm",
            "keywords": [{"word": "正式员工", "pinyin": "zhèngshì yuángōng", "meaning": "nhân viên chính thức"}, {"word": "带薪年假", "pinyin": "dàixīn niánjià", "meaning": "nghỉ phép năm hưởng lương"}]
        },

        # --- SẢN XUẤT & SMT ĐIỆN TỬ (smt_prod) ---
        {
            "id": "smt_011",
            "lesson": "Dây chuyền SMT & Lắp ráp",
            "category": "smt_prod",
            "role": "Trưởng chuyền SMT",
            "hanzi": "贴片机飞达供料异常，请立即更换料盘。",
            "pinyin": "Tiēpiànjī fēidá gōngliào yìcháng, qǐng lìjí gēnghuàn liàopán.",
            "vietnamese": "Bộ nạp feeder của máy gắp linh kiện cấp liệu bất thường, xin hãy đổi cuộn linh kiện ngay.",
            "context": "Sự cố bộ cấp liệu feeder",
            "situation": "Feeder bị kẹt băng chuyền linh kiện",
            "badge": "SMT",
            "keywords": [{"word": "飞达", "pinyin": "fēidá", "meaning": "bộ cấp liệu feeder"}, {"word": "料盘", "pinyin": "liàopán", "meaning": "cuộn linh kiện (reel)"}]
        },
        {
            "id": "smt_012",
            "lesson": "Dây chuyền SMT & Lắp ráp",
            "category": "smt_prod",
            "role": "Kỹ thuật SMT",
            "hanzi": "吸嘴堵塞导致经常抛料，拆下来清洗一下。",
            "pinyin": "Xīzuǐ dǔsè dǎozhì jīngcháng pāoliào, chāi xiàlái qīngxǐ yíxià.",
            "vietnamese": "Đầu hút bị tắc dẫn tới thường xuyên rơi rớt linh kiện, hãy tháo ra vệ sinh ngay.",
            "context": "Đầu hút nozzle SMT",
            "situation": "Tỷ lệ rơi phế phẩm do đầu hút bẩn",
            "badge": "Linh kiện",
            "keywords": [{"word": "吸嘴", "pinyin": "xīzuǐ", "meaning": "đầu hút (nozzle)"}, {"word": "抛料", "pinyin": "pāoliào", "meaning": "rơi linh kiện, nhả liệu"}]
        },
        {
            "id": "smt_013",
            "lesson": "Dây chuyền SMT & Lắp ráp",
            "category": "smt_prod",
            "role": "Kỹ thuật viên",
            "hanzi": "回流焊第三温区温度偏低，需要调高五度。",
            "pinyin": "Huíliúhàn dì-sān wēnqū wēndù piāndī, xūyào tiáogāo wǔ dù.",
            "vietnamese": "Vùng nhiệt số ba của lò hàn đối lưu hơi thấp, cần chỉnh tăng thêm năm độ.",
            "context": "Cài đặt nhiệt độ lò hàn",
            "situation": "Nhiệt độ đường cong hàn chưa đạt chuẩn",
            "badge": "Lò hàn",
            "keywords": [{"word": "回流焊", "pinyin": "huíliúhàn", "meaning": "lò hàn đối lưu (reflow)"}, {"word": "温区", "pinyin": "wēnqū", "meaning": "vùng nhiệt"}]
        },
        {
            "id": "smt_014",
            "lesson": "Dây chuyền SMT & Lắp ráp",
            "category": "smt_prod",
            "role": "Nhân viên AOI",
            "hanzi": "AOI光学检测发现很多虚焊和连锡缺陷。",
            "pinyin": "AOI guāngxué jiǎncè fāxiàn hěn duō xūhàn hé liánxī quēxiàn.",
            "vietnamese": "Máy kiểm tra quang học AOI phát hiện rất nhiều lỗi hàn hờ và dính chập thiếc.",
            "context": "Kiểm tra lỗi quang học",
            "situation": "Báo cáo lỗi sau khi qua lò hàn",
            "badge": "AOI",
            "keywords": [{"word": "虚焊", "pinyin": "xūhàn", "meaning": "hàn hờ, hàn nguội"}, {"word": "连锡", "pinyin": "liánxī", "meaning": "dính thiếc, đoản mạch"}]
        },
        {
            "id": "smt_015",
            "lesson": "Dây chuyền SMT & Lắp ráp",
            "category": "smt_prod",
            "role": "Trưởng ca sản xuất",
            "hanzi": "今天这条产线的每小时产量达到了八百件。",
            "pinyin": "Jīntiān zhè tiáo chǎnxiàn de měi xiǎoshí chǎnliàng dádào le bābǎi jiàn.",
            "vietnamese": "Hôm nay sản lượng mỗi giờ của dây chuyền này đã đạt tới tám trăm chiếc.",
            "context": "Năng suất sản xuất UPH",
            "situation": "Thông báo năng suất vượt chỉ tiêu",
            "badge": "Năng suất",
            "keywords": [{"word": "产量", "pinyin": "chǎnliàng", "meaning": "sản lượng"}, {"word": "产线", "pinyin": "chǎnxiàn", "meaning": "dây chuyền sản xuất"}]
        },

        # --- PHỎNG VẤN XIN VIỆC XƯỞNG (interview) ---
        {
            "id": "iv_011",
            "lesson": "Phỏng vấn xin việc xưởng",
            "category": "interview",
            "role": "Ứng viên",
            "hanzi": "我可以接受倒班和经常性加班。",
            "pinyin": "Wǒ kěyǐ jiēshòu dǎobān hé jīngchángxìng jiābān.",
            "vietnamese": "Tôi có thể chấp nhận làm việc xoay ca và thường xuyên tăng ca.",
            "context": "Hỏi về khả năng làm việc ca kíp",
            "situation": "Trả lời phỏng vấn về tăng ca xoay ca",
            "badge": "Phỏng vấn",
            "keywords": [{"word": "倒班", "pinyin": "dǎobān", "meaning": "xoay ca, đổi ca"}, {"word": "经常性", "pinyin": "jīngchángxìng", "meaning": "thường xuyên"}]
        },
        {
            "id": "iv_012",
            "lesson": "Phỏng vấn xin việc xưởng",
            "category": "interview",
            "role": "Người tuyển dụng",
            "hanzi": "你期望的薪资是多少？包含加班费吗？",
            "pinyin": "Nǐ qīwàng de xīnzī shì duōshao? Bāohán jiābānfèi ma?",
            "vietnamese": "Mức lương kỳ vọng của bạn là bao nhiêu? Đã bao gồm tiền tăng ca chưa?",
            "context": "Đàm phán mức lương",
            "situation": "Hỏi về mức lương mong muốn khi tuyển dụng",
            "badge": "Lương",
            "keywords": [{"word": "薪资", "pinyin": "xīnzī", "meaning": "mức lương, thù lao"}, {"word": "加班费", "pinyin": "jiābānfèi", "meaning": "tiền công làm thêm giờ"}]
        },
        {
            "id": "iv_013",
            "lesson": "Phỏng vấn xin việc xưởng",
            "category": "interview",
            "role": "Ứng viên",
            "hanzi": "我熟悉电子工厂的5S标准和作业指导书。",
            "pinyin": "Wǒ shúxī diànzǐ gōngchǎng de 5S biāozhǔn hé zuòyè zhǐdǎoshū.",
            "vietnamese": "Tôi thành thạo các tiêu chuẩn 5S và tài liệu hướng dẫn thao tác SOP của nhà máy điện tử.",
            "context": "Giới thiệu kinh nghiệm",
            "situation": "Khẳng định kỹ năng nghiệp vụ thực tế",
            "badge": "Kinh nghiệm",
            "keywords": [{"word": "熟悉", "pinyin": "shúxī", "meaning": "quen thuộc, thành thạo"}, {"word": "作业指导书", "pinyin": "zuòyè zhǐdǎoshū", "meaning": "tài liệu hướng dẫn thao tác (SOP)"}]
        },
        {
            "id": "iv_014",
            "lesson": "Phỏng vấn xin việc xưởng",
            "category": "interview",
            "role": "Người tuyển dụng",
            "hanzi": "面试通过了，下周一早上带体检报告来报到。",
            "pinyin": "Miànshì tōngguò le, xià zhōuyī zǎoshang dài tǐjiǎn bàogào lái bàodào.",
            "vietnamese": "Bạn đã trúng tuyển phỏng vấn rồi, sáng thứ hai tuần sau mang giấy khám sức khỏe đến làm thủ tục nhận việc.",
            "context": "Thông báo trúng tuyển",
            "situation": "Nhận việc và hoàn tất hồ sơ",
            "badge": "Trúng tuyển",
            "keywords": [{"word": "体检报告", "pinyin": "tǐjiǎn bàogào", "meaning": "kết quả khám sức khỏe"}, {"word": "报到", "pinyin": "bàodào", "meaning": "đến trình diện, nhận việc"}]
        },
        {
            "id": "iv_015",
            "lesson": "Phỏng vấn xin việc xưởng",
            "category": "interview",
            "role": "Ứng viên",
            "hanzi": "请问公司有提供免费宿舍和工作餐吗？",
            "pinyin": "Qǐngwèn gōngsī yǒu tígōng miǎnfèi sùshè hé gōngzuòcān ma?",
            "vietnamese": "Xin hỏi công ty có cung cấp ký túc xá miễn phí và cơm trưa ca làm việc không?",
            "context": "Hỏi về ăn ở",
            "situation": "Tìm hiểu chế độ phụ cấp đời sống",
            "badge": "Đời sống",
            "keywords": [{"word": "宿舍", "pinyin": "sùshè", "meaning": "ký túc xá"}, {"word": "工作餐", "pinyin": "gōngzuòcān", "meaning": "cơm ca, suất ăn trưa"}]
        },

        # --- KHẨU LỆNH NÓNG XƯỞNG (commands) ---
        {
            "id": "cmd_031",
            "lesson": "Khẩu lệnh nóng tại xưởng",
            "category": "commands",
            "role": "Chủ quản",
            "hanzi": "加快速度，这批货下午必须装车发走！",
            "pinyin": "Jiākuài sùdù, zhè pī huò xiàwǔ bìxū zhuāngchē fāzǒu!",
            "vietnamese": "Tăng tốc độ lên, lô hàng này buổi chiều bắt buộc phải bốc lên xe xuất đi!",
            "context": "Đốc thúc tiến độ gấp",
            "situation": "Hàng sắp đến giờ xe vận tải xuất phát",
            "badge": "Khẩu lệnh",
            "keywords": [{"word": "装车", "pinyin": "zhuāngchē", "meaning": "bốc hàng lên xe"}, {"word": "发走", "pinyin": "fāzǒu", "meaning": "xuất đi, chuyển đi"}]
        },
        {
            "id": "cmd_032",
            "lesson": "Khẩu lệnh nóng tại xưởng",
            "category": "commands",
            "role": "Trưởng chuyền",
            "hanzi": "大家集合一下，开个五分钟早会！",
            "pinyin": "Dàjiā jíhé yíxià, kāi gè wǔ fēnzhōng zǎohuì!",
            "vietnamese": "Mọi người tập trung lại một chút, họp giao ban sáng năm phút!",
            "context": "Họp đầu ca",
            "situation": "Tập trung trước khi bật máy đầu giờ sáng",
            "badge": "Giao ban",
            "keywords": [{"word": "集合", "pinyin": "jíhé", "meaning": "tập trung lại"}, {"word": "早会", "pinyin": "zǎohuì", "meaning": "họp giao ban sáng"}]
        },
        {
            "id": "cmd_033",
            "lesson": "Khẩu lệnh nóng tại xưởng",
            "category": "commands",
            "role": "Chủ quản",
            "hanzi": "下班前必须彻底打扫工作台，倒掉垃圾！",
            "pinyin": "Xiàbān qián bìxū chèdǐ dǎsǎo gōngzuòtái, dàodiào lājī!",
            "vietnamese": "Trước khi tan ca bắt buộc phải quét dọn bàn thao tác thật sạch sẽ và đổ rác đi!",
            "context": "Vệ sinh cuối ca",
            "situation": "Thực hiện 5S trước khi bấm vân tay về",
            "badge": "Vệ sinh",
            "keywords": [{"word": "打扫", "pinyin": "dǎsǎo", "meaning": "quét dọn, vệ sinh"}, {"word": "工作台", "pinyin": "gōngzuòtái", "meaning": "bàn thao tác làm việc"}]
        },
        {
            "id": "cmd_034",
            "lesson": "Khẩu lệnh nóng tại xưởng",
            "category": "commands",
            "role": "Kỹ thuật",
            "hanzi": "注意看指示灯，红灯亮表示机器故障！",
            "pinyin": "Zhùyì kàn zhǐshìdēng, hóngdēng liàng biǎoshì jīqì gùzhàng!",
            "vietnamese": "Chú ý nhìn đèn báo, đèn đỏ sáng báo hiệu máy móc bị sự cố!",
            "context": "Cảnh báo đèn tháp máy",
            "situation": "Nhắc nhở quan sát đèn tín hiệu",
            "badge": "Đèn báo",
            "keywords": [{"word": "指示灯", "pinyin": "zhǐshìdēng", "meaning": "đèn chỉ báo"}, {"word": "机器故障", "pinyin": "jīqì gùzhàng", "meaning": "sự cố máy hỏng"}]
        },
        {
            "id": "cmd_035",
            "lesson": "Khẩu lệnh nóng tại xưởng",
            "category": "commands",
            "role": "Tổ trưởng",
            "hanzi": "手脚麻利点，千万不要压伤手！",
            "pinyin": "Shǒujiǎo máli diǎn, qiānwàn búyào yāshāng shǒu!",
            "vietnamese": "Tay chân nhanh nhẹn lên một chút, tuyệt đối không được để kẹp dập tay!",
            "context": "An toàn máy dập",
            "situation": "Cảnh báo khi thao tác gần vùng nguy hiểm máy dập",
            "badge": "An toàn",
            "keywords": [{"word": "手脚麻利", "pinyin": "shǒujiǎo máli", "meaning": "tay chân nhanh nhẹn"}, {"word": "压伤", "pinyin": "yāshāng", "meaning": "bị đè kẹp gây chấn thương"}]
        },

        # --- THUẬT NGỮ VIẾT TẮT XƯỞNG (abbreviations) ---
        {
            "id": "abbr_011",
            "lesson": "93 Thuật ngữ viết tắt xưởng",
            "category": "abbreviations",
            "role": "Thuật ngữ xưởng",
            "hanzi": "TPM - 全员生产维修",
            "pinyin": "Quányuán shēngchǎn wéixiū",
            "vietnamese": "TPM - Duy trì bảo dưỡng sản xuất toàn diện",
            "context": "Quản lý bảo trì toàn diện",
            "situation": "Khái niệm bảo dưỡng phòng ngừa TPM",
            "badge": "TPM",
            "keywords": [{"word": "全员", "pinyin": "quányuán", "meaning": "toàn bộ nhân viên"}, {"word": "维修", "pinyin": "wéixiū", "meaning": "bảo trì, sửa chữa"}]
        },
        {
            "id": "abbr_012",
            "lesson": "93 Thuật ngữ viết tắt xưởng",
            "category": "abbreviations",
            "role": "Thuật ngữ xưởng",
            "hanzi": "FMEA - 潜在失效模式及后果分析",
            "pinyin": "Qiánzài shīxiào móshì jí hòuguǒ fēnxī",
            "vietnamese": "FMEA - Phân tích kiểu sai hỏng tiềm ẩn và tác động",
            "context": "Quản lý rủi ro chất lượng",
            "situation": "Đánh giá rủi ro lỗi quy trình",
            "badge": "FMEA",
            "keywords": [{"word": "失效", "pinyin": "shīxiào", "meaning": "mất hiệu lực, hư hỏng"}, {"word": "分析", "pinyin": "fēnxī", "meaning": "phân tích"}]
        },
        {
            "id": "abbr_013",
            "lesson": "93 Thuật ngữ viết tắt xưởng",
            "category": "abbreviations",
            "role": "Thuật ngữ xưởng",
            "hanzi": "UPH - 每小时产出单位数量",
            "pinyin": "Měi xiǎoshí chǎnchū dānwèi shùliàng",
            "vietnamese": "UPH - Số lượng đơn vị sản phẩm làm ra trong mỗi giờ",
            "context": "Chỉ số năng suất dây chuyền",
            "situation": "Đo lường tốc độ chuyền UPH",
            "badge": "UPH",
            "keywords": [{"word": "产出", "pinyin": "chǎnchū", "meaning": "đầu ra, sản lượng"}, {"word": "单位", "pinyin": "dānwèi", "meaning": "đơn vị"}]
        },
        {
            "id": "abbr_014",
            "lesson": "93 Thuật ngữ viết tắt xưởng",
            "category": "abbreviations",
            "role": "Thuật ngữ xưởng",
            "hanzi": "SMD - 表面贴装器件",
            "pinyin": "Biǎomiàn tiēzhuāng qìjiàn",
            "vietnamese": "SMD - Linh kiện dán bề mặt điện tử",
            "context": "Linh kiện điện tử SMT",
            "situation": "Tên gọi linh kiện dán",
            "badge": "SMD",
            "keywords": [{"word": "贴装", "pinyin": "tiēzhuāng", "meaning": "gắn dán linh kiện"}, {"word": "器件", "pinyin": "qìjiàn", "meaning": "linh kiện thiết bị"}]
        },
        {
            "id": "abbr_015",
            "lesson": "93 Thuật ngữ viết tắt xưởng",
            "category": "abbreviations",
            "role": "Thuật ngữ xưởng",
            "hanzi": "PCB - 印制电路板",
            "pinyin": "Yìnzhì diànlù bǎn",
            "vietnamese": "PCB - Bo mạch in điện tử",
            "context": "Bản mạch điện tử",
            "situation": "Bo mạch trần chưa cắm linh kiện",
            "badge": "PCB",
            "keywords": [{"word": "电路板", "pinyin": "diànlù bǎn", "meaning": "bản mạch điện"}, {"word": "印制", "pinyin": "yìnzhì", "meaning": "in ấn, khắc mạch"}]
        },

        # --- CHỨC VỤ & PHÒNG BAN (departments) ---
        {
            "id": "dept_016",
            "lesson": "Chức vụ & Các phòng ban",
            "category": "departments",
            "role": "Phòng ban",
            "hanzi": "关务部 - Quản vụ (Phòng Xuất Nhập Khẩu)",
            "pinyin": "Guānwù bù",
            "vietnamese": "Phòng Xuất nhập khẩu (Khai báo Hải quan)",
            "context": "Thủ tục hải quan thông quan hàng hóa",
            "situation": "Liên hệ làm thủ tục hải quan xuất nhập",
            "badge": "Hải quan",
            "keywords": [{"word": "关务", "pinyin": "guānwù", "meaning": "nghiệp vụ hải quan"}, {"word": "部", "pinyin": "bù", "meaning": "phòng ban"}]
        },
        {
            "id": "dept_017",
            "lesson": "Chức vụ & Các phòng ban",
            "category": "departments",
            "role": "Phòng ban",
            "hanzi": "财务部 - Tài vụ (Phòng Kế toán)",
            "pinyin": "Cáiwù bù",
            "vietnamese": "Phòng Kế toán - Tài chính",
            "context": "Thu chi, tính lương và hóa đơn",
            "situation": "Đến kế toán nộp chứng từ thanh toán",
            "badge": "Kế toán",
            "keywords": [{"word": "财务", "pinyin": "cáiwù", "meaning": "tài chính, kế toán"}]
        },
        {
            "id": "dept_018",
            "lesson": "Chức vụ & Các phòng ban",
            "category": "departments",
            "role": "Chức vụ",
            "hanzi": "厂长 - Xưởng trưởng (Giám đốc nhà máy)",
            "pinyin": "Chǎngzhǎng",
            "vietnamese": "Giám đốc nhà máy (Xưởng trưởng)",
            "context": "Người đứng đầu toàn bộ nhà xưởng",
            "situation": "Chào hỏi và báo cáo cấp cao nhất",
            "badge": "Giám đốc",
            "keywords": [{"word": "厂长", "pinyin": "chǎngzhǎng", "meaning": "giám đốc nhà máy"}]
        },
        {
            "id": "dept_019",
            "lesson": "Chức vụ & Các phòng ban",
            "category": "departments",
            "role": "Chức vụ",
            "hanzi": "保安 - Bảo an (Nhân viên bảo vệ)",
            "pinyin": "Bǎo'ān",
            "vietnamese": "Nhân viên bảo vệ",
            "context": "An ninh cổng ra vào xưởng",
            "situation": "Trình thẻ nhân viên ở cổng xưởng",
            "badge": "Bảo vệ",
            "keywords": [{"word": "保安", "pinyin": "bǎo'ān", "meaning": "bảo vệ, an ninh"}]
        },
        {
            "id": "dept_020",
            "lesson": "Chức vụ & Các phòng ban",
            "category": "departments",
            "role": "Chức vụ",
            "hanzi": "保洁员 - Nhân viên tạp vụ vệ sinh",
            "pinyin": "Bǎojiéyuán",
            "vietnamese": "Nhân viên tạp vụ vệ sinh",
            "context": "Vệ sinh khuôn viên nhà máy",
            "situation": "Dọn dẹp hành lang và nhà ăn",
            "badge": "Tạp vụ",
            "keywords": [{"word": "保洁员", "pinyin": "bǎojiéyuán", "meaning": "lao công, nhân viên vệ sinh"}]
        }
    ]

    # Kiểm tra trùng id
    existing_ids = set(i["id"] for i in existing_items)
    added_count = 0
    for item in new_items:
        if item["id"] not in existing_ids:
            existing_items.append(item)
            existing_ids.add(item["id"])
            added_count += 1

    existing_data["items"] = existing_items
    existing_data["categories"] = categories
    existing_data["metadata"]["totalItems"] = len(existing_items)

    # Ghi lại sentences.json
    with open(SENTENCES_JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(existing_data, f, ensure_ascii=False, indent=2)

    # Ghi lại factory_data.js
    js_content = f"// Tiếng Trung Công Xưởng Thông Minh - Tự động tạo bởi scripts/expand_factory_database.py\nwindow.FACTORY_DATA = {json.dumps(existing_data, ensure_ascii=False, indent=2)};\n"
    with open(FACTORY_DATA_JS_PATH, "w", encoding="utf-8") as f:
        f.write(js_content)

    print(f"Đã thêm mới thành công {added_count} mục!")
    print(f"Tổng số mục hiện có trong cơ sở dữ liệu: {len(existing_items)}")

if __name__ == "__main__":
    build_full_expanded_data()
