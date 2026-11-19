# -*- coding: utf-8 -*-
"""
Bổ sung đợt 2: Dụng cụ cầm tay xưởng, khuôn mẫu CNC, đóng gói bao bì,
đời sống công nhân xưởng, nâng tổng số lên 250+ mục phong phú toàn diện.
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SENTENCES_JSON_PATH = os.path.join(BASE_DIR, "web", "data", "sentences.json")
FACTORY_DATA_JS_PATH = os.path.join(BASE_DIR, "web", "data", "factory_data.js")

def expand_part2():
    with open(SENTENCES_JSON_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    existing_items = data.get("items", [])
    categories = data.get("categories", [])

    # Thêm danh mục mới: Dụng cụ, Thiết bị & Khuôn mẫu (tools_molds)
    has_tools_cat = any(c["id"] == "tools_molds" for c in categories)
    if not has_tools_cat:
        categories.append({
            "id": "tools_molds",
            "name": "Dụng cụ, Thiết bị & Khuôn mẫu",
            "icon": "wrench",
            "badgeColor": "bg-amber-500/20 text-amber-300 border-amber-500/30"
        })

    more_items = [
        # --- DỤNG CỤ, THIẾT BỊ & KHUÔN MẪU (tools_molds) ---
        {
            "id": "tool_001",
            "lesson": "Dụng cụ cầm tay & Thiết bị",
            "category": "tools_molds",
            "role": "Thợ máy",
            "hanzi": "活动扳手 - Cờ lê điều chỉnh (Mỏ lết)",
            "pinyin": "Huódòng bānshou",
            "vietnamese": "Mỏ lết (cờ lê đa năng)",
            "context": "Vặn bu lông đai ốc các cỡ",
            "situation": "Mượn mỏ lết để siết chặt ốc",
            "badge": "Dụng cụ",
            "keywords": [{"word": "活动扳手", "pinyin": "huódòng bānshou", "meaning": "mỏ lết"}]
        },
        {
            "id": "tool_002",
            "lesson": "Dụng cụ cầm tay & Thiết bị",
            "category": "tools_molds",
            "role": "Thợ điện",
            "hanzi": "万用表 - Đồng hồ vạn năng",
            "pinyin": "Wànyòngbiǎo",
            "vietnamese": "Đồng hồ vạn năng đo điện áp và dòng điện",
            "context": "Đo điện áp, dòng điện, điện trở",
            "situation": "Kiểm tra điện áp nguồn có bị sụt áp",
            "badge": "Đo điện",
            "keywords": [{"word": "万用表", "pinyin": "wànyòngbiǎo", "meaning": "đồng hồ vạn năng"}]
        },
        {
            "id": "tool_003",
            "lesson": "Dụng cụ cầm tay & Thiết bị",
            "category": "tools_molds",
            "role": "Kỹ thuật",
            "hanzi": "电烙铁 - Mỏ hàn thiếc",
            "pinyin": "Diànlàotie",
            "vietnamese": "Mỏ hàn thiếc điện tử",
            "context": "Hàn mạch và sửa linh kiện điện tử",
            "situation": "Dùng mỏ hàn sửa chân linh kiện hỏng",
            "badge": "Hàn",
            "keywords": [{"word": "电烙铁", "pinyin": "diànlàotie", "meaning": "mỏ hàn thiếc"}]
        },
        {
            "id": "tool_004",
            "lesson": "Dụng cụ cầm tay & Thiết bị",
            "category": "tools_molds",
            "role": "Thợ cơ khí",
            "hanzi": "游标卡尺 - Thước kẹp cơ khí (Thước cặp)",
            "pinyin": "Yóubiāo kǎchǐ",
            "vietnamese": "Thước cặp cơ khí đo độ dày và đường kính",
            "context": "Đo kích thước chính xác 0.02mm",
            "situation": "Đo đường kính ngoài của trục kim loại",
            "badge": "Thước đo",
            "keywords": [{"word": "游标卡尺", "pinyin": "yóubiāo kǎchǐ", "meaning": "thước cặp"}]
        },
        {
            "id": "tool_005",
            "lesson": "Dụng cụ cầm tay & Thiết bị",
            "category": "tools_molds",
            "role": "Thợ điện",
            "hanzi": "压线钳 - Kìm bấm cốt dây điện",
            "pinyin": "Yāxiànqián",
            "vietnamese": "Kìm bấm đầu cốt dây điện",
            "context": "Đấu nối tủ điện công nghiệp",
            "situation": "Bấm đầu cos trước khi siết vào cầu đấu",
            "badge": "Dụng cụ",
            "keywords": [{"word": "压线钳", "pinyin": "yāxiànqián", "meaning": "kìm bấm cos"}]
        },
        {
            "id": "tool_006",
            "lesson": "Dụng cụ cầm tay & Thiết bị",
            "category": "tools_molds",
            "role": "Thợ máy",
            "hanzi": "内六角扳手 - Bộ lục giác chìm",
            "pinyin": "Nèiliùjiǎo bānshou",
            "vietnamese": "Bộ cờ lê lục giác chìm",
            "context": "Tháo mở ốc lục giác",
            "situation": "Vặn mở nắp bảo vệ máy móc",
            "badge": "Lục giác",
            "keywords": [{"word": "内六角", "pinyin": "nèiliùjiǎo", "meaning": "lục giác chìm"}]
        },
        {
            "id": "tool_007",
            "lesson": "Dụng cụ cầm tay & Thiết bị",
            "category": "tools_molds",
            "role": "Thợ khuôn",
            "hanzi": "注塑模具 - Khuôn ép nhựa",
            "pinyin": "Zhùsù mújù",
            "vietnamese": "Khuôn đúc ép nhựa",
            "context": "Phân xưởng đúc nhựa",
            "situation": "Lắp đặt khuôn ép vỏ linh kiện",
            "badge": "Khuôn mẫu",
            "keywords": [{"word": "注塑", "pinyin": "zhùsù", "meaning": "ép nhựa"}, {"word": "模具", "pinyin": "mújù", "meaning": "khuôn mẫu"}]
        },
        {
            "id": "tool_008",
            "lesson": "Dụng cụ cầm tay & Thiết bị",
            "category": "tools_molds",
            "role": "Thợ khuôn",
            "hanzi": "冲压模具 - Khuôn dập kim loại",
            "pinyin": "Chōngyā mújù",
            "vietnamese": "Khuôn dập đột kim loại",
            "context": "Phân xưởng cơ khí dập",
            "situation": "Căn chỉnh khe hở chày cối khuôn dập",
            "badge": "Khuôn mẫu",
            "keywords": [{"word": "冲压", "pinyin": "chōngyā", "meaning": "dập kim loại"}]
        },
        {
            "id": "tool_009",
            "lesson": "Dụng cụ cầm tay & Thiết bị",
            "category": "tools_molds",
            "role": "Thợ CNC",
            "hanzi": "数控铣床 - Máy phay CNC",
            "pinyin": "Shùkòng xǐchuáng",
            "vietnamese": "Máy phay điều khiển số CNC",
            "context": "Gia công chính xác chi tiết máy",
            "situation": "Nhập mã lệnh G-code vào máy phay",
            "badge": "CNC",
            "keywords": [{"word": "数控", "pinyin": "shùkòng", "meaning": "điều khiển số (CNC)"}, {"word": "铣床", "pinyin": "xǐchuáng", "meaning": "máy phay"}]
        },
        {
            "id": "tool_010",
            "lesson": "Dụng cụ cầm tay & Thiết bị",
            "category": "tools_molds",
            "role": "Thợ hàn",
            "hanzi": "热风枪 - Máy thổi nhiệt (Khò nhiệt)",
            "pinyin": "Rèfēngqiāng",
            "vietnamese": "Máy khò nhiệt sửa bo mạch",
            "context": "Khò nhiệt tháo chip và co màng nhiệt",
            "situation": "Gia nhiệt tháo linh kiện dán",
            "badge": "Dụng cụ",
            "keywords": [{"word": "热风枪", "pinyin": "rèfēngqiāng", "meaning": "máy khò nhiệt"}]
        },

        # --- ĐÓNG GÓI, IN ẤN & TEM NHÃN (smt_prod / warehouse) ---
        {
            "id": "pack_001",
            "lesson": "Đóng gói & Tem nhãn",
            "category": "warehouse",
            "role": "Công nhân đóng gói",
            "hanzi": "每个外箱都要贴上合格证和条形码标签。",
            "pinyin": "Měi gè wàixiāng dōu yào tiē shàng hégézhèng hé tiáoxíngmǎ biāoqiān.",
            "vietnamese": "Mỗi thùng carton bên ngoài đều phải dán tem chứng nhận đạt chuẩn và nhãn mã vạch.",
            "context": "Dán tem thùng hàng",
            "situation": "Chuẩn bị bao bì đóng kiện xuất xưởng",
            "badge": "Bao bì",
            "keywords": [{"word": "外箱", "pinyin": "wàixiāng", "meaning": "thùng carton ngoài"}, {"word": "条形码", "pinyin": "tiáoxíngmǎ", "meaning": "mã vạch"}]
        },
        {
            "id": "pack_002",
            "lesson": "Đóng gói & Tem nhãn",
            "category": "warehouse",
            "role": "Công nhân đóng gói",
            "hanzi": "胶带封箱必须平整，不能起皱或者漏封。",
            "pinyin": "Jiāodài fēngxiāng bìxū píngzhěng, bùnéng qǐzhòu huòzhě lòufēng.",
            "vietnamese": "Băng dính dán thùng phải phẳng phiu, không được nhăn nhúm hoặc dán sót.",
            "context": "Quy cách đóng gói",
            "situation": "Niêm phong thùng carton bằng băng dính",
            "badge": "Đóng gói",
            "keywords": [{"word": "胶带", "pinyin": "jiāodài", "meaning": "băng dính"}, {"word": "封箱", "pinyin": "fēngxiāng", "meaning": "dán kín thùng hàng"}]
        },
        {
            "id": "pack_003",
            "lesson": "Đóng gói & Tem nhãn",
            "category": "warehouse",
            "role": "Nhân viên kho",
            "hanzi": "托盘上的货物缠好拉伸膜，防止运输倾倒。",
            "pinyin": "Tuōpán shàng de huòwù chánhǎo lāshēnmó, fángzhǐ yùnshū qīngdǎo.",
            "vietnamese": "Hàng hóa trên pallet phải quấn màng co thật kỹ để chống đổ ngã khi vận chuyển.",
            "context": "Quấn màng bọc hàng",
            "situation": "Cố định kiện hàng trên pallet gỗ/nhựa",
            "badge": "Pallet",
            "keywords": [{"word": "托盘", "pinyin": "tuōpán", "meaning": "pallet hàng"}, {"word": "拉伸膜", "pinyin": "lāshēnmó", "meaning": "màng co bọc hàng"}]
        },
        {
            "id": "pack_004",
            "lesson": "Đóng gói & Tem nhãn",
            "category": "warehouse",
            "role": "KCS kiểm tra",
            "hanzi": "扫描枪扫不出二维码，重新打印一张贴纸。",
            "pinyin": "Sǎomiáoqiāng sǎo bù chū èrwèimǎ, chóngxīn dǎyìn yì zhāng tiēzhǐ.",
            "vietnamese": "Máy quét mã không quét được mã QR, hãy in lại một tờ tem dán khác.",
            "context": "Quét mã vạch xuất nhập",
            "situation": "Mã QR bị mờ xước không đọc được",
            "badge": "Mã vạch",
            "keywords": [{"word": "扫描枪", "pinyin": "sǎomiáoqiāng", "meaning": "máy bắn mã vạch"}, {"word": "二维码", "pinyin": "èrwèimǎ", "meaning": "mã phản hồi nhanh (QR code)"}]
        },
        {
            "id": "pack_005",
            "lesson": "Đóng gói & Tem nhãn",
            "category": "warehouse",
            "role": "Nhân viên kho",
            "hanzi": "防静电袋里必须放一包干燥剂。",
            "pinyin": "Fáng jìngdiàn dài lǐ bìxū fàng yì bāo gānzàojì.",
            "vietnamese": "Bên trong túi chống tĩnh điện bắt buộc phải đặt một gói hạt hút ẩm.",
            "context": "Bảo quản linh kiện điện tử",
            "situation": "Chống ẩm cho linh kiện IC",
            "badge": "Chống ẩm",
            "keywords": [{"word": "防静电袋", "pinyin": "fáng jìngdiàn dài", "meaning": "túi chống tĩnh điện"}, {"word": "干燥剂", "pinyin": "gānzàojì", "meaning": "gói hút ẩm"}]
        },

        # --- GIAO TIẾP ĐỜI SỐNG, NHÀ ĂN & XE ĐƯA ĐÓN (salary_hr) ---
        {
            "id": "life_001",
            "lesson": "Đời sống & Sinh hoạt xưởng",
            "category": "salary_hr",
            "role": "Công nhân",
            "hanzi": "几点开饭？今天的伙食怎么样？",
            "pinyin": "Jǐ diǎn kāifàn? Jīntiān de huǒshí zěnmeyàng?",
            "vietnamese": "Mấy giờ ăn cơm? Bữa ăn hôm nay thế nào?",
            "context": "Nhà ăn công ty",
            "situation": "Giờ nghỉ trưa tại căng tin nhà máy",
            "badge": "Nhà ăn",
            "keywords": [{"word": "开饭", "pinyin": "kāifàn", "meaning": "bắt đầu bữa ăn"}, {"word": "伙食", "pinyin": "huǒshí", "meaning": "chế độ ăn uống, bữa cơm"}]
        },
        {
            "id": "life_002",
            "lesson": "Đời sống & Sinh hoạt xưởng",
            "category": "salary_hr",
            "role": "Công nhân",
            "hanzi": "班车几点从宿舍出发去工厂？",
            "pinyin": "Bānchē jǐ diǎn cóng sùshè chūfā qù gōngchǎng?",
            "vietnamese": "Xe đưa đón mấy giờ xuất phát từ ký túc xá đến nhà máy?",
            "context": "Xe đưa đón cán bộ công nhân viên",
            "situation": "Hỏi lịch trình tuyến xe bus xưởng",
            "badge": "Xe đưa đón",
            "keywords": [{"word": "班车", "pinyin": "bānchē", "meaning": "xe buýt đưa đón công nhân"}, {"word": "出发", "pinyin": "chūfā", "meaning": "xuất phát, khởi hành"}]
        },
        {
            "id": "life_003",
            "lesson": "Đời sống & Sinh hoạt xưởng",
            "category": "salary_hr",
            "role": "Công nhân",
            "hanzi": "宿舍的空调坏了，请安排师傅来修理。",
            "pinyin": "Sùshè de kōngtiáo huài le, qǐng ānpái shīfu lái xiūlǐ.",
            "vietnamese": "Điều hòa ở ký túc xá bị hỏng rồi, xin hãy sắp xếp thợ đến sửa chữa giúp.",
            "context": "Báo hỏng cơ sở vật chất ký túc xá",
            "situation": "Điều hòa không mát tại phòng trọ công ty",
            "badge": "Ký túc xá",
            "keywords": [{"word": "空调", "pinyin": "kōngtiáo", "meaning": "máy điều hòa"}, {"word": "师傅", "pinyin": "shīfu", "meaning": "bác thợ, thầy thợ"}]
        },
        {
            "id": "life_004",
            "lesson": "Đời sống & Sinh hoạt xưởng",
            "category": "salary_hr",
            "role": "Công nhân",
            "hanzi": "我的厂服太小了，想换一套大号的。",
            "pinyin": "Wǒ de chǎngfú tài xiǎo le, xiǎng huàn yí tào dàhào de.",
            "vietnamese": "Đồng phục xưởng của tôi nhỏ quá, tôi muốn đổi sang một bộ cỡ lớn hơn.",
            "context": "Đổi đồng phục xưởng",
            "situation": "Xin đổi kích cỡ áo bảo hộ lao động",
            "badge": "Đồng phục",
            "keywords": [{"word": "厂服", "pinyin": "chǎngfú", "meaning": "đồng phục xưởng"}, {"word": "大号", "pinyin": "dàhào", "meaning": "cỡ lớn (size L/XL)"}]
        },
        {
            "id": "life_005",
            "lesson": "Đời sống & Sinh hoạt xưởng",
            "category": "salary_hr",
            "role": "Công nhân",
            "hanzi": "饮水机没水了，换一桶纯净水。",
            "pinyin": "Yǐnshuǐjī méi shuǐ le, huàn yì tǒng chúnjìngshuǐ.",
            "vietnamese": "Cây nước uống hết nước rồi, thay một bình nước tinh khiết mới đi.",
            "context": "Khu vực nghỉ giải lao",
            "situation": "Đổi bình nước uống cho phân xưởng",
            "badge": "Nước uống",
            "keywords": [{"word": "饮水机", "pinyin": "yǐnshuǐjī", "meaning": "cây nước nóng lạnh"}, {"word": "纯净水", "pinyin": "chúnjìngshuǐ", "meaning": "nước tinh khiết"}]
        },

        # --- BỔ SUNG KHẨU LỆNH VÀ TỪ CỐT LÕI (vocab_core & commands) ---
        {
            "id": "core_031",
            "lesson": "682 Từ ghép công xưởng",
            "category": "vocab_core",
            "role": "Từ vựng cốt lõi",
            "hanzi": "交接班 - Bàn giao ca trực",
            "pinyin": "Jiāojiē bān",
            "vietnamese": "Bàn giao ca làm việc (giao ca)",
            "context": "Thời điểm giao nhận giữa ca ngày và ca đêm",
            "situation": "Ghi chép sổ bàn giao ca",
            "badge": "Ca kíp",
            "keywords": [{"word": "交接", "pinyin": "jiāojiē", "meaning": "bàn giao tiếp nhận"}]
        },
        {
            "id": "core_032",
            "lesson": "682 Từ ghép công xưởng",
            "category": "vocab_core",
            "role": "Từ vựng cốt lõi",
            "hanzi": "瓶颈工序 - Công đoạn thắt nút cổ chai",
            "pinyin": "Píngjǐng gōngxù",
            "vietnamese": "Công đoạn điểm nghẽn, thắt nút cổ chai làm chậm dây chuyền",
            "context": "Cải tiến cân bằng chuyền",
            "situation": "Tìm công đoạn làm chậm tiến độ toàn line",
            "badge": "Cải tiến",
            "keywords": [{"word": "瓶颈", "pinyin": "píngjǐng", "meaning": "cổ chai, điểm nghẽn"}, {"word": "工序", "pinyin": "gōngxù", "meaning": "công đoạn sản xuất"}]
        },
        {
            "id": "core_033",
            "lesson": "682 Từ ghép công xưởng",
            "category": "vocab_core",
            "role": "Từ vựng cốt lõi",
            "hanzi": "防呆设计 - Thiết kế chống nhầm lẫn (Poka-Yoke)",
            "pinyin": "Fángdāi shèjì",
            "vietnamese": "Thiết kế phòng ngừa sai sót, chống lắp ngược (Poka-Yoke)",
            "context": "Thiết kế gá đặt sản phẩm",
            "situation": "Ngăn chặn công nhân lắp ngược linh kiện",
            "badge": "Kỹ thuật",
            "keywords": [{"word": "防呆", "pinyin": "fángdāi", "meaning": "chống nhầm lẫn ngớ ngẩn (Poka-Yoke)"}]
        },
        {
            "id": "core_034",
            "lesson": "682 Từ ghép công xưởng",
            "category": "vocab_core",
            "role": "Từ vựng cốt lõi",
            "hanzi": "治具夹具 - Gá đặt đồ gá gia công",
            "pinyin": "Zhìjù jiājù",
            "vietnamese": "Đồ gá, gá đặt kẹp giữ phôi sản phẩm (Jig & Fixture)",
            "context": "Gá kẹp sản phẩm trên dây chuyền",
            "situation": "Đổi đồ gá để sản xuất mã hàng mới",
            "badge": "Đồ gá",
            "keywords": [{"word": "治具", "pinyin": "zhìjù", "meaning": "đồ gá (jig)"}, {"word": "夹具", "pinyin": "jiājù", "meaning": "kẹp giữ (fixture)"}]
        },
        {
            "id": "core_035",
            "lesson": "682 Từ ghép công xưởng",
            "category": "vocab_core",
            "role": "Từ vựng cốt lõi",
            "hanzi": "看板管理 - Quản lý bảng tin trực quan (Kanban)",
            "pinyin": "Kànbǎn guǎnlǐ",
            "vietnamese": "Quản lý bằng thẻ thị giác trực quan (Kanban)",
            "context": "Phương thức quản lý sản xuất tinh gọn Lean",
            "situation": "Cập nhật tiến độ sản xuất lên bảng Kanban",
            "badge": "Kanban",
            "keywords": [{"word": "看板", "pinyin": "kànbǎn", "meaning": "bảng thông tin, thẻ trực quan"}]
        },
        {
            "id": "core_036",
            "lesson": "682 Từ ghép công xưởng",
            "category": "vocab_core",
            "role": "Từ vựng cốt lõi",
            "hanzi": "周转箱 - Thùng chứa luân chuyển hàng",
            "pinyin": "Zhōuzhuǎnxiāng",
            "vietnamese": "Thùng nhựa chuyên dụng luân chuyển linh kiện giữa các xưởng",
            "context": "Vận chuyển nội bộ nhà máy",
            "situation": "Xếp bo mạch vào thùng nhựa chuyên dụng",
            "badge": "Vận chuyển",
            "keywords": [{"word": "周转", "pinyin": "zhōuzhuǎn", "meaning": "luân chuyển, xoay vòng"}]
        },
        {
            "id": "core_037",
            "lesson": "682 Từ ghép công xưởng",
            "category": "vocab_core",
            "role": "Từ vựng cốt lõi",
            "hanzi": "流水线 - Dây chuyền sản xuất băng tải",
            "pinyin": "Liúshuǐxiàn",
            "vietnamese": "Dây chuyền sản xuất lắp ráp liên tục",
            "context": "Dây chuyền lắp ráp",
            "situation": "Ngồi thao tác dọc theo dây chuyền",
            "badge": "Dây chuyền",
            "keywords": [{"word": "流水线", "pinyin": "liúshuǐxiàn", "meaning": "dây chuyền băng tải"}]
        },
        {
            "id": "core_038",
            "lesson": "682 Từ ghép công xưởng",
            "category": "vocab_core",
            "role": "Từ vựng cốt lõi",
            "hanzi": "工位器具 - Dụng cụ khay kệ tại vị trí thao tác",
            "pinyin": "Gōngwèi qìjù",
            "vietnamese": "Khay hộp và dụng cụ định vị tại bàn làm việc",
            "context": "Sắp xếp 5S tại vị trí làm việc",
            "situation": "Định vị vị trí để tô vít và ốc vít",
            "badge": "Vị trí",
            "keywords": [{"word": "工位", "pinyin": "gōngwèi", "meaning": "vị trí làm việc (station)"}]
        },
        {
            "id": "core_039",
            "lesson": "682 Từ ghép công xưởng",
            "category": "vocab_core",
            "role": "Từ vựng cốt lõi",
            "hanzi": "静电手环 - Vòng tay khử tĩnh điện",
            "pinyin": "Jìngdiàn shǒuhuán",
            "vietnamese": "Vòng đeo cổ tay chống tĩnh điện (ESD wrist strap)",
            "context": "Bảo hộ chống tĩnh điện xưởng vi mạch",
            "situation": "Đeo vòng tay và cắm dây nối đất trước khi chạm linh kiện",
            "badge": "ESD",
            "keywords": [{"word": "静电", "pinyin": "jìngdiàn", "meaning": "tĩnh điện"}, {"word": "手环", "pinyin": "shǒuhuán", "meaning": "vòng đeo tay"}]
        },
        {
            "id": "core_040",
            "lesson": "682 Từ ghép công xưởng",
            "category": "vocab_core",
            "role": "Từ vựng cốt lõi",
            "hanzi": "接地线 - Dây nối đất tiếp địa",
            "pinyin": "Jiēdì xiàn",
            "vietnamese": "Dây tiếp địa triệt tiêu dòng rò và tĩnh điện",
            "context": "An toàn điện và chống sét",
            "situation": "Nối dây tiếp địa vào khung kim loại máy móc",
            "badge": "Tiếp địa",
            "keywords": [{"word": "接地", "pinyin": "jiēdì", "meaning": "nối đất, tiếp địa"}]
        }
    ]

    existing_ids = set(i["id"] for i in existing_items)
    added = 0
    for it in more_items:
        if it["id"] not in existing_ids:
            existing_items.append(it)
            existing_ids.add(it["id"])
            added += 1

    data["items"] = existing_items
    data["categories"] = categories
    data["metadata"]["totalItems"] = len(existing_items)

    with open(SENTENCES_JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    js_content = f"// Tiếng Trung Công Xưởng Thông Minh - Tự động cập nhật bởi scripts/expand_factory_database_part2.py\nwindow.FACTORY_DATA = {json.dumps(data, ensure_ascii=False, indent=2)};\n"
    with open(FACTORY_DATA_JS_PATH, "w", encoding="utf-8") as f:
        f.write(js_content)

    print(f"Đã bổ sung thành công thêm {added} mục!")
    print(f"TỔNG SỐ MỤC CHÍNH THỨC HIỆN TẠI: {len(existing_items)}")

if __name__ == "__main__":
    expand_part2()
