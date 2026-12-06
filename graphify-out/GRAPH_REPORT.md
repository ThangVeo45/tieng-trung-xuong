# Graph Report - hoctiengtrung  (2026-12-06)

## Corpus Check
- 20 files · ~181,006 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: .bat 3, (none) 2)

## Summary
- 109 nodes · 130 edges · 14 communities (8 shown, 6 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `466a8b1f`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- CẤU TRÚC 6 PHÂN HỆ THỰC CHIẾN (INDUSTRIAL DOMAINS)
- 402 CÂU TÌNH HUỐNG ĐỐI THOẠI CÔNG XƯỞNG THỰC CHIẾN (CHỌN LỌC TIÊU BIỂU)
- SỔ BỘ NHỚ CHỈ ĐẠO & GHI NHỚ LỖI CỦA GIÁM ĐỐC (EXECUTIVE DIRECTIVES & DEFECT MEMORY)
- QUY TẮC DỰ ÁN WEB HỌC TIẾNG TRUNG CÔNG XƯỞNG (HOCTIENGTRUNG)
- 04-abbreviations-93.md
- 🏭 WEB HỌC TIẾNG TRUNG CÔNG XƯỞNG (PWA)
- extract_pdf_curriculum.py
- json
- build_full_factory_dataset.py
- manifest.json
- run_pwa_server.py
- generate_pwa_icons.py
- sw.js

## God Nodes (most connected - your core abstractions)
1. `SỔ BỘ NHỚ CHỈ ĐẠO & GHI NHỚ LỖI CỦA BẠN (EXECUTIVE DIRECTIVES & DEFECT MEMORY)` - 12 edges
2. `CẤU TRÚC 6 PHÂN HỆ THỰC CHIẾN (INDUSTRIAL DOMAINS)` - 7 edges
3. `generate_sentences_json()` - 6 edges
4. `402 CÂU TÌNH HUỐNG ĐỐI THOẠI CÔNG XƯỞNG THỰC CHIẾN (CHỌN LỌC TIÊU BIỂU)` - 6 edges
5. `main()` - 5 edges
6. `sync_factory_data_js()` - 5 edges
7. `run_server()` - 4 edges
8. `🏭 WEB HỌC TIẾNG TRUNG CÔNG XƯỞNG (PWA)` - 4 edges
9. `extract_zh()` - 3 edges
10. `get_local_ip()` - 3 edges

## Surprising Connections (you probably didn't know these)
- `main()` --calls--> `json`  [EXTRACTED]
  scripts/import_hocba_data.py →   _Bridges community 7 → community 8_
- `export_all()` --calls--> `json`  [EXTRACTED]
  scripts/build_full_factory_dataset.py →   _Bridges community 9 → community 8_

## Import Cycles
- None detected.

## Communities (14 total, 6 thin omitted)

### Community 0 - "CẤU TRÚC 6 PHÂN HỆ THỰC CHIẾN (INDUSTRIAL DOMAINS)"
Cohesion: 0.22
Nodes (8): CẤU TRÚC 6 PHÂN HỆ THỰC CHIẾN (INDUSTRIAL DOMAINS), GIÁO TRÌNH TIẾNG TRUNG CÔNG XƯỞNG TOÀN DIỆN (46 BÀI CHUYÊN NGÀNH), PHÂN HỆ 1: GIAO TIẾP TỔNG HỢP & QUY TẮC NHÀ MÁY (GENERAL & HR), PHÂN HỆ 2: SẢN XUẤT TRỰC TIẾP & CÔNG NGHỆ CAO (PRODUCTION & SMT), PHÂN HỆ 3: QUẢN LÝ CHẤT LƯỢNG & ĐIỀU ĐỘ KẾ HOẠCH (QA/QC & PMC), PHÂN HỆ 4: KỸ THUẬT, CƠ KHÍ & BẢO TRÌ THIẾT BỊ (MAINTENANCE & ENGINEERING), PHÂN HỆ 5: HẬU CẦN, KHO VẬN, VĂN PHÒNG & AN TOÀN (SUPPLY CHAIN & EHS), PHÂN HỆ 6: QUẢN TRỊ NÂNG CAO, LEAN & KAIZEN (MANAGEMENT & LEAN MANUFACTURING)

### Community 1 - "402 CÂU TÌNH HUỐNG ĐỐI THOẠI CÔNG XƯỞNG THỰC CHIẾN (CHỌN LỌC TIÊU BIỂU)"
Cohesion: 0.29
Nodes (6): 1. KHẨU LỆNH CHỈ HUY & ĐIỀU ĐỘ CHUYỀN (LINE COMMANDS), 2. BÁO CÁO SỰ CỐ & BẢO TRÌ MÁY MÓC (EQUIPMENT & BREAKDOWN), 3. KIỂM SOÁT CHẤT LƯỢNG & XỬ LÝ HÀNG NG (QUALITY ASSURANCE / QC), 402 CÂU TÌNH HUỐNG ĐỐI THOẠI CÔNG XƯỞNG THỰC CHIẾN (CHỌN LỌC TIÊU BIỂU), 4. AN TOÀN LAO ĐỘNG & EHS (SAFETY FIRST), 5. KHO VẬN & NGUYÊN VẬT LIỆU (WAREHOUSE & SUPPLY)

### Community 2 - "SỔ BỘ NHỚ CHỈ ĐẠO & GHI NHỚ LỖI CỦA GIÁM ĐỐC (EXECUTIVE DIRECTIVES & DEFECT MEMORY)"
Cohesion: 0.15
Nodes (12): 10. TRÍCH XUẤT BỔ SUNG TRỌN BỘ CÂU & TỪ VỰNG TỪ TÀI LIỆU PDF (Q1 - Q4) LÊN WEB TOOL, 11. BỔ SUNG TỪ VỰNG, MẪU CÂU & HỘI THOẠI CÔNG XƯỞNG TỪ HỌC BÁ EDUCATION, 1. YÊU CẦU CỐT LÕI TỪ BẠN (DIRECTIVES MANDATE), 2. SỔ NHẬT KÝ LỖI & BIỆN PHÁP PHÒNG NGỪA (DEFECT LEDGER), 3. CHECKLIST KIỂM ĐỊNH TRƯỚC KHI BÀN GIAO (PRE-DELIVERY CHECKLIST), 4. NHẬT KÝ TIẾN ĐỘ XỬ LÝ TÀI LIỆU GỐC (TAILIEU/) & TEST RUN QUYỂN 1, 5. BÀN GIAO TÍNH NĂNG: CHẾ ĐỘ LUYỆN PHẢN XẠ VIỆT - TRUNG (EXP & COMBO), 6. TIẾP THU CHỈ ĐẠO CẤP CAO & NÂNG CẤP TOÀN DIỆN (LẦN 2) (+4 more)

### Community 3 - "QUY TẮC DỰ ÁN WEB HỌC TIẾNG TRUNG CÔNG XƯỞNG (HOCTIENGTRUNG)"
Cohesion: 0.50
Nodes (3): 1. NGUYÊN TẮC BẤT KHẢ XÂM PHẠM (RED LINES), 2. PHÂN VAI TRÁCH NHIỆM (RACI), QUY TẮC DỰ ÁN WEB HỌC TIẾNG TRUNG CÔNG XƯỞNG (HOCTIENGTRUNG)

### Community 6 - "🏭 WEB HỌC TIẾNG TRUNG CÔNG XƯỞNG (PWA)"
Cohesion: 0.40
Nodes (4): 🚀 CÁCH SỬ DỤNG NHANH CHO BẠN, 🎯 MỤC TIÊU DỰ ÁN, 📚 TÀI LIỆU & NGUỒN DỮ LIỆU, 🏭 WEB HỌC TIẾNG TRUNG CÔNG XƯỞNG (PWA)

### Community 7 - "extract_pdf_curriculum.py"
Cohesion: 0.18
Nodes (8): check_tailieu_inventory(), generate_sentences_json(), get_q1_extracted_curriculum(), sync_factory_data_js(), clean_pinyin(), extract_zh(), main(), resolve_dialogue_roles()

### Community 8 - "json"
Cohesion: 0.15
Nodes (5): expand_database(), get_new_curriculum_items(), build_full_expanded_data(), expand_part2(), expand_part3()

### Community 10 - "manifest.json"
Cohesion: 0.17
Nodes (11): background_color, description, display, icons, lang, name, orientation, scope (+3 more)

## Knowledge Gaps
- **6 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `generate_sentences_json()` connect `extract_pdf_curriculum.py` to `json`?**
  _High betweenness centrality (0.014) - this node is a cross-community bridge._
- **Why does `sync_factory_data_js()` connect `extract_pdf_curriculum.py` to `json`?**
  _High betweenness centrality (0.010) - this node is a cross-community bridge._