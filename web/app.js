(() => {
  "use strict";

  const STORAGE_STATUS_KEY = "HT_FACTORY_PROGRESS_STATUS";
  const STORAGE_EXP_KEY = "HT_REFLEX_EXP";

  const ICONS = {
    search: '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
    x: '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
    download: '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" x2="12" y1="15" y2="3"/>',
    gauge: '<path d="m12 14 4-4"/><path d="M3.34 19a10 10 0 1 1 17.32 0"/>',
    eye: '<path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z"/><circle cx="12" cy="12" r="3"/>',
    "eye-off": '<path d="M9.88 9.88a3 3 0 1 0 4.24 4.24"/><path d="M10.73 5.08A10.43 10.43 0 0 1 12 5c7 0 10 7 10 7a13.16 13.16 0 0 1-1.67 2.68"/><path d="M6.61 6.61A13.526 13.526 0 0 0 2 12s3 7 10 7a9.74 9.74 0 0 0 5.39-1.61"/><line x1="2" x2="22" y1="2" y2="22"/>',
    headphones: '<path d="M3 14h3a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-7a9 9 0 0 1 18 0v7a2 2 0 0 1-2 2h-1a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2h3"/>',
    zap: '<polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/>',
    layers: '<polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/>',
    "chevron-down": '<path d="m6 9 6 6 6-6"/>',
    "chevron-left": '<path d="m15 18-6-6 6-6"/>',
    star: '<polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/>',
    check: '<path d="M20 6 9 17l-5-5"/>',
    "check-circle": '<path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><path d="m9 11 3 3L22 4"/>',
    "alert-circle": '<circle cx="12" cy="12" r="10"/><line x1="12" x2="12" y1="8" y2="12"/><line x1="12" x2="12.01" y1="16" y2="16"/>',
    "volume-2": '<polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><path d="M15.54 8.46a5 5 0 0 1 0 7.07"/><path d="M19.07 4.93a10 10 0 0 1 0 14.14"/>',
    lightbulb: '<path d="M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5"/><path d="M9 18h6"/><path d="M10 22h4"/>',
    "arrow-left": '<path d="m12 19-7-7 7-7"/><path d="M19 12H5"/>',
    "arrow-right": '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
    "rotate-ccw": '<path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/>',
    "skip-back": '<polygon points="19 20 9 12 19 4 19 20"/><line x1="5" x2="5" y1="19" y2="5"/>',
    "skip-forward": '<polygon points="5 4 15 12 5 20 5 4"/><line x1="19" x2="19" y1="5" y2="19"/>',
    play: '<polygon points="6 3 20 12 6 21 6 3"/>',
    pause: '<rect x="14" y="4" width="4" height="16" rx="1"/><rect x="6" y="4" width="4" height="16" rx="1"/>',
    sliders: '<line x1="4" x2="4" y1="21" y2="14"/><line x1="4" x2="4" y1="10" y2="3"/><line x1="12" x2="12" y1="21" y2="12"/><line x1="12" x2="12" y1="8" y2="3"/><line x1="20" x2="20" y1="21" y2="16"/><line x1="20" x2="20" y1="12" y2="3"/><line x1="2" x2="6" y1="14" y2="14"/><line x1="10" x2="14" y1="8" y2="8"/><line x1="18" x2="22" y1="16" y2="16"/>',
    award: '<circle cx="12" cy="8" r="6"/><path d="M15.477 12.89 17 22l-5-3-5 3 1.523-9.11"/>',
    pin: '<line x1="12" x2="12" y1="17" y2="22"/><path d="M5 17h14v-1.76a2 2 0 0 0-1.11-1.79l-1.78-.9A2 2 0 0 1 15 10.76V6h1a2 2 0 0 0 0-4H8a2 2 0 0 0 0 4h1v4.76a2 2 0 0 1-1.11 1.79l-1.78.9A2 2 0 0 0 5 15.24Z"/>',
    factory: '<path d="M2 20a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V8l-7 5V8l-7 5V4a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2Z"/><path d="M17 18h1"/><path d="M12 18h1"/><path d="M7 18h1"/>',
    send: '<path d="m22 2-7 20-4-9-9-4Z"/><path d="M22 2 11 13"/>',
    grid: '<rect width="7" height="7" x="3" y="3" rx="1"/><rect width="7" height="7" x="14" y="3" rx="1"/><rect width="7" height="7" x="14" y="14" rx="1"/><rect width="7" height="7" x="3" y="14" rx="1"/>',
    megaphone: '<path d="m3 11 18-5v12L3 14v-3z"/><path d="M11.6 16.8a3 3 0 1 1-5.8-1.6"/>',
    "book-open": '<path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>',
    "user-check": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><polyline points="16 11 18 13 22 9"/>',
    cpu: '<rect width="16" height="16" x="4" y="4" rx="2"/><rect width="6" height="6" x="9" y="9" rx="1"/><path d="M15 2v2"/><path d="M15 20v2"/><path d="M2 15h2"/><path d="M2 9h2"/><path d="M20 15h2"/><path d="M20 9h2"/><path d="M9 2v2"/><path d="M9 20v2"/>',
    wrench: '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>',
    "shield-alert": '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="M12 8v4"/><path d="M12 16h.01"/>',
    package: '<path d="m7.5 4.27 9 5.15"/><path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"/><path d="m3.3 7 8.7 5 8.7-5"/><path d="M12 22V12"/>',
    "file-text": '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M10 9H8"/><path d="M16 13H8"/><path d="M16 17H8"/>',
    users: '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
    banknote: '<rect width="20" height="12" x="2" y="6" rx="2"/><circle cx="12" cy="12" r="2"/><path d="M6 12h.01M18 12h.01"/>'
  };

  function icon(name, className = "ic") {
    const body = ICONS[name] || ICONS.layers;
    return `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round" class="${className}" aria-hidden="true">${body}</svg>`;
  }

  function escapeHtml(str) {
    if (str == null) return "";
    return String(str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function escapeRegExp(str) {
    return str.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  }

  function stripPinyinTones(str) {
    if (!str) return "";
    return str
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .replace(/[üÜ]/g, "u")
      .toLowerCase()
      .replace(/[^a-z0-9]/g, "");
  }

  function normalizeSearchText(str) {
    if (!str) return "";
    return str
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .replace(/[đĐ]/g, "d")
      .replace(/[üÜ]/g, "u")
      .toLowerCase();
  }

  function cleanHanziText(str) {
    if (!str) return "";
    return str.replace(/[^\u4e00-\u9fa5a-zA-Z0-9]/g, "").toLowerCase();
  }

  const getMeaning = (item) => item?.meaning || item?.vietnamese || "";
  const getSituation = (item) => item?.situation || item?.context || "";
  const $ = (id) => document.getElementById(id);

  // --- STATE ---
  let currentCategory = "all";
  let searchQuery = "";
  let speechRate = 1.0;
  let hidePinyin = false;
  let hideMeaning = false;
  let cardStatusMap = {};
  let activeCardId = null;
  let isCategorySheetOpen = false;
  let sheetCloseTimer = null;

  // Hands-Free State
  let isHandsFreeActive = false;
  let isHandsFreePaused = false;
  let handsFreeIndex = 0;
  let handsFreeTimer = null;
  let handsFreeRepeatCount = 1;
  let currentRepeatStep = 0;
  let handsFreeBilingual = false;

  // Reflex State
  let isReflexActive = false;
  let reflexSessionItems = [];
  let reflexCurrentIndex = 0;
  let reflexCurrentItem = null;
  let reflexExp = 0;
  let reflexCombo = 0;
  let reflexHintStep = 0;
  let reflexVoice = null;
  let reflexSpeechRate = 1.0;
  let reflexState = "answering"; // answering | answered_correct | answered_incorrect
  let deferredInstallPrompt = null;
  let isTTSAudioUnlocked = false;

  // --- DATA & STORAGE ---
  function getData() {
    return window.FACTORY_DATA || { categories: [], items: [] };
  }

  function loadProgress() {
    try {
      const raw = localStorage.getItem(STORAGE_STATUS_KEY);
      cardStatusMap = raw ? JSON.parse(raw) || {} : {};
    } catch {
      cardStatusMap = {};
    }
  }

  function saveProgress() {
    try {
      localStorage.setItem(STORAGE_STATUS_KEY, JSON.stringify(cardStatusMap));
    } catch {}
  }

  function loadReflexExp() {
    try {
      reflexExp = parseInt(localStorage.getItem(STORAGE_EXP_KEY), 10) || 0;
    } catch {
      reflexExp = 0;
    }
    updateReflexExpUI();
  }

  function saveReflexExp() {
    try {
      localStorage.setItem(STORAGE_EXP_KEY, String(reflexExp));
    } catch {}
    updateReflexExpUI();
  }

  function getFilteredItems({ includeSearch = true, fallbackAll = false } = {}) {
    const items = getData().items || [];
    let filtered = items;

    if (currentCategory === "filter_review") {
      filtered = items.filter((item) => cardStatusMap[item.id] === "review");
    } else if (currentCategory === "filter_mastered") {
      filtered = items.filter((item) => cardStatusMap[item.id] === "mastered");
    } else if (currentCategory !== "all") {
      filtered = items.filter((item) => item.category === currentCategory);
    }

    if (includeSearch && searchQuery.trim() !== "") {
      const q = searchQuery.toLowerCase().trim();
      const qNorm = normalizeSearchText(q);
      const qCompact = stripPinyinTones(q);

      filtered = filtered.filter((item) => {
        const meaning = getMeaning(item);
        const situation = getSituation(item);
        const fields = [item.hanzi, item.pinyin, meaning, item.badge, item.lesson, item.role, situation];
        const directMatch = fields.some((val) => {
          if (!val) return false;
          const lower = val.toLowerCase();
          return lower.includes(q) || (qNorm && normalizeSearchText(val).includes(qNorm));
        });
        if (directMatch) return true;
        if (qCompact && item.pinyin && stripPinyinTones(item.pinyin).includes(qCompact)) return true;

        return Array.isArray(item.keywords) && item.keywords.some((kw) => {
          const kwText = [kw.word, kw.pinyin, kw.meaning].filter(Boolean).join(" ");
          return (
            kwText.toLowerCase().includes(q) ||
            (qNorm && normalizeSearchText(kwText).includes(qNorm)) ||
            (qCompact && kw.pinyin && stripPinyinTones(kw.pinyin).includes(qCompact))
          );
        });
      });
    }

    if (fallbackAll && filtered.length === 0) {
      return [...items];
    }
    return filtered;
  }

  function getCategoryDisplayName(catId) {
    if (catId === "all") return "Tất cả bài học";
    if (catId === "filter_review") return "★ Cần ôn";
    if (catId === "filter_mastered") return "✓ Đã thuộc";
    const found = (getData().categories || []).find((c) => c.id === catId);
    return found ? found.name : "Tất cả bài học";
  }

  // --- WEB SPEECH API ---
  function unlockMobileTTS() {
    if (isTTSAudioUnlocked || !("speechSynthesis" in window)) return;
    try {
      const u = new SpeechSynthesisUtterance(" ");
      u.volume = 0.01;
      u.rate = 10;
      window.speechSynthesis.speak(u);
      window.speechSynthesis.resume();
      isTTSAudioUnlocked = true;
    } catch {}
  }

  function getChineseVoice() {
    if (reflexVoice) return reflexVoice;
    const voices = window.speechSynthesis.getVoices();
    return voices.find((v) => v.lang && (v.lang.startsWith("zh") || v.lang.includes("cmn"))) || null;
  }

  function speakText(text, lang, rate, onEnd) {
    if (!("speechSynthesis" in window)) {
      if (onEnd) onEnd();
      return;
    }
    try {
      if (window.speechSynthesis.paused) window.speechSynthesis.resume();
      window.speechSynthesis.cancel();
      const u = new SpeechSynthesisUtterance(text);
      u.lang = lang;
      u.rate = rate;
      u.pitch = 1.0;
      if (lang === "zh-CN") {
        const zhVoice = getChineseVoice();
        if (zhVoice) u.voice = zhVoice;
      }
      let settled = false;
      const done = () => {
        if (settled) return;
        settled = true;
        if (onEnd) onEnd();
      };
      u.onend = done;
      u.onerror = done;
      window.speechSynthesis.speak(u);
    } catch {
      if (onEnd) onEnd();
    }
  }

  // --- KEYWORDS INLINE ---
  function renderHanziWithKeywords(item) {
    const hanzi = item.hanzi || "";
    const kws = Array.isArray(item.keywords) ? item.keywords : [];
    if (!kws.length) return escapeHtml(hanzi);

    const indexed = kws
      .map((kw, idx) => ({ word: kw.word, idx }))
      .filter((k) => k.word)
      .sort((a, b) => b.word.length - a.word.length);

    if (!indexed.length) return escapeHtml(hanzi);

    const idxByWord = new Map();
    indexed.forEach((k) => {
      if (!idxByWord.has(k.word)) idxByWord.set(k.word, k.idx);
    });

    const pattern = new RegExp(`(${indexed.map((k) => escapeRegExp(k.word)).join("|")})`, "g");
    return hanzi
      .split(pattern)
      .map((part) => {
        if (!part) return "";
        const kwIdx = idxByWord.get(part);
        if (kwIdx !== undefined) {
          return `<button type="button" class="kw-inline" data-kw-idx="${kwIdx}">${escapeHtml(part)}</button>`;
        }
        return escapeHtml(part);
      })
      .join("");
  }

  function closeAllKeywordDefs(exceptCard = null) {
    document.querySelectorAll(".study-card .kw-definition:not([hidden])").forEach((box) => {
      const card = box.closest(".study-card");
      if (card === exceptCard) return;
      box.hidden = true;
      box.innerHTML = "";
      card?.querySelectorAll(".is-open").forEach((el) => el.classList.remove("is-open"));
    });
  }

  function toggleKeywordDef(cardEl, kwIdx) {
    const itemId = cardEl.dataset.id;
    const item = (getData().items || []).find((i) => i.id === itemId);
    const kw = item?.keywords?.[kwIdx];
    const defBox = cardEl.querySelector(".kw-definition");
    if (!kw || !defBox) return;

    const alreadyOpen = !defBox.hidden && defBox.dataset.activeKw === String(kwIdx);
    closeAllKeywordDefs(cardEl);

    cardEl.querySelectorAll(".is-open").forEach((el) => el.classList.remove("is-open"));

    if (alreadyOpen) {
      defBox.hidden = true;
      defBox.innerHTML = "";
      delete defBox.dataset.activeKw;
      return;
    }

    defBox.dataset.activeKw = String(kwIdx);
    defBox.innerHTML = `<span class="kw-def-word">${escapeHtml(kw.word)}</span><span class="kw-def-pinyin">[${escapeHtml(kw.pinyin)}]</span>— ${escapeHtml(kw.meaning)}`;
    defBox.hidden = false;
    cardEl.querySelectorAll(`[data-kw-idx="${kwIdx}"]`).forEach((el) => el.classList.add("is-open"));
  }

  // --- CATEGORY UI ---
  function renderCategoryTabs() {
    const container = $("categoryTabs");
    const items = getData().items || [];
    const categories = getData().categories || [];

    const reviewCount = items.filter((i) => cardStatusMap[i.id] === "review").length;
    const masteredCount = items.filter((i) => cardStatusMap[i.id] === "mastered").length;

    const pinned = [
      { id: "all", label: `Tất cả (${items.length})`, cls: "" },
      { id: "filter_review", label: `★ Cần ôn (${reviewCount})`, cls: "cat-tab--review" },
      { id: "filter_mastered", label: `✓ Đã thuộc (${masteredCount})`, cls: "cat-tab--mastered" }
    ];

    const industries = categories
      .filter((c) => c.id !== "all")
      .map((c) => ({
        id: c.id,
        label: `${c.name} (${items.filter((i) => i.category === c.id).length})`,
        cls: ""
      }));

    if (container) {
      const renderTab = (t) => {
        const active = t.id === currentCategory;
        return `<button type="button" role="tab" aria-selected="${active}" data-cat-id="${escapeHtml(t.id)}" class="cat-tab ${t.cls} ${active ? "is-active" : ""}">${escapeHtml(t.label)}</button>`;
      };
      container.innerHTML = `${pinned.map(renderTab).join("")}<span class="cat-divider" aria-hidden="true"></span>${industries.map(renderTab).join("")}`;
    }

    if (isCategorySheetOpen) renderCategoryBottomSheet();
    updateCategoryBadgeAndDot();
  }

  function renderCategoryBottomSheet() {
    const listContainer = $("categorySheetList");
    if (!listContainer) return;

    const items = getData().items || [];
    const categories = getData().categories || [];
    const reviewCount = items.filter((i) => cardStatusMap[i.id] === "review").length;
    const masteredCount = items.filter((i) => cardStatusMap[i.id] === "mastered").length;

    const pinnedGroup = [
      { id: "all", name: "Tất cả bài học", count: items.length, iconName: "layers", iconTone: "" },
      { id: "filter_review", name: "★ Thẻ cần ôn lại", count: reviewCount, iconName: "star", iconTone: "sheet-item-icon--amber" },
      { id: "filter_mastered", name: "✓ Thẻ đã thuộc lòng", count: masteredCount, iconName: "check-circle", iconTone: "sheet-item-icon--emerald" }
    ];

    const industryGroup = categories
      .filter((c) => c.id !== "all")
      .map((c) => ({
        id: c.id,
        name: c.name,
        count: items.filter((i) => i.category === c.id).length,
        iconName: c.icon || "layers",
        iconTone: ""
      }));

    const renderRow = (tab) => {
      const active = tab.id === currentCategory;
      return `
        <button type="button" data-cat-id="${escapeHtml(tab.id)}" class="sheet-item ${active ? "is-active" : ""}">
          <span class="sheet-item-left">
            <span class="sheet-item-icon ${tab.iconTone}">${icon(tab.iconName)}</span>
            <span class="sheet-item-name">${escapeHtml(tab.name)}</span>
          </span>
          <span class="sheet-item-right">
            <span class="sheet-count">${tab.count}</span>
            ${active ? icon("check") : ""}
          </span>
        </button>
      `;
    };

    listContainer.innerHTML = `
      <div>
        <div class="sheet-group-title">${icon("pin")}<span>Mục tiêu học tập</span></div>
        <div class="sheet-list">${pinnedGroup.map(renderRow).join("")}</div>
      </div>
      <div>
        <div class="sheet-group-title">${icon("factory")}<span>12 Phân xưởng & Nghiệp vụ</span></div>
        <div class="sheet-list">${industryGroup.map(renderRow).join("")}</div>
      </div>
    `;
  }

  function updateCategoryBadgeAndDot() {
    const badgeText = $("currentCategoryBadgeText");
    const badgeBtn = $("currentCategoryBadgeMobile");
    const dot = $("navCategoryDot");
    const navBtn = $("navCategoryBtn");
    const isFiltered = currentCategory !== "all";

    if (badgeText) {
      badgeText.textContent = currentCategory === "all" ? "Tất cả" : getCategoryDisplayName(currentCategory);
    }
    if (badgeBtn) badgeBtn.classList.toggle("is-filtered", isFiltered);
    if (dot) dot.hidden = !isFiltered;
    if (navBtn) navBtn.classList.toggle("is-active-amber", isFiltered);
  }

  function openCategoryBottomSheet() {
    clearTimeout(sheetCloseTimer);
    isCategorySheetOpen = true;
    renderCategoryBottomSheet();
    const overlay = $("categorySheetOverlay");
    const panel = $("categorySheetPanel");
    if (overlay && panel) {
      overlay.hidden = false;
      panel.hidden = false;
      requestAnimationFrame(() => {
        overlay.classList.add("is-open");
        panel.classList.add("is-open");
      });
      document.body.style.overflow = "hidden";
    }
  }

  function closeCategoryBottomSheet() {
    isCategorySheetOpen = false;
    const overlay = $("categorySheetOverlay");
    const panel = $("categorySheetPanel");
    if (overlay && panel) {
      overlay.classList.remove("is-open");
      panel.classList.remove("is-open");
      sheetCloseTimer = setTimeout(() => {
        if (!isCategorySheetOpen) {
          overlay.hidden = true;
          panel.hidden = true;
        }
      }, 260);
    }
    document.body.style.overflow = "";
  }

  function selectCategory(catId, scrollToTop = false) {
    currentCategory = catId;
    renderCategoryTabs();
    renderCards();
    closeCategoryBottomSheet();
    if (scrollToTop) window.scrollTo({ top: 0, behavior: "smooth" });
  }

  // --- CARDS RENDERING & SURGICAL UPDATES ---
  function syncGridVisibility(hasItems) {
    const grid = $("cardsGrid");
    const empty = $("emptyState");
    if (!grid || !empty) return;

    if (isReflexActive) {
      grid.hidden = true;
      empty.hidden = true;
      return;
    }

    grid.hidden = !hasItems;
    empty.hidden = hasItems;
  }

  function renderCards() {
    const grid = $("cardsGrid");
    const countEl = $("itemCount");
    const filtered = getFilteredItems({ includeSearch: true, fallbackAll: false });

    if (countEl) countEl.textContent = String(filtered.length);
    if (!grid) return;

    if (filtered.length === 0) {
      grid.innerHTML = "";
      syncGridVisibility(false);
      return;
    }

    grid.innerHTML = filtered
      .map((item) => {
        const isActive = activeCardId === item.id;
        const status = cardStatusMap[item.id];
        const isReview = status === "review";
        const isMastered = status === "mastered";
        const meaning = getMeaning(item);
        const situation = getSituation(item);
        const metaParts = [
          item.lesson ? `<span>${escapeHtml(item.lesson)}</span>` : "",
          item.badge ? `<span class="meta-topic">${escapeHtml(item.badge)}</span>` : "",
          item.role ? `<span>${escapeHtml(item.role)}</span>` : ""
        ].filter(Boolean).join(" · ");

        const keywords = Array.isArray(item.keywords) ? item.keywords : [];
        const keywordsHtml = keywords.length
          ? `<div class="kw-wrap">
              <div class="kw-chips">
                ${keywords.map((kw, idx) => `<button type="button" class="kw-chip" data-kw-idx="${idx}"><span class="kw-chip-hanzi">${escapeHtml(kw.word)}</span></button>`).join("")}
              </div>
              <div class="kw-definition" hidden></div>
            </div>`
          : "";

        return `
          <article id="card-${escapeHtml(item.id)}" data-id="${escapeHtml(item.id)}" class="study-card${isActive ? " is-playing" : ""}">
            <div class="card-top">
              <div class="card-meta">${metaParts}</div>
              <div class="card-status-actions">
                <button type="button" class="status-btn${isReview ? " is-review" : ""}" data-action="status" data-status="review" aria-pressed="${isReview}" aria-label="${isReview ? "Bỏ đánh dấu cần ôn" : "Đánh dấu cần ôn"}" title="${isReview ? "Bỏ đánh dấu cần ôn" : "Đánh dấu cần ôn"}">
                  <span class="status-pill">${icon("star")}</span>
                </button>
                <button type="button" class="status-btn${isMastered ? " is-mastered" : ""}" data-action="status" data-status="mastered" aria-pressed="${isMastered}" aria-label="${isMastered ? "Bỏ đánh dấu đã thuộc" : "Đánh dấu đã thuộc"}" title="${isMastered ? "Bỏ đánh dấu đã thuộc" : "Đánh dấu đã thuộc"}">
                  <span class="status-pill">${icon("check")}</span>
                </button>
              </div>
            </div>

            <div class="card-body">
              <div class="card-hanzi">${renderHanziWithKeywords(item)}</div>
              <div class="card-pinyin${hidePinyin ? " blur-recall" : ""}" title="${hidePinyin ? "Chạm để hé mở Pinyin" : ""}">${escapeHtml(item.pinyin)}</div>
              <div class="card-meaning${hideMeaning ? " blur-recall" : ""}" title="${hideMeaning ? "Chạm để hé mở nghĩa Việt" : ""}">${escapeHtml(meaning)}</div>
              ${situation ? `<div class="card-situation">${escapeHtml(situation)}</div>` : ""}
              ${keywordsHtml}
            </div>

            <div class="card-footer${keywords.length ? "" : " card-footer--right"}">
              <div class="card-audio-actions">
                <button type="button" class="btn-slow" data-action="speak" data-rate="0.7" title="Nghe chậm 0.7x">0.7x</button>
                <button type="button" class="btn-listen" data-action="speak" title="Nghe phát âm chuẩn">${icon("volume-2")}<span>Nghe</span></button>
              </div>
            </div>
          </article>
        `;
      })
      .join("");

    syncGridVisibility(true);
  }

  function setPlayingCard(itemId) {
    if (activeCardId && activeCardId !== itemId) {
      const prev = $(`card-${activeCardId}`);
      if (prev) prev.classList.remove("is-playing");
    }
    activeCardId = itemId;
    if (itemId) {
      const next = $(`card-${itemId}`);
      if (next) next.classList.add("is-playing");
    }
  }

  function playCardAudio(itemId, customRate) {
    const item = (getData().items || []).find((i) => i.id === itemId);
    if (!item) return;
    setPlayingCard(itemId);
    speakText(item.hanzi, "zh-CN", customRate || speechRate);
  }

  function toggleCardStatus(itemId, statusType) {
    if (cardStatusMap[itemId] === statusType) {
      delete cardStatusMap[itemId];
    } else {
      cardStatusMap[itemId] = statusType;
    }

    saveProgress();
    renderCategoryTabs();

    const cardEl = $(`card-${itemId}`);
    if (!cardEl) return;

    const shouldRemoveFromView =
      (currentCategory === "filter_review" && cardStatusMap[itemId] !== "review") ||
      (currentCategory === "filter_mastered" && cardStatusMap[itemId] !== "mastered");

    if (shouldRemoveFromView) {
      cardEl.remove();
      const grid = $("cardsGrid");
      const remaining = grid ? grid.children.length : 0;
      const countEl = $("itemCount");
      if (countEl) countEl.textContent = String(remaining);
      syncGridVisibility(remaining > 0);
      return;
    }

    const status = cardStatusMap[itemId];
    const reviewBtn = cardEl.querySelector('[data-status="review"]');
    const masteredBtn = cardEl.querySelector('[data-status="mastered"]');

    if (reviewBtn) {
      const active = status === "review";
      reviewBtn.classList.toggle("is-review", active);
      reviewBtn.setAttribute("aria-pressed", String(active));
      const label = active ? "Bỏ đánh dấu cần ôn" : "Đánh dấu cần ôn";
      reviewBtn.setAttribute("aria-label", label);
      reviewBtn.title = label;
    }
    if (masteredBtn) {
      const active = status === "mastered";
      masteredBtn.classList.toggle("is-mastered", active);
      masteredBtn.setAttribute("aria-pressed", String(active));
      const label = active ? "Bỏ đánh dấu đã thuộc" : "Đánh dấu đã thuộc";
      masteredBtn.setAttribute("aria-label", label);
      masteredBtn.title = label;
    }
  }

  // --- ACTIVE RECALL & SPEED ---
  function toggleActiveRecall(type) {
    if (type === "pinyin") {
      hidePinyin = !hidePinyin;
      const deskBtn = $("toggleHidePinyinBtn");
      const deskIcon = $("iconHidePinyin");
      const navBtn = $("navPinyinBtn");
      const navIcon = $("navPinyinIcon");

      if (deskBtn) {
        deskBtn.classList.toggle("is-active-sky", hidePinyin);
        deskBtn.setAttribute("aria-pressed", String(hidePinyin));
      }
      if (deskIcon) deskIcon.innerHTML = icon(hidePinyin ? "eye-off" : "eye");
      if (navBtn) {
        navBtn.classList.toggle("is-active-sky", hidePinyin);
        navBtn.setAttribute("aria-pressed", String(hidePinyin));
        navBtn.setAttribute("aria-label", hidePinyin ? "Hiện Pinyin" : "Ẩn Pinyin");
      }
      if (navIcon) navIcon.innerHTML = icon(hidePinyin ? "eye-off" : "eye");
    } else if (type === "meaning") {
      hideMeaning = !hideMeaning;
      const deskBtn = $("toggleHideMeaningBtn");
      const deskIcon = $("iconHideMeaning");
      const navBtn = $("navMeaningBtn");
      const navIcon = $("navMeaningIcon");

      if (deskBtn) {
        deskBtn.classList.toggle("is-active-amber", hideMeaning);
        deskBtn.setAttribute("aria-pressed", String(hideMeaning));
      }
      if (deskIcon) deskIcon.innerHTML = icon(hideMeaning ? "eye-off" : "eye");
      if (navBtn) {
        navBtn.classList.toggle("is-active-amber", hideMeaning);
        navBtn.setAttribute("aria-pressed", String(hideMeaning));
        navBtn.setAttribute("aria-label", hideMeaning ? "Hiện Nghĩa Việt" : "Ẩn Nghĩa Việt");
      }
      if (navIcon) navIcon.innerHTML = icon(hideMeaning ? "eye-off" : "eye");
    }
    renderCards();
  }

  function toggleSpeed() {
    speechRate = speechRate === 1.0 ? 0.75 : 1.0;
    const label = $("speedLabel");
    if (label) label.textContent = `${speechRate.toFixed(speechRate === 0.75 ? 2 : 1)}x`;
  }

  // --- HANDS-FREE AUDIO DOCK ---
  function updateHandsFreePlayButton() {
    const iconEl = $("stickyPlayPauseIcon");
    const labelEl = $("stickyPlayPauseLabel");
    if (iconEl) iconEl.innerHTML = icon(isHandsFreePaused ? "play" : "pause");
    if (labelEl) labelEl.textContent = isHandsFreePaused ? "Tiếp tục" : "Tạm dừng";
  }

  function toggleHandsFree() {
    isHandsFreeActive = !isHandsFreeActive;
    const bar = $("stickyAudioBar");
    const deskBtn = $("handsFreeHeaderBtn");
    const deskText = $("handsFreeHeaderText");
    const navBtn = $("navHandsFreeBtn");
    const navText = $("navHandsFreeText");
    const main = $("mainContainer");

    if (isHandsFreeActive) {
      isHandsFreePaused = false;
      handsFreeIndex = 0;
      currentRepeatStep = 0;
      if (bar) bar.hidden = false;
      if (main) main.classList.add("has-handsfree");
      if (deskBtn) {
        deskBtn.classList.add("is-active");
        deskBtn.setAttribute("aria-pressed", "true");
      }
      if (deskText) deskText.textContent = "Đang phát";
      if (navBtn) {
        navBtn.classList.add("is-active-emerald");
        navBtn.setAttribute("aria-pressed", "true");
      }
      if (navText) navText.textContent = "Đang phát";
      updateHandsFreePlayButton();
      startHandsFreeLoop();
    } else {
      if (bar) bar.hidden = true;
      if (main) main.classList.remove("has-handsfree");
      if (deskBtn) {
        deskBtn.classList.remove("is-active");
        deskBtn.setAttribute("aria-pressed", "false");
      }
      if (deskText) deskText.textContent = "Rảnh tay";
      if (navBtn) {
        navBtn.classList.remove("is-active-emerald");
        navBtn.setAttribute("aria-pressed", "false");
      }
      if (navText) navText.textContent = "Rảnh tay";
      stopHandsFreeLoop();
    }
  }

  function startHandsFreeLoop() {
    if (!isHandsFreeActive || isHandsFreePaused) return;
    const items = getFilteredItems({ includeSearch: true, fallbackAll: true });
    if (!items.length) return;

    if (handsFreeIndex >= items.length) handsFreeIndex = 0;
    if (handsFreeIndex < 0) handsFreeIndex = items.length - 1;

    const item = items[handsFreeIndex];
    const progressEl = $("stickyProgressText");
    const titleEl = $("stickyTitleText");
    if (progressEl) {
      progressEl.textContent = `${handsFreeIndex + 1}/${items.length} (${currentRepeatStep + 1}/${handsFreeRepeatCount})`;
    }
    if (titleEl) {
      titleEl.textContent = `${item.hanzi} — ${getMeaning(item)}`;
    }

    setPlayingCard(item.id);

    speakText(item.hanzi, "zh-CN", speechRate, () => {
      if (!isHandsFreeActive || isHandsFreePaused) return;
      if (handsFreeBilingual) {
        handsFreeTimer = setTimeout(() => {
          if (!isHandsFreeActive || isHandsFreePaused) return;
          speakText(getMeaning(item), "vi-VN", 1.05, () => {
            scheduleHandsFreeNext(items.length);
          });
        }, 1200);
      } else {
        scheduleHandsFreeNext(items.length);
      }
    });
  }

  function scheduleHandsFreeNext(total) {
    handsFreeTimer = setTimeout(() => {
      if (!isHandsFreeActive || isHandsFreePaused) return;
      currentRepeatStep += 1;
      if (currentRepeatStep < handsFreeRepeatCount) {
        startHandsFreeLoop();
      } else {
        currentRepeatStep = 0;
        handsFreeIndex = (handsFreeIndex + 1) % total;
        startHandsFreeLoop();
      }
    }, 2000);
  }

  function stopHandsFreeLoop() {
    clearTimeout(handsFreeTimer);
    if ("speechSynthesis" in window) window.speechSynthesis.cancel();
    setPlayingCard(null);
  }

  function stepHandsFree(delta) {
    const items = getFilteredItems({ includeSearch: true, fallbackAll: true });
    if (!items.length) return;
    clearTimeout(handsFreeTimer);
    if ("speechSynthesis" in window) window.speechSynthesis.cancel();
    currentRepeatStep = 0;
    handsFreeIndex = (handsFreeIndex + delta + items.length) % items.length;
    isHandsFreePaused = false;
    updateHandsFreePlayButton();
    startHandsFreeLoop();
  }

  function handsFreeTogglePlay() {
    if (!isHandsFreeActive) return;
    isHandsFreePaused = !isHandsFreePaused;
    if (isHandsFreePaused) {
      clearTimeout(handsFreeTimer);
      if ("speechSynthesis" in window) window.speechSynthesis.cancel();
    } else {
      startHandsFreeLoop();
    }
    updateHandsFreePlayButton();
  }

  function setHandsFreeRepeat(count) {
    handsFreeRepeatCount = count;
    [1, 2, 3].forEach((n) => {
      const btn = $(`repeatBtn${n}`);
      if (btn) btn.classList.toggle("is-active", n === count);
    });
  }

  function toggleHandsFreeBilingual() {
    handsFreeBilingual = !handsFreeBilingual;
    const label = $("stickyModeLabel");
    if (label) label.textContent = handsFreeBilingual ? "Trung - Việt" : "Trung (2s)";
  }

  // --- REFLEX ZEN CARD ---
  function updateReflexExpUI() {
    const el = $("reflexExpDisplay");
    if (el) el.textContent = `${reflexExp} Điểm`;
  }

  function updateReflexComboUI() {
    const badge = $("reflexComboBadge");
    const text = $("reflexComboText");
    if (!badge || !text) return;
    if (reflexCombo >= 2) {
      text.textContent = `Chuỗi đúng x${reflexCombo}`;
      badge.hidden = false;
    } else {
      badge.hidden = true;
    }
  }

  function populateReflexVoices() {
    if (!("speechSynthesis" in window)) return;
    const select = $("reflexVoiceSelect");
    if (!select) return;

    const voices = window.speechSynthesis.getVoices();
    const zhVoices = voices.filter((v) => v.lang && (v.lang.startsWith("zh") || v.lang.includes("cmn")));

    select.innerHTML = "";
    if (!zhVoices.length) {
      select.innerHTML = '<option value="">Giọng Trung chuẩn (Mặc định)</option>';
      return;
    }

    zhVoices.forEach((v, idx) => {
      const opt = document.createElement("option");
      opt.value = v.name;
      opt.textContent = `${v.name} (${v.lang})`;
      if ((reflexVoice && reflexVoice.name === v.name) || (!reflexVoice && idx === 0)) {
        opt.selected = true;
      }
      select.appendChild(opt);
    });

    if (!reflexVoice && zhVoices.length > 0) {
      reflexVoice = zhVoices[0];
    }

    select.onchange = () => {
      reflexVoice = zhVoices.find((v) => v.name === select.value) || null;
    };
  }

  function toggleReflexMode() {
    isReflexActive = !isReflexActive;
    document.body.classList.toggle("is-reflex-open", isReflexActive);
    const quiz = $("quizContainer");
    const deskBtn = $("quizModeBtn");
    const navBtn = $("navReflexBtn");

    if (isReflexActive) {
      if (quiz) quiz.hidden = false;
      if (deskBtn) {
        deskBtn.classList.add("is-active");
        deskBtn.setAttribute("aria-pressed", "true");
      }
      if (navBtn) navBtn.setAttribute("aria-pressed", "true");
      syncGridVisibility(false);
      startReflexSession();
      window.scrollTo({ top: 0, behavior: "instant" });
    } else {
      if (quiz) quiz.hidden = true;
      if (deskBtn) {
        deskBtn.classList.remove("is-active");
        deskBtn.setAttribute("aria-pressed", "false");
      }
      if (navBtn) navBtn.setAttribute("aria-pressed", "false");
      if ("speechSynthesis" in window) window.speechSynthesis.cancel();
      const grid = $("cardsGrid");
      syncGridVisibility(Boolean(grid && grid.children.length > 0));
    }
  }

  function startReflexSession() {
    loadReflexExp();
    populateReflexVoices();
    reflexCombo = 0;
    updateReflexComboUI();

    reflexSessionItems = getFilteredItems({ includeSearch: false, fallbackAll: true });
    reflexSessionItems.sort(() => 0.5 - Math.random());

    const badge = $("reflexLessonBadge");
    if (badge) badge.textContent = getCategoryDisplayName(currentCategory);

    loadReflexQuestion(0);
  }

  function loadReflexQuestion(index) {
    if (!reflexSessionItems.length || index < 0 || index >= reflexSessionItems.length) return;

    reflexCurrentIndex = index;
    reflexCurrentItem = reflexSessionItems[index];
    reflexState = "answering";
    reflexHintStep = 0;

    const remEl = $("reflexRemaining");
    if (remEl) remEl.textContent = `Câu ${index + 1} / ${reflexSessionItems.length}`;

    const sitText = getSituation(reflexCurrentItem) || reflexCurrentItem.role || reflexCurrentItem.badge || "";
    const sitWrap = $("reflexSituationContainer");
    const sitEl = $("reflexSituationText");
    if (sitWrap && sitEl) {
      sitEl.textContent = sitText;
      sitWrap.hidden = !sitText;
    }

    const vietEl = $("reflexVietnameseText");
    if (vietEl) {
      vietEl.textContent = reflexMode === "dictation"
        ? "🎧 Nghe và gõ lại tiếng Trung (hoặc Pinyin không dấu)"
        : getMeaning(reflexCurrentItem);
    }

    const slotsEl = $("reflexWordSlots");
    if (slotsEl) {
      const chars = Array.from(cleanHanziText(reflexCurrentItem.hanzi || ""));
      slotsEl.innerHTML = chars.length
        ? chars.map((_, idx) => `<span class="zen-slot">${idx + 1}</span>`).join("")
        : "";
    }

    syncReflexStarButton();
    if (reflexMode === "dictation") {
      setTimeout(() => playReflexAudio(), 120);
    }

    const hintBox = $("reflexHintBox");
    const hintBtn = $("reflexHintBtn");
    if (hintBox) hintBox.hidden = true;
    if (hintBtn) hintBtn.innerHTML = `${icon("lightbulb")}<span>Gợi ý</span>`;

    const input = $("reflexInput");
    if (input) {
      input.value = "";
      input.disabled = false;
      setTimeout(() => input.focus({ preventScroll: true }), 40);
    }

    const feedback = $("reflexFeedbackBox");
    if (feedback) {
      feedback.hidden = true;
      feedback.innerHTML = "";
    }

    const mainBtnText = $("reflexActionMainText");
    if (mainBtnText) mainBtnText.textContent = "Kiểm tra (Enter)";

    const prevBtn = $("reflexPrevBtn");
    if (prevBtn) prevBtn.disabled = index === 0;
  }

  function isReflexMatch(userInput, item) {
    if (!userInput || !item) return false;
    const userHanzi = cleanHanziText(userInput);
    const userPinyin = stripPinyinTones(userInput);
    const targetHanzi = cleanHanziText(item.hanzi);
    const targetPinyin = stripPinyinTones(item.pinyin);

    if (userHanzi && userHanzi === targetHanzi) return true;
    if (userPinyin && userPinyin === targetPinyin) return true;

    if (Array.isArray(item.keywords)) {
      return item.keywords.some((kw) => {
        if (userHanzi && userHanzi === cleanHanziText(kw.word)) return true;
        if (userPinyin && userPinyin === stripPinyinTones(kw.pinyin)) return true;
        return false;
      });
    }
    return false;
  }

  let reflexMode = "vi_zh";

  function getTodayKey() {
    const d = new Date();
    return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
  }

  function updateStreakUI() {
    let data = { streak: 0, lastDate: "", todayCount: 0 };
    try {
      const raw = localStorage.getItem("ht_streak_v1");
      if (raw) data = { ...data, ...JSON.parse(raw) };
    } catch (_) {}
    const today = getTodayKey();
    if (data.lastDate !== today) {
      data.todayCount = 0;
    }
    if ($("streakCount")) $("streakCount").textContent = String(data.streak || 0);
    if ($("todayCount")) $("todayCount").textContent = String(data.todayCount || 0);
  }

  function recordStudyProgress() {
    const today = getTodayKey();
    let data = { streak: 0, lastDate: "", todayCount: 0 };
    try {
      const raw = localStorage.getItem("ht_streak_v1");
      if (raw) data = { ...data, ...JSON.parse(raw) };
    } catch (_) {}

    if (data.lastDate !== today) {
      const yesterday = new Date();
      yesterday.setDate(yesterday.getDate() - 1);
      const yKey = `${yesterday.getFullYear()}-${String(yesterday.getMonth() + 1).padStart(2, "0")}-${String(yesterday.getDate()).padStart(2, "0")}`;
      data.streak = data.lastDate === yKey ? (data.streak || 0) + 1 : 1;
      data.lastDate = today;
      data.todayCount = 1;
    } else {
      data.todayCount = (data.todayCount || 0) + 1;
    }
    try {
      localStorage.setItem("ht_streak_v1", JSON.stringify(data));
    } catch (_) {}
    updateStreakUI();
  }

  function syncReflexStarButton() {
    const starBtn = $("reflexStarBtn");
    if (!starBtn || !reflexCurrentItem) return;
    const isStarred = cardStatusMap[reflexCurrentItem.id] === "review";
    starBtn.classList.toggle("is-starred", isStarred);
    starBtn.textContent = isStarred ? "★ Đã lưu" : "★ Lưu";
  }

  function playReflexAudio(rateOverride) {
    if (!reflexCurrentItem) return;
    speakText(reflexCurrentItem.hanzi, "zh-CN", rateOverride || reflexSpeechRate || 1.0);
  }

  function checkReflexAnswer() {
    if (!reflexCurrentItem) return;
    if (reflexState === "answered_correct") {
      nextReflexQuestion();
      return;
    }

    const input = $("reflexInput");
    const userInput = input ? input.value.trim() : "";

    if (!userInput) {
      if (input) {
        input.focus();
        input.classList.add("is-shake");
        setTimeout(() => input.classList.remove("is-shake"), 500);
      }
      return;
    }

    const feedback = $("reflexFeedbackBox");
    const mainBtnText = $("reflexActionMainText");
    if (!feedback) return;
    feedback.hidden = false;

    if (isReflexMatch(userInput, reflexCurrentItem)) {
      reflexState = "answered_correct";
      reflexExp += 10;
      saveReflexExp();
      recordStudyProgress();
      reflexCombo += 1;
      updateReflexComboUI();
      playReflexAudio();
      if (mainBtnText) mainBtnText.textContent = "Câu tiếp (Enter) →";

      const kwHtml = Array.isArray(reflexCurrentItem.keywords) && reflexCurrentItem.keywords.length
        ? `<div class="fb-keywords">${reflexCurrentItem.keywords.map((kw) => `<span class="fb-kw-item"><strong>${escapeHtml(kw.word)}</strong> (${escapeHtml(kw.pinyin)}): ${escapeHtml(kw.meaning || "")}</span>`).join("")}</div>`
        : "";
      const meaningReveal = reflexMode === "dictation"
        ? `<div class="fb-user-row">Nghĩa: <strong>${escapeHtml(getMeaning(reflexCurrentItem))}</strong></div>`
        : "";

      feedback.innerHTML = `
        <div class="fb-box fb-box--ok">
          <div class="fb-head">
            <span>✓ Chính xác! (+10 Điểm)</span>
            <span class="fb-tip">Nhấn Enter để qua câu</span>
          </div>
          <div class="fb-answer-hanzi">${escapeHtml(reflexCurrentItem.hanzi)}</div>
          <div class="fb-answer-pinyin">${escapeHtml(reflexCurrentItem.pinyin)}</div>
          ${meaningReveal}
          ${kwHtml}
        </div>
      `;
      input?.focus();
    } else {
      reflexState = "answered_incorrect";
      reflexCombo = 0;
      updateReflexComboUI();
      if (mainBtnText) mainBtnText.textContent = "Kiểm tra (Enter)";

      feedback.innerHTML = `
        <div class="fb-box fb-box--err">
          <div class="fb-head">
            <span>Chưa chính xác (Chuỗi đúng về 0)</span>
          </div>
          <div class="fb-user-row">Bạn đã nhập: <span class="fb-user-val">${escapeHtml(userInput)}</span></div>
          <div class="fb-answer-hanzi">${escapeHtml(reflexCurrentItem.hanzi)}</div>
          <div class="fb-answer-pinyin">${escapeHtml(reflexCurrentItem.pinyin)}</div>
          <div class="fb-actions">
            <button type="button" class="btn-secondary" data-fb-action="listen">${icon("volume-2")}<span>Nghe chuẩn</span></button>
            <button type="button" class="btn-secondary" data-fb-action="retry">${icon("rotate-ccw")}<span>Thử lại</span></button>
            <button type="button" class="btn-primary" data-fb-action="next"><span>Câu tiếp theo</span>${icon("arrow-right")}</button>
          </div>
        </div>
      `;
    }
  }

  function retryReflexQuestion() {
    reflexState = "answering";
    const feedback = $("reflexFeedbackBox");
    const input = $("reflexInput");
    const mainBtnText = $("reflexActionMainText");

    if (feedback) {
      feedback.hidden = true;
      feedback.innerHTML = "";
    }
    if (input) {
      input.value = "";
      input.focus();
    }
    if (mainBtnText) mainBtnText.textContent = "Kiểm tra (Enter)";
  }

  function handleReflexHint() {
    if (!reflexCurrentItem) return;
    const hintBox = $("reflexHintBox");
    const hintTitle = $("reflexHintTitle");
    const hintContent = $("reflexHintContent");
    const hintBtn = $("reflexHintBtn");
    if (!hintBox || !hintTitle || !hintContent || !hintBtn) return;

    if (reflexHintStep === 0) {
      reflexHintStep = 1;
      hintBox.hidden = false;
      hintTitle.textContent = "Gợi ý từ khóa & khởi đầu câu:";

      const kws = Array.isArray(reflexCurrentItem.keywords) ? reflexCurrentItem.keywords : [];
      const kwPart = kws.length
        ? `<div><strong>Từ khóa:</strong> ${kws.map((k) => `${escapeHtml(k.word)} (${escapeHtml(k.pinyin)}: ${escapeHtml(k.meaning)})`).join(" · ")}</div>`
        : "";
      const prefixHanzi = escapeHtml((reflexCurrentItem.hanzi || "").slice(0, 3));
      const prefixPinyin = escapeHtml((reflexCurrentItem.pinyin || "").split(" ").slice(0, 3).join(" "));

      hintContent.innerHTML = `${kwPart}<div><strong>Khởi đầu:</strong> ${prefixHanzi}... (${prefixPinyin}...)</div>`;
      hintBtn.innerHTML = `${icon("lightbulb")}<span>Xem đáp án</span>`;
    } else if (reflexHintStep === 1) {
      reflexHintStep = 2;
      hintBox.hidden = false;
      hintTitle.textContent = "Đáp án chuẩn:";
      hintContent.innerHTML = `<div class="fb-answer-hanzi">${escapeHtml(reflexCurrentItem.hanzi)}</div><div class="fb-answer-pinyin">${escapeHtml(reflexCurrentItem.pinyin)}</div>`;
      hintBtn.innerHTML = `${icon("lightbulb")}<span>Ẩn gợi ý</span>`;
    } else {
      reflexHintStep = 0;
      hintBox.hidden = true;
      hintBtn.innerHTML = `${icon("lightbulb")}<span>Gợi ý</span>`;
    }
  }

  function nextReflexQuestion() {
    if (reflexCurrentIndex + 1 < reflexSessionItems.length) {
      loadReflexQuestion(reflexCurrentIndex + 1);
      return;
    }

    const feedback = $("reflexFeedbackBox");
    if (feedback) {
      feedback.hidden = false;
      feedback.innerHTML = `
        <div class="fb-box fb-box--done">
          <div class="fb-answer-hanzi">Hoàn thành bài luyện phản xạ!</div>
          <p class="zen-situation">Tổng điểm tích lũy hiện tại: <strong>${reflexExp} Điểm</strong></p>
          <div class="fb-actions fb-actions--center">
            <button type="button" class="btn-primary" data-fb-action="restart">Luyện lại vòng mới</button>
            <button type="button" class="btn-secondary" data-fb-action="exit">Về danh sách bài học</button>
          </div>
        </div>
      `;
    }
  }

  // --- PWA INSTALL ---
  function openPwaModal() {
    const modal = $("pwaModalOverlay");
    if (!modal) return;
    modal.hidden = false;
    requestAnimationFrame(() => modal.classList.add("is-open"));
  }

  function closePwaModal() {
    const modal = $("pwaModalOverlay");
    if (!modal) return;
    modal.classList.remove("is-open");
    setTimeout(() => {
      modal.hidden = true;
    }, 220);
  }

  function installPWA() {
    if (deferredInstallPrompt) {
      deferredInstallPrompt.prompt();
      deferredInstallPrompt.userChoice.then(() => {
        deferredInstallPrompt = null;
        $("pwaInstallBtn")?.classList.remove("is-ready");
      });
    } else {
      openPwaModal();
    }
  }

  // --- BOOTSTRAP & EVENTS ---
  function hydrateStaticElements() {
    document.querySelectorAll("[data-icon]").forEach((el) => {
      el.innerHTML = icon(el.dataset.icon);
    });
    if ($("clearSearchBtn")) $("clearSearchBtn").innerHTML = icon("x");
    if ($("reflexSettingsToggle")) $("reflexSettingsToggle").innerHTML = icon("sliders");
    if ($("reflexCloseBtn")) $("reflexCloseBtn").innerHTML = icon("x");
    if ($("reflexSpeakBtn")) $("reflexSpeakBtn").innerHTML = `${icon("volume-2")}<span>Nghe câu mẫu</span>`;
    if ($("reflexHintBtn")) $("reflexHintBtn").innerHTML = `${icon("lightbulb")}<span>Gợi ý</span>`;
    if ($("reflexSubmitBtn")) $("reflexSubmitBtn").innerHTML = icon("send");
    if ($("reflexPrevBtn")) $("reflexPrevBtn").innerHTML = `${icon("arrow-left")}<span>Lùi lại</span>`;
    if ($("reflexBackLink")) $("reflexBackLink").innerHTML = `${icon("chevron-left")}<span>Quay lại danh sách bài học</span>`;
    if ($("stickyCloseBtn")) $("stickyCloseBtn").innerHTML = icon("x");
    if ($("stickyPrevBtn")) $("stickyPrevBtn").innerHTML = icon("skip-back");
    if ($("stickyNextBtn")) $("stickyNextBtn").innerHTML = icon("skip-forward");
    if ($("closeSheetBtn")) $("closeSheetBtn").innerHTML = icon("x");
    if ($("closePwaModalBtn")) $("closePwaModalBtn").innerHTML = icon("x");

    const isStandalone =
      window.matchMedia("(display-mode: standalone)").matches || window.navigator.standalone === true;
    if (isStandalone && $("pwaInstallBtn")) {
      $("pwaInstallBtn").hidden = true;
    }
  }

  function bindEvents() {
    document.addEventListener("touchstart", unlockMobileTTS, { once: true, passive: true });
    document.addEventListener("click", unlockMobileTTS, { once: true, passive: true });

    if ("speechSynthesis" in window) {
      window.speechSynthesis.onvoiceschanged = populateReflexVoices;
    }

    window.addEventListener("beforeinstallprompt", (e) => {
      e.preventDefault();
      deferredInstallPrompt = e;
      $("pwaInstallBtn")?.classList.add("is-ready");
    });

    // Search
    const searchInput = $("searchInput");
    const clearBtn = $("clearSearchBtn");
    searchInput?.addEventListener("input", (e) => {
      searchQuery = e.target.value;
      if (clearBtn) clearBtn.hidden = searchQuery.trim() === "";
      renderCards();
    });
    clearBtn?.addEventListener("click", () => {
      if (searchInput) searchInput.value = "";
      searchQuery = "";
      clearBtn.hidden = true;
      renderCards();
      searchInput?.focus();
    });

    // Header & Bottom Nav controls
    $("speedToggleBtn")?.addEventListener("click", toggleSpeed);
    $("toggleHidePinyinBtn")?.addEventListener("click", () => toggleActiveRecall("pinyin"));
    $("toggleHideMeaningBtn")?.addEventListener("click", () => toggleActiveRecall("meaning"));
    $("navPinyinBtn")?.addEventListener("click", () => toggleActiveRecall("pinyin"));
    $("navMeaningBtn")?.addEventListener("click", () => toggleActiveRecall("meaning"));

    $("handsFreeHeaderBtn")?.addEventListener("click", toggleHandsFree);
    $("navHandsFreeBtn")?.addEventListener("click", toggleHandsFree);
    $("quizModeBtn")?.addEventListener("click", toggleReflexMode);
    $("navReflexBtn")?.addEventListener("click", toggleReflexMode);
    $("pwaInstallBtn")?.addEventListener("click", installPWA);

    // Category tabs & Bottom sheet
    $("categoryTabs")?.addEventListener("click", (e) => {
      const btn = e.target.closest("[data-cat-id]");
      if (btn) selectCategory(btn.dataset.catId);
    });
    $("categorySheetList")?.addEventListener("click", (e) => {
      const btn = e.target.closest("[data-cat-id]");
      if (btn) selectCategory(btn.dataset.catId, true);
    });
    $("currentCategoryBadgeMobile")?.addEventListener("click", openCategoryBottomSheet);
    $("navCategoryBtn")?.addEventListener("click", () => {
      if (isCategorySheetOpen) closeCategoryBottomSheet();
      else openCategoryBottomSheet();
    });
    $("categorySheetOverlay")?.addEventListener("click", closeCategoryBottomSheet);
    $("closeSheetBtn")?.addEventListener("click", closeCategoryBottomSheet);

    // Cards Grid Delegation
    $("cardsGrid")?.addEventListener("click", (e) => {
      const kwTrigger = e.target.closest("[data-kw-idx]");
      if (kwTrigger) {
        e.stopPropagation();
        const cardEl = kwTrigger.closest(".study-card");
        if (cardEl) toggleKeywordDef(cardEl, Number(kwTrigger.dataset.kwIdx));
        return;
      }

      const actionBtn = e.target.closest("[data-action]");
      if (actionBtn) {
        const cardEl = actionBtn.closest(".study-card");
        if (!cardEl) return;
        const id = cardEl.dataset.id;
        if (actionBtn.dataset.action === "status") {
          toggleCardStatus(id, actionBtn.dataset.status);
        } else if (actionBtn.dataset.action === "speak") {
          playCardAudio(id, actionBtn.dataset.rate ? Number(actionBtn.dataset.rate) : undefined);
        }
        return;
      }

      const blurEl = e.target.closest(".blur-recall");
      if (blurEl) blurEl.classList.toggle("revealed");
    });

    // Close open keyword definition when clicking outside
    document.addEventListener("click", (e) => {
      if (!e.target.closest(".kw-inline, .kw-chip, .kw-definition")) {
        closeAllKeywordDefs();
      }
    });

    // Hands-Free Dock controls
    $("stickyCloseBtn")?.addEventListener("click", toggleHandsFree);
    $("stickyPrevBtn")?.addEventListener("click", () => stepHandsFree(-1));
    $("stickyNextBtn")?.addEventListener("click", () => stepHandsFree(1));
    $("stickyPlayPauseBtn")?.addEventListener("click", handsFreeTogglePlay);
    $("stickyModeBtn")?.addEventListener("click", toggleHandsFreeBilingual);
    document.querySelectorAll("[data-repeat]").forEach((btn) => {
      btn.addEventListener("click", () => setHandsFreeRepeat(Number(btn.dataset.repeat)));
    });

    // Reflex Zen Card controls
    $("reflexCloseBtn")?.addEventListener("click", toggleReflexMode);
    $("reflexBackLink")?.addEventListener("click", toggleReflexMode);
    $("reflexSpeakBtn")?.addEventListener("click", () => playReflexAudio());
    $("reflexSpeakSlowBtn")?.addEventListener("click", () => playReflexAudio(0.65));
    $("reflexStarBtn")?.addEventListener("click", () => {
      if (!reflexCurrentItem) return;
      toggleCardStatus(reflexCurrentItem.id, "review");
      syncReflexStarButton();
    });
    $("reflexModeToggleBtn")?.addEventListener("click", (e) => {
      reflexMode = reflexMode === "vi_zh" ? "dictation" : "vi_zh";
      const btn = e.currentTarget;
      btn.textContent = reflexMode === "dictation" ? "Nghe viết" : "Việt → Trung";
      btn.classList.toggle("is-dictation", reflexMode === "dictation");
      loadReflexQuestion(reflexCurrentIndex);
    });
    $("reflexHintBtn")?.addEventListener("click", handleReflexHint);
    updateStreakUI();
    $("reflexSubmitBtn")?.addEventListener("click", checkReflexAnswer);
    $("reflexActionMainBtn")?.addEventListener("click", checkReflexAnswer);
    $("reflexPrevBtn")?.addEventListener("click", () => {
      if (reflexCurrentIndex > 0) loadReflexQuestion(reflexCurrentIndex - 1);
    });
    $("reflexSettingsToggle")?.addEventListener("click", () => {
      const panel = $("reflexAudioSettings");
      const btn = $("reflexSettingsToggle");
      if (!panel || !btn) return;
      panel.hidden = !panel.hidden;
      btn.setAttribute("aria-expanded", String(!panel.hidden));
    });
    $("reflexRateRange")?.addEventListener("input", (e) => {
      reflexSpeechRate = parseFloat(e.target.value) || 1.0;
      const label = $("reflexRateLabel");
      if (label) label.textContent = `${reflexSpeechRate.toFixed(1)}x`;
    });
    $("reflexFeedbackBox")?.addEventListener("click", (e) => {
      const btn = e.target.closest("[data-fb-action]");
      if (!btn) return;
      const act = btn.dataset.fbAction;
      if (act === "listen") playReflexAudio();
      else if (act === "retry") retryReflexQuestion();
      else if (act === "next") nextReflexQuestion();
      else if (act === "restart") startReflexSession();
      else if (act === "exit") toggleReflexMode();
    });

    // Virtual keyboard & Enter handling in Reflex
    const reflexInput = $("reflexInput");
    if (reflexInput) {
      reflexInput.addEventListener("focus", () => {
        if (window.innerWidth >= 768) return;
        setTimeout(() => {
          const target = $("reflexSituationContainer")?.hidden ? $("reflexVietnameseText") : $("reflexSituationContainer");
          target?.scrollIntoView({ behavior: "smooth", block: "start" });
        }, 300);
      });
      if (window.visualViewport) {
        window.visualViewport.addEventListener("resize", () => {
          if (document.activeElement === reflexInput) {
            reflexInput.scrollIntoView({ behavior: "smooth", block: "center" });
          }
        });
      }
      reflexInput.addEventListener("input", () => {
        if (reflexState !== "answering" || !reflexCurrentItem) return;
        const val = reflexInput.value.trim();
        if (val && isReflexMatch(val, reflexCurrentItem)) {
          checkReflexAnswer();
        }
      });

      reflexInput.addEventListener("keydown", (e) => {
        if (e.key === "Enter") {
          e.preventDefault();
          checkReflexAnswer();
        }
      });
    }

    // PWA Modal & Escape key
    $("closePwaModalBtn")?.addEventListener("click", closePwaModal);
    $("confirmPwaModalBtn")?.addEventListener("click", closePwaModal);
    $("pwaModalOverlay")?.addEventListener("click", (e) => {
      if (e.target === $("pwaModalOverlay")) closePwaModal();
    });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") {
        if (isCategorySheetOpen) closeCategoryBottomSheet();
        if (!$("pwaModalOverlay")?.hidden) closePwaModal();
      }
    });
  }

  window.addEventListener("DOMContentLoaded", async () => {
    if ("serviceWorker" in navigator && window.location.protocol.startsWith("http")) {
      navigator.serviceWorker.register("sw.js").catch(() => {});
    }

    if (window.location.protocol.startsWith("http")) {
      try {
        const res = await fetch("data/sentences.json");
        if (res.ok) {
          const data = await res.json();
          if (data?.items?.length) window.FACTORY_DATA = data;
        }
      } catch {}
    }

    hydrateStaticElements();
    loadProgress();
    loadReflexExp();
    renderCategoryTabs();
    renderCards();
    bindEvents();
  });
})();
