# Graph Report - hoctiengtrung  (2026-12-11)

## Corpus Check
- 22 files · ~184,446 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: .bat 3, (none) 2, .css 1)

## Summary
- 192 nodes · 316 edges · 19 communities (16 shown, 3 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 16 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `d5597b8d`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- CẤU TRÚC 6 PHÂN HỆ THỰC CHIẾN (INDUSTRIAL DOMAINS)
- 402 CÂU TÌNH HUỐNG ĐỐI THOẠI CÔNG XƯỞNG THỰC CHIẾN (CHỌN LỌC TIÊU BIỂU)
- SỔ BỘ NHỚ CHỈ ĐẠO & GHI NHỚ LỖI CỦA GIÁM ĐỐC (EXECUTIVE DIRECTIVES & DEFECT MEMORY)
- QUY TẮC DỰ ÁN WEB HỌC TIẾNG TRUNG CÔNG XƯỞNG (HOCTIENGTRUNG)
- 04-abbreviations-93.md
- 🏭 WEB HỌC TIẾNG TRUNG CÔNG XƯỞNG (PWA)
- json
- ĐẶC TẢ KIẾN TRÚC & THIẾT KẾ GIAO DIỆN V4 (UI/UX REDESIGN SPECIFICATION)
- startReflexSession
- manifest.json
- run_pwa_server.py
- bindEvents
- sw.js
- getFilteredItems
- getData
- renderCards
- toggleCardStatus
- isReflexMatch

## God Nodes (most connected - your core abstractions)
1. `bindEvents()` - 27 edges
2. `SỔ BỘ NHỚ CHỈ ĐẠO & GHI NHỚ LỖI CỦA BẠN (EXECUTIVE DIRECTIVES & DEFECT MEMORY)` - 13 edges
3. `renderCards()` - 10 edges
4. `startReflexSession()` - 10 edges
5. `icon()` - 9 edges
6. `checkReflexAnswer()` - 9 edges
7. `escapeHtml()` - 8 edges
8. `getFilteredItems()` - 8 edges
9. `startHandsFreeLoop()` - 8 edges
10. `getData()` - 7 edges

## Surprising Connections (you probably didn't know these)
- `5. TỐI ƯU HIỆU NĂNG DOM & TRẢI NGHIỆM DI ĐỘNG (IMPLEMENTATION NOTES CHO FRONTEND ENGINEER)` --references--> `renderCards()`  [INFERRED]
  knowledge/02-ui-redesign-spec.md → web/app.js
- `1.2. Hợp đồng Nạp Dữ liệu & Cấu trúc `window.FACTORY_DATA` (744 mục)` --references--> `startReflexSession()`  [INFERRED]
  knowledge/02-ui-redesign-spec.md → web/app.js
- `1.3. Danh sách Tính năng & Tương tác Bắt buộc Bảo toàn 100%` --references--> `unlockMobileTTS()`  [INFERRED]
  knowledge/02-ui-redesign-spec.md → web/app.js
- `1.3. Danh sách Tính năng & Tương tác Bắt buộc Bảo toàn 100%` --references--> `isReflexMatch()`  [INFERRED]
  knowledge/02-ui-redesign-spec.md → web/app.js

## Import Cycles
- None detected.

## Communities (19 total, 3 thin omitted)

### Community 0 - "CẤU TRÚC 6 PHÂN HỆ THỰC CHIẾN (INDUSTRIAL DOMAINS)"
Cohesion: 0.22
Nodes (8): CẤU TRÚC 6 PHÂN HỆ THỰC CHIẾN (INDUSTRIAL DOMAINS), GIÁO TRÌNH TIẾNG TRUNG CÔNG XƯỞNG TOÀN DIỆN (46 BÀI CHUYÊN NGÀNH), PHÂN HỆ 1: GIAO TIẾP TỔNG HỢP & QUY TẮC NHÀ MÁY (GENERAL & HR), PHÂN HỆ 2: SẢN XUẤT TRỰC TIẾP & CÔNG NGHỆ CAO (PRODUCTION & SMT), PHÂN HỆ 3: QUẢN LÝ CHẤT LƯỢNG & ĐIỀU ĐỘ KẾ HOẠCH (QA/QC & PMC), PHÂN HỆ 4: KỸ THUẬT, CƠ KHÍ & BẢO TRÌ THIẾT BỊ (MAINTENANCE & ENGINEERING), PHÂN HỆ 5: HẬU CẦN, KHO VẬN, VĂN PHÒNG & AN TOÀN (SUPPLY CHAIN & EHS), PHÂN HỆ 6: QUẢN TRỊ NÂNG CAO, LEAN & KAIZEN (MANAGEMENT & LEAN MANUFACTURING)

### Community 1 - "402 CÂU TÌNH HUỐNG ĐỐI THOẠI CÔNG XƯỞNG THỰC CHIẾN (CHỌN LỌC TIÊU BIỂU)"
Cohesion: 0.29
Nodes (6): 1. KHẨU LỆNH CHỈ HUY & ĐIỀU ĐỘ CHUYỀN (LINE COMMANDS), 2. BÁO CÁO SỰ CỐ & BẢO TRÌ MÁY MÓC (EQUIPMENT & BREAKDOWN), 3. KIỂM SOÁT CHẤT LƯỢNG & XỬ LÝ HÀNG NG (QUALITY ASSURANCE / QC), 402 CÂU TÌNH HUỐNG ĐỐI THOẠI CÔNG XƯỞNG THỰC CHIẾN (CHỌN LỌC TIÊU BIỂU), 4. AN TOÀN LAO ĐỘNG & EHS (SAFETY FIRST), 5. KHO VẬN & NGUYÊN VẬT LIỆU (WAREHOUSE & SUPPLY)

### Community 2 - "SỔ BỘ NHỚ CHỈ ĐẠO & GHI NHỚ LỖI CỦA GIÁM ĐỐC (EXECUTIVE DIRECTIVES & DEFECT MEMORY)"
Cohesion: 0.14
Nodes (13): 10. TRÍCH XUẤT BỔ SUNG TRỌN BỘ CÂU & TỪ VỰNG TỪ TÀI LIỆU PDF (Q1 - Q4) LÊN WEB TOOL, 11. BỔ SUNG TỪ VỰNG, MẪU CÂU & HỘI THOẠI CÔNG XƯỞNG TỪ HỌC BÁ EDUCATION, 12. THIẾT KẾ LẠI GIAO DIỆN V4 (QUIET INDUSTRIAL PRECISION — TỐI GIẢN, OFFLINE-FIRST), 1. YÊU CẦU CỐT LÕI TỪ BẠN (DIRECTIVES MANDATE), 2. SỔ NHẬT KÝ LỖI & BIỆN PHÁP PHÒNG NGỪA (DEFECT LEDGER), 3. CHECKLIST KIỂM ĐỊNH TRƯỚC KHI BÀN GIAO (PRE-DELIVERY CHECKLIST), 4. NHẬT KÝ TIẾN ĐỘ XỬ LÝ TÀI LIỆU GỐC (TAILIEU/) & TEST RUN QUYỂN 1, 5. BÀN GIAO TÍNH NĂNG: CHẾ ĐỘ LUYỆN PHẢN XẠ VIỆT - TRUNG (EXP & COMBO) (+5 more)

### Community 3 - "QUY TẮC DỰ ÁN WEB HỌC TIẾNG TRUNG CÔNG XƯỞNG (HOCTIENGTRUNG)"
Cohesion: 0.50
Nodes (3): 1. NGUYÊN TẮC BẤT KHẢ XÂM PHẠM (RED LINES), 2. PHÂN VAI TRÁCH NHIỆM (RACI), QUY TẮC DỰ ÁN WEB HỌC TIẾNG TRUNG CÔNG XƯỞNG (HOCTIENGTRUNG)

### Community 6 - "🏭 WEB HỌC TIẾNG TRUNG CÔNG XƯỞNG (PWA)"
Cohesion: 0.40
Nodes (4): 🚀 CÁCH SỬ DỤNG NHANH CHO BẠN, 🎯 MỤC TIÊU DỰ ÁN, 📚 TÀI LIỆU & NGUỒN DỮ LIỆU, 🏭 WEB HỌC TIẾNG TRUNG CÔNG XƯỞNG (PWA)

### Community 7 - "json"
Cohesion: 0.08
Nodes (15): expand_database(), get_new_curriculum_items(), build_dataset(), export_all(), build_full_expanded_data(), expand_part2(), expand_part3(), check_tailieu_inventory() (+7 more)

### Community 8 - "ĐẶC TẢ KIẾN TRÚC & THIẾT KẾ GIAO DIỆN V4 (UI/UX REDESIGN SPECIFICATION)"
Cohesion: 0.11
Nodes (18): 2.1. Lý do loại bỏ CDN runtime, 2.2. Cấu trúc thư mục `web/` chuẩn V4, 2.3. Chiến lược Font chữ Không Chặn Render (Offline-Safe Typography), 2.4. Bộ Icon SVG Inline Tối Giản trong `app.js`, 2.5. Cập nhật `web/sw.js` lên `tieng-trung-xuong-v4`, 2. KIẾN TRÚC FILE TĨNH SẠCH 100% OFFLINE (ZERO CDN BLOAT), 3.1. Giải phẫu lỗi thị giác cũ & Giải pháp "Zero Nested Boxes", 3.2. Bảng màu Dark Mode Chiều sâu (`web/styles.css` `:root`) (+10 more)

### Community 9 - "startReflexSession"
Cohesion: 0.28
Nodes (9): checkReflexAnswer(), loadReflexExp(), loadReflexQuestion(), nextReflexQuestion(), populateReflexVoices(), saveReflexExp(), startReflexSession(), updateReflexComboUI() (+1 more)

### Community 10 - "manifest.json"
Cohesion: 0.17
Nodes (11): background_color, description, display, icons, lang, name, orientation, scope (+3 more)

### Community 11 - "run_pwa_server.py"
Cohesion: 0.20
Nodes (4): create_factory_icon(), main(), get_local_ip(), run_server()

### Community 12 - "bindEvents"
Cohesion: 0.24
Nodes (10): bindEvents(), closeAllKeywordDefs(), closeCategoryBottomSheet(), closePwaModal(), retryReflexQuestion(), selectCategory(), setHandsFreeRepeat(), toggleHandsFreeBilingual() (+2 more)

### Community 14 - "getFilteredItems"
Cohesion: 0.24
Nodes (16): getChineseVoice(), getFilteredItems(), handsFreeTogglePlay(), installPWA(), normalizeSearchText(), openPwaModal(), playCardAudio(), playReflexAudio() (+8 more)

### Community 15 - "getData"
Cohesion: 0.47
Nodes (6): getCategoryDisplayName(), getData(), openCategoryBottomSheet(), renderCategoryBottomSheet(), renderCategoryTabs(), updateCategoryBadgeAndDot()

### Community 16 - "renderCards"
Cohesion: 0.36
Nodes (8): escapeHtml(), escapeRegExp(), handleReflexHint(), hydrateStaticElements(), icon(), renderCards(), renderHanziWithKeywords(), toggleActiveRecall()

### Community 17 - "toggleCardStatus"
Cohesion: 0.50
Nodes (4): saveProgress(), syncGridVisibility(), toggleCardStatus(), toggleReflexMode()

### Community 18 - "isReflexMatch"
Cohesion: 0.25
Nodes (8): 1.1. Hợp đồng `localStorage` (Cấm đổi tên Key hoặc cấu trúc Value), 1.2. Hợp đồng Nạp Dữ liệu & Cấu trúc `window.FACTORY_DATA` (744 mục), 1.3. Danh sách Tính năng & Tương tác Bắt buộc Bảo toàn 100%, 1. HỢP ĐỒNG KỸ THUẬT BẤT BIẾN (100% BACKWARD COMPATIBILITY CONTRACT), cleanHanziText(), isReflexMatch(), stripPinyinTones(), unlockMobileTTS()

## Knowledge Gaps
- **3 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ĐẶC TẢ KIẾN TRÚC & THIẾT KẾ GIAO DIỆN V4 (UI/UX REDESIGN SPECIFICATION)` connect `ĐẶC TẢ KIẾN TRÚC & THIẾT KẾ GIAO DIỆN V4 (UI/UX REDESIGN SPECIFICATION)` to `isReflexMatch`?**
  _High betweenness centrality (0.066) - this node is a cross-community bridge._
- **Are the 12 inferred relationships involving `bindEvents()` (e.g. with `checkReflexAnswer()` and `closePwaModal()`) actually correct?**
  _`bindEvents()` has 12 INFERRED edges - model-reasoned connections that need verification._
- **Should `SỔ BỘ NHỚ CHỈ ĐẠO & GHI NHỚ LỖI CỦA GIÁM ĐỐC (EXECUTIVE DIRECTIVES & DEFECT MEMORY)` be split into smaller, more focused modules?**
  _Cohesion score 0.14285714285714285 - nodes in this community are weakly interconnected._
- **Why does `renderCards()` connect `renderCards` to `ĐẶC TẢ KIẾN TRÚC & THIẾT KẾ GIAO DIỆN V4 (UI/UX REDESIGN SPECIFICATION)`, `toggleCardStatus`, `bindEvents`, `getFilteredItems`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._
- **Should `json` be split into smaller, more focused modules?**
  _Cohesion score 0.0782051282051282 - nodes in this community are weakly interconnected._
- **Why does `5. TỐI ƯU HIỆU NĂNG DOM & TRẢI NGHIỆM DI ĐỘNG (IMPLEMENTATION NOTES CHO FRONTEND ENGINEER)` connect `ĐẶC TẢ KIẾN TRÚC & THIẾT KẾ GIAO DIỆN V4 (UI/UX REDESIGN SPECIFICATION)` to `renderCards`?**
  _High betweenness centrality (0.052) - this node is a cross-community bridge._
- **Should `ĐẶC TẢ KIẾN TRÚC & THIẾT KẾ GIAO DIỆN V4 (UI/UX REDESIGN SPECIFICATION)` be split into smaller, more focused modules?**
  _Cohesion score 0.10526315789473684 - nodes in this community are weakly interconnected._