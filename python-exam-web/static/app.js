(() => {
  "use strict";

  const STORAGE_KEY = "pyarena_v3_ippa233277";
  const LETTERS = ["A", "B", "C", "D"];

  const GENERIC_TEMPLATES = {
    abc: `from abc import ABC, abstractmethod\n\nclass BaseModel(ABC):\n    def __init__(self, ma_id: str):\n        self._ma_id = ma_id\n\n    @property\n    def ma_id(self) -> str:\n        return self._ma_id\n\n    @abstractmethod\n    def tinh_gia_tri(self) -> float:\n        pass\n`,
    basic: `class Example:\n    def __init__(self, name: str, value: float):\n        self.name = name\n        self.value = value\n\n    def describe(self) -> str:\n        info = f"{self.name}: {self.value}"\n        print(info)\n        return info\n`,
  };

  const state = {
    topics: [],
    examGroups: {},
    examSpec: null,
    theoryChapters: [],
    questions: [],
    qMap: new Map(),
    traces: [],
    oopProblems: [],
    solutionsCache: {},

    activePillar: "theory", // "theory" | "practice"
    activeSubTab: "exam",   // "exam" | "mcq" | "oop" | "trace"

    activeChapterId: "ch01_intro_algo",
    theorySearch: "",
    theoryDone: {},

    activeProblemId: "delivery_fleet",
    leftTab: "desc",
    dockTab: "tests",
    selectedTestIdx: 0,
    editorFontSize: 14,
    cmEditor: null,
    cmRequested: false,
    oopCodes: {},
    oopScratch: {},
    oopGrades: {},
    oopHistory: {},

    activeTraceId: 1,
    traceTopicFilter: "all",
    traceInputs: {},
    traceResults: {},

    mcqOrder: [],
    mcqGroupFilter: "all",
    mcqTopicFilter: "all",
    mcqDiffFilter: "all",
    mcqStatusFilter: "all",
    mcqSearch: "",
    mcqViewMode: "single",
    currentMcqId: 1,
    mcqAnswers: {},
    mcqChecks: {},
    mcqFlags: {},

    examSession: null,
    examTimer: null,
    examResult: null,
    examHistory: [],
    examReviewFilter: "all",
  };

  const $ = (sel) => document.querySelector(sel);
  const el = (tag, cls, text) => {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text !== undefined && text !== null) n.textContent = String(text);
    return n;
  };
  const clearEl = (n) => { while (n && n.firstChild) n.removeChild(n.firstChild); };
  const announce = (msg) => { const l = $("#live-status"); if (l) l.textContent = msg; };

  function renderRichText(parent, str) {
    const parts = String(str).split(/(`[^`]+`)/g);
    parts.forEach((p) => {
      if (p.startsWith("`") && p.endsWith("`") && p.length > 2) {
        parent.appendChild(el("code", "", p.slice(1, -1)));
      } else {
        parent.appendChild(document.createTextNode(p));
      }
    });
  }

  // ==================== DEBOUNCED PERSISTENCE (ZERO TYPING LAG) ====================
  let saveTimer = null;
  function flushSave() {
    saveTimer = null;
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify({
        activePillar: state.activePillar,
        activeSubTab: state.activeSubTab,
        activeChapterId: state.activeChapterId,
        theoryDone: state.theoryDone,
        activeProblemId: state.activeProblemId,
        editorFontSize: state.editorFontSize,
        oopCodes: state.oopCodes,
        oopScratch: state.oopScratch,
        oopGrades: state.oopGrades,
        oopHistory: state.oopHistory,
        activeTraceId: state.activeTraceId,
        traceInputs: state.traceInputs,
        traceResults: state.traceResults,
        mcqOrder: state.mcqOrder,
        mcqViewMode: state.mcqViewMode,
        currentMcqId: state.currentMcqId,
        mcqAnswers: state.mcqAnswers,
        mcqChecks: state.mcqChecks,
        mcqFlags: state.mcqFlags,
        examHistory: state.examHistory,
      }));
      const ind = $("#save-indicator");
      if (ind) ind.textContent = "Đã lưu";
    } catch (_) {}
  }
  function saveState(immediate = false) {
    const ind = $("#save-indicator");
    if (ind && !immediate) ind.textContent = "Đang lưu...";
    if (saveTimer) clearTimeout(saveTimer);
    if (immediate) flushSave();
    else saveTimer = setTimeout(flushSave, 400);
  }
  window.addEventListener("pagehide", () => { if (saveTimer) flushSave(); });

  function loadState() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) return;
      const d = JSON.parse(raw);
      if (!d || typeof d !== "object") return;
      if (d.activePillar === "theory" || d.activePillar === "practice") state.activePillar = d.activePillar;
      if (["exam", "mcq", "oop", "trace"].includes(d.activeSubTab)) state.activeSubTab = d.activeSubTab;
      if (typeof d.activeChapterId === "string") state.activeChapterId = d.activeChapterId;
      if (d.theoryDone && typeof d.theoryDone === "object") state.theoryDone = d.theoryDone;
      if (typeof d.activeProblemId === "string") state.activeProblemId = d.activeProblemId;
      if (typeof d.editorFontSize === "number") state.editorFontSize = d.editorFontSize;
      if (d.oopCodes) state.oopCodes = d.oopCodes;
      if (d.oopScratch) state.oopScratch = d.oopScratch;
      if (d.oopGrades) state.oopGrades = d.oopGrades;
      if (d.oopHistory) state.oopHistory = d.oopHistory;
      if (typeof d.activeTraceId === "number") state.activeTraceId = d.activeTraceId;
      if (d.traceInputs) state.traceInputs = d.traceInputs;
      if (d.traceResults) state.traceResults = d.traceResults;
      if (Array.isArray(d.mcqOrder)) state.mcqOrder = d.mcqOrder;
      if (d.mcqViewMode === "single" || d.mcqViewMode === "all") state.mcqViewMode = d.mcqViewMode;
      if (typeof d.currentMcqId === "number") state.currentMcqId = d.currentMcqId;
      if (d.mcqAnswers) state.mcqAnswers = d.mcqAnswers;
      if (d.mcqChecks) state.mcqChecks = d.mcqChecks;
      if (d.mcqFlags) state.mcqFlags = d.mcqFlags;
      if (Array.isArray(d.examHistory)) state.examHistory = d.examHistory;
    } catch (_) {}
  }

  // ==================== THEME ====================
  const colorMeta = document.querySelector('meta[name="color-scheme"]');
  const darkMedia = window.matchMedia("(prefers-color-scheme: dark)");
  const getRenderedScheme = () => {
    const c = colorMeta ? colorMeta.content : "light dark";
    return c === "dark" || c === "light" ? c : (darkMedia.matches ? "dark" : "light");
  };
  function syncEditorTheme() {
    if (state.cmEditor) state.cmEditor.setOption("theme", getRenderedScheme() === "dark" ? "material-darker" : "default");
  }
  function toggleTheme() {
    const target = getRenderedScheme() === "dark" ? "light" : "dark";
    const sys = darkMedia.matches ? "dark" : "light";
    try {
      if (target === sys) { localStorage.removeItem("color-scheme"); colorMeta.content = "light dark"; }
      else { localStorage.setItem("color-scheme", target); colorMeta.content = target; }
    } catch (_) { colorMeta.content = target; }
    syncEditorTheme();
  }
  darkMedia.addEventListener("change", syncEditorTheme);

  // ==================== DIALOG FALLBACK ====================
  function setupDialogFallbacks() {
    if (!("closedBy" in HTMLDialogElement.prototype)) {
      const out = (e, d) => {
        const r = d.getBoundingClientRect();
        return e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom;
      };
      document.querySelectorAll('dialog[closedby="any"]').forEach((d) => {
        let down = false;
        d.addEventListener("pointerdown", (e) => { down = out(e, d); });
        d.addEventListener("pointerup", (e) => { if (down && out(e, d)) d.close(""); });
      });
    }
  }

  // ==================== PILLAR & SUB-TAB NAVIGATION ====================
  function updateTopStatusPills() {
    const thTotal = state.theoryChapters.length || 10;
    const thDone = state.theoryChapters.filter((c) => state.theoryDone[c.id]).length;
    $("#pill-theory-done").textContent = `LT: ${thDone}/${thTotal}`;

    const mcqTotal = state.questions.length || 220;
    const mcqOk = Object.values(state.mcqChecks).filter((c) => c && c.correct).length;
    $("#pill-mcq-done").textContent = `TN: ${mcqOk}/${mcqTotal}`;
    $("#chip-mcq-total").textContent = `${mcqTotal} câu`;

    const oopTotal = state.oopProblems.length || 6;
    const ac = state.oopProblems.filter((p) => {
      const g = state.oopGrades[p.id];
      return g && g.total_score >= g.max_score && g.max_score > 0;
    }).length;
    $("#pill-oop-ac").textContent = `OOP: ${ac}/${oopTotal}`;
  }

  function switchPillar(name) {
    state.activePillar = name;
    const isTheory = name === "theory";
    $("#pillar-theory").classList.toggle("active", isTheory);
    $("#pillar-theory").setAttribute("aria-selected", String(isTheory));
    $("#pillar-practice").classList.toggle("active", !isTheory);
    $("#pillar-practice").setAttribute("aria-selected", String(!isTheory));
    $("#panel-theory").hidden = !isTheory;
    $("#panel-practice").hidden = isTheory;
    $("#quick-theory-btn").hidden = isTheory;
    if (!isTheory) {
      switchSubTab(state.activeSubTab, false);
    }
    saveState();
  }

  function switchSubTab(name, persist = true) {
    state.activeSubTab = name;
    const list = [
      { id: "exam", btn: "#sub-exam", view: "#view-exam" },
      { id: "mcq", btn: "#sub-mcq", view: "#view-mcq" },
      { id: "oop", btn: "#sub-oop", view: "#view-oop" },
      { id: "trace", btn: "#sub-trace", view: "#view-trace" },
    ];
    for (const item of list) {
      const on = item.id === name;
      $(item.btn).classList.toggle("active", on);
      $(item.btn).setAttribute("aria-selected", String(on));
      $(item.view).hidden = !on;
    }
    if (name === "oop") {
      loadCodeMirrorLazy();
      if (state.cmEditor) setTimeout(() => state.cmEditor.refresh(), 20);
    }
    if (persist) saveState();
  }

  // ==================== BÊN 1: LÝ THUYẾT CÔ THỂ ====================
  function renderDiagramInto(container, d) {
    const card = el("figure", "diagram-card");
    if (d.type === "svg" && window.PYARENA_SVGS && window.PYARENA_SVGS[d.id]) {
      const wrap = el("div");
      wrap.innerHTML = window.PYARENA_SVGS[d.id];
      card.appendChild(wrap);
    } else if (d.type === "image" && d.src) {
      const img = el("img", "diagram-img");
      img.src = d.src;
      img.alt = d.caption || "Hình minh họa biểu đồ Matplotlib";
      if (d.width) img.width = d.width;
      if (d.height) img.height = d.height;
      img.loading = "lazy";
      img.decoding = "async";
      card.appendChild(img);
    }
    if (d.caption) card.appendChild(el("figcaption", "diagram-caption", d.caption));
    container.appendChild(card);
  }

  function buildTheoryContentInto(container, ch, includeInteractive = true) {
    clearEl(container);

    // Diagrams & Illustrations
    (ch.diagrams || []).forEach((d) => renderDiagramInto(container, d));

    // Knowledge sections
    (ch.sections || []).forEach((sec) => {
      const box = el("section", "th-section");
      box.appendChild(el("h2", "", sec.heading));
      if (sec.bullets && sec.bullets.length) {
        const ul = el("ul", "th-bullets");
        sec.bullets.forEach((b) => {
          const li = el("li");
          renderRichText(li, b);
          ul.appendChild(li);
        });
        box.appendChild(ul);
      }
      if (sec.table) {
        const tw = el("div", "table-wrap");
        const tbl = el("table", "spec-table");
        const thead = el("thead");
        const hr = el("tr");
        sec.table.headers.forEach((h) => { const th = el("th", "", h); th.scope = "col"; hr.appendChild(th); });
        thead.appendChild(hr);
        tbl.appendChild(thead);
        const tbody = el("tbody");
        sec.table.rows.forEach((r) => {
          const tr = el("tr");
          r.forEach((cell) => { const td = el("td"); renderRichText(td, cell); tr.appendChild(td); });
          tbody.appendChild(tr);
        });
        tbl.appendChild(tbody);
        tw.appendChild(tbl);
        box.appendChild(tw);
      }
      container.appendChild(box);
    });

    // Runnable Code Examples
    (ch.examples || []).forEach((ex) => {
      const card = el("div", "example-card");
      const head = el("div", "example-head");
      head.appendChild(el("span", "example-title", ex.title));
      const outBox = el("div", "example-out", `Output mẫu:\n${ex.expected_output}`);
      if (includeInteractive && ex.runnable) {
        const runBtn = el("button", "btn-dark btn-sm", "▶ Chạy thật trên Sandbox");
        runBtn.type = "button";
        runBtn.addEventListener("click", async () => {
          runBtn.disabled = true;
          outBox.textContent = "Đang chạy Python Sandbox...";
          try {
            const res = await fetch("/api/run", {
              method: "POST",
              headers: { "Content-Type": "application/json" },
              body: JSON.stringify({ code: ex.code }),
            });
            const data = await res.json().catch(() => ({}));
            if (res.ok && data.ok) {
              outBox.textContent = `Output thật (${data.duration_ms} ms):\n${data.stdout || "(Không có stdout)"}`;
            } else {
              outBox.textContent = data.error || "Lỗi thực thi Sandbox.";
            }
          } catch (_) {
            outBox.textContent = `Output mẫu:\n${ex.expected_output}`;
          } finally {
            runBtn.disabled = false;
          }
        });
        head.appendChild(runBtn);
      }
      card.appendChild(head);
      const pre = el("pre", "code-pre scroller");
      pre.appendChild(el("code", "", ex.code));
      card.appendChild(pre);
      card.appendChild(outBox);
      if (ex.note) {
        const note = el("p", "example-note");
        renderRichText(note, `💡 ${ex.note}`);
        card.appendChild(note);
      }
      container.appendChild(card);
    });

    // Exam Pitfalls
    if (ch.pitfalls && ch.pitfalls.length) {
      const pf = el("div", "pitfall-box");
      pf.appendChild(el("h3", "", "⚠ Bẫy kinh điển hay ra thi"));
      const ul = el("ul", "pitfall-list");
      ch.pitfalls.forEach((p) => { const li = el("li"); renderRichText(li, p); ul.appendChild(li); });
      pf.appendChild(ul);
      container.appendChild(pf);
    }

    // Mini Quick-Check (0ms client-side!)
    if (includeInteractive && ch.quick_check && ch.quick_check.length) {
      const qc = el("div", "qc-box");
      qc.appendChild(el("h3", "", "✓ Tự kiểm tra nhanh cuối chương"));
      ch.quick_check.forEach((item, idx) => {
        const box = el("div", "qc-item");
        const qP = el("div", "", `Câu ${idx + 1}: `);
        qP.style.fontWeight = "700";
        renderRichText(qP, item.q);
        box.appendChild(qP);
        const optsWrap = el("div", "qc-opts");
        const fb = el("div", "explanation-box");
        fb.hidden = true;
        item.options.forEach((optText, oIdx) => {
          const b = el("button", "qc-opt", `${LETTERS[oIdx]}. ${optText}`);
          b.type = "button";
          b.addEventListener("click", () => {
            optsWrap.querySelectorAll(".qc-opt").forEach((x, xi) => {
              x.classList.remove("correct", "wrong");
              if (xi === item.answer) x.classList.add("correct");
              else if (xi === oIdx) x.classList.add("wrong");
            });
            fb.hidden = false;
            fb.textContent = (oIdx === item.answer ? "✓ Chính xác! " : `✕ Đáp án đúng là ${LETTERS[item.answer]}. `) + item.explain;
          });
          optsWrap.appendChild(b);
        });
        box.appendChild(optsWrap);
        box.appendChild(fb);
        qc.appendChild(box);
      });
      container.appendChild(qc);
    }
  }

  function renderTheoryToc() {
    const toc = $("#theory-toc");
    clearEl(toc);
    const q = state.theorySearch.trim().toLowerCase();
    state.theoryChapters.forEach((ch) => {
      if (q) {
        const hay = `${ch.code} ${ch.title} ${ch.summary} ${JSON.stringify(ch.sections)} ${JSON.stringify(ch.pitfalls)}`.toLowerCase();
        if (!hay.includes(q)) return;
      }
      const btn = el("button", `toc-btn${ch.id === state.activeChapterId ? " active" : ""}${state.theoryDone[ch.id] ? " done" : ""}`);
      btn.type = "button";
      btn.appendChild(el("span", "toc-code", state.theoryDone[ch.id] ? "✓" : ch.code));
      btn.appendChild(el("span", "toc-label", ch.short_title));
      btn.addEventListener("click", () => {
        state.activeChapterId = ch.id;
        saveState();
        renderTheoryView();
        window.scrollTo({ top: 0, behavior: "smooth" });
      });
      toc.appendChild(btn);
    });
  }

  function renderTheoryView() {
    renderTheoryToc();
    const idx = state.theoryChapters.findIndex((c) => c.id === state.activeChapterId);
    const ch = state.theoryChapters[idx >= 0 ? idx : 0];
    if (!ch) return;
    state.activeChapterId = ch.id;

    const badges = $("#th-badges");
    clearEl(badges);
    badges.appendChild(el("span", "pill-badge pill-blue", ch.code));
    badges.appendChild(el("span", "pill-badge pill-neutral", ch.slide_ref));
    badges.appendChild(el("span", "pill-badge pill-amber", ch.exam_weight));

    $("#th-title").textContent = ch.title;
    $("#th-summary").textContent = ch.summary;

    const done = Boolean(state.theoryDone[ch.id]);
    const doneBtn = $("#th-mark-done-btn");
    doneBtn.textContent = done ? "✓ Đã ôn xong" : "✓ Đánh dấu đã ôn";
    doneBtn.className = done ? "btn-green" : "btn-outline";

    $("#th-print-a4-btn").hidden = !ch.is_cheatsheet;
    $("#th-prev-btn").disabled = idx <= 0;
    $("#th-next-btn").disabled = idx >= state.theoryChapters.length - 1;

    buildTheoryContentInto($("#th-content"), ch, true);
    updateTopStatusPills();
  }

  // ==================== SHARED MCQ QUESTION MEDIA HELPER ====================
  function appendQuestionMedia(card, q) {
    if (q.image_url) {
      const m = el("div", "q-media");
      const img = el("img");
      img.src = q.image_url;
      img.alt = "Biểu đồ Matplotlib minh họa câu hỏi";
      img.loading = "lazy";
      img.decoding = "async";
      m.appendChild(img);
      card.appendChild(m);
    }
    if (q.svg_id && window.PYARENA_SVGS && window.PYARENA_SVGS[q.svg_id]) {
      const m = el("div", "q-media");
      m.innerHTML = window.PYARENA_SVGS[q.svg_id];
      card.appendChild(m);
    }
    if (q.code) {
      const pre = el("pre", "code-pre scroller");
      pre.setAttribute("role", "region");
      pre.tabIndex = 0;
      pre.appendChild(el("code", "", q.code));
      card.appendChild(pre);
    }
  }

  // ==================== SUB-VIEW 2: TRẮC NGHIỆM 220 CÂU (0ms ZERO-LAG) ====================
  function getOrderedMcqs() {
    if (state.mcqOrder.length === state.questions.length) {
      const list = state.mcqOrder.map((id) => state.qMap.get(id)).filter(Boolean);
      if (list.length === state.questions.length) return list;
    }
    return state.questions;
  }

  function getFilteredMcqs() {
    const kw = state.mcqSearch.trim().toLowerCase();
    return getOrderedMcqs().filter((q) => {
      if (state.mcqGroupFilter !== "all" && q.exam_group !== state.mcqGroupFilter) return false;
      if (state.mcqTopicFilter !== "all" && q.topic !== state.mcqTopicFilter) return false;
      if (state.mcqDiffFilter !== "all" && q.difficulty !== state.mcqDiffFilter) return false;
      if (state.mcqStatusFilter === "unanswered" && state.mcqAnswers[q.id] !== undefined) return false;
      if (state.mcqStatusFilter === "wrong") {
        const c = state.mcqChecks[q.id];
        if (!c || c.correct) return false;
      }
      if (state.mcqStatusFilter === "flagged" && !state.mcqFlags[q.id]) return false;
      if (kw) {
        const hay = `${q.question} ${q.code || ""} ${q.topic} ${q.options.join(" ")}`.toLowerCase();
        if (!hay.includes(kw)) return false;
      }
      return true;
    });
  }

  function updateMcqStatsOnly() {
    const total = state.questions.length || 220;
    const answered = Object.keys(state.mcqAnswers).length;
    const ok = Object.values(state.mcqChecks).filter((c) => c && c.correct).length;
    const wrong = Object.values(state.mcqChecks).filter((c) => c && !c.correct).length;
    const flags = Object.keys(state.mcqFlags).filter((k) => state.mcqFlags[k]).length;

    $("#mcq-correct-chip").textContent = `Đúng: ${ok}`;
    $("#mcq-wrong-chip").textContent = `Sai: ${wrong}`;
    $("#mcq-flag-count").textContent = `${flags} đánh dấu`;
    $("#mcq-progress").max = total;
    $("#mcq-progress").value = answered;
    $("#mcq-progress-label").textContent = `${answered} / ${total} câu`;
    updateTopStatusPills();
  }

  function syncGridCellClass(qid) {
    const cell = document.querySelector(`#mcq-grid button[data-qid="${qid}"]`);
    if (!cell) return;
    cell.className = "grid-cell";
    const chk = state.mcqChecks[qid];
    if (chk) cell.classList.add(chk.correct ? "ok" : "err");
    else if (state.mcqAnswers[qid] !== undefined) cell.classList.add("done");
    if (state.mcqFlags[qid]) cell.classList.add("flg");
    if (qid === state.currentMcqId) cell.classList.add("curr");
  }

  function buildPracticeMcqCard(q, indexNum, totalNum) {
    const card = el("article", "pane-card q-card");
    card.dataset.qid = String(q.id);
    const head = el("div", "q-head");
    const meta = el("div", "q-meta");
    meta.appendChild(el("span", "q-num", `Câu ${indexNum}/${totalNum} (#${q.id})`));
    meta.appendChild(el("span", "pill-badge pill-blue", q.topic));
    meta.appendChild(el("span", "pill-badge pill-amber", state.examGroups[q.exam_group] || q.exam_group));
    meta.appendChild(el("span", "pill-badge pill-neutral", q.difficulty));

    const flagged = Boolean(state.mcqFlags[q.id]);
    const flagBtn = el("button", `flag-btn${flagged ? " flagged" : ""}`, flagged ? "★ Đã đánh dấu" : "☆ Đánh dấu");
    flagBtn.type = "button";
    flagBtn.addEventListener("click", () => {
      if (state.mcqFlags[q.id]) delete state.mcqFlags[q.id];
      else state.mcqFlags[q.id] = true;
      flagBtn.classList.toggle("flagged", Boolean(state.mcqFlags[q.id]));
      flagBtn.textContent = state.mcqFlags[q.id] ? "★ Đã đánh dấu" : "☆ Đánh dấu";
      syncGridCellClass(q.id);
      updateMcqStatsOnly();
      saveState();
    });

    head.appendChild(meta);
    head.appendChild(flagBtn);
    card.appendChild(head);

    const qP = el("p", "q-text");
    renderRichText(qP, q.question);
    card.appendChild(qP);
    appendQuestionMedia(card, q);

    const opts = el("div", "options-group");
    const expBox = el("div", "explanation-box");
    const renderCardFeedback = () => {
      const sel = state.mcqAnswers[q.id];
      const chk = state.mcqChecks[q.id];
      opts.querySelectorAll(".option-btn").forEach((btn, idx) => {
        btn.classList.toggle("selected", sel === idx);
        btn.classList.remove("correct", "wrong");
        if (chk) {
          if (idx === chk.correct_answer) btn.classList.add("correct");
          else if (sel === idx && !chk.correct) btn.classList.add("wrong");
        }
      });
      if (chk) {
        expBox.hidden = false;
        clearEl(expBox);
        expBox.appendChild(el("strong", "", chk.correct
          ? `✓ Chính xác (${LETTERS[chk.correct_answer]}). `
          : `✕ Chưa đúng — Đáp án đúng: ${LETTERS[chk.correct_answer]}. `));
        renderRichText(expBox, chk.explanation);
      } else {
        expBox.hidden = true;
      }
    };

    q.options.forEach((txt, idx) => {
      const btn = el("button", "option-btn");
      btn.type = "button";
      btn.appendChild(el("span", "option-letter", LETTERS[idx]));
      const span = el("span");
      renderRichText(span, txt);
      btn.appendChild(span);
      btn.addEventListener("click", () => {
        // 0ms instant check directly on client — ZERO network lag!
        const prevCurr = state.currentMcqId;
        state.mcqAnswers[q.id] = idx;
        state.currentMcqId = q.id;
        state.mcqChecks[q.id] = {
          correct: idx === q.answer,
          correct_answer: q.answer,
          explanation: q.explanation,
        };
        renderCardFeedback();
        if (prevCurr !== q.id) syncGridCellClass(prevCurr);
        syncGridCellClass(q.id);
        updateMcqStatsOnly();
        saveState();
      });
      opts.appendChild(btn);
    });
    card.appendChild(opts);
    card.appendChild(expBox);
    renderCardFeedback();
    return card;
  }

  function renderMcqPractice() {
    updateMcqStatsOnly();
    const filtered = getFilteredMcqs();
    $("#mcq-filtered-count").textContent = String(filtered.length);

    const grid = $("#mcq-grid");
    clearEl(grid);
    const frag = document.createDocumentFragment();
    filtered.forEach((q, idx) => {
      const cell = el("button", "grid-cell", String(idx + 1));
      cell.type = "button";
      cell.dataset.qid = String(q.id);
      const chk = state.mcqChecks[q.id];
      if (chk) cell.classList.add(chk.correct ? "ok" : "err");
      else if (state.mcqAnswers[q.id] !== undefined) cell.classList.add("done");
      if (state.mcqFlags[q.id]) cell.classList.add("flg");
      if (q.id === state.currentMcqId) cell.classList.add("curr");
      cell.addEventListener("click", () => {
        state.currentMcqId = q.id;
        saveState();
        if (state.mcqViewMode === "all") {
          const target = document.querySelector(`#mcq-cards-host article[data-qid="${q.id}"]`);
          if (target) target.scrollIntoView({ behavior: "smooth", block: "center" });
          grid.querySelectorAll(".curr").forEach((c) => c.classList.remove("curr"));
          cell.classList.add("curr");
        } else {
          renderMcqPractice();
        }
      });
      frag.appendChild(cell);
    });
    grid.appendChild(frag);

    const host = $("#mcq-cards-host");
    clearEl(host);
    const pager = $("#mcq-pager");
    if (!filtered.length) {
      pager.hidden = true;
      host.appendChild(el("div", "pane-card q-card muted-text", "Không có câu hỏi nào khớp bộ lọc hiện tại."));
      return;
    }

    if (state.mcqViewMode === "single") {
      pager.hidden = false;
      let idx = filtered.findIndex((q) => q.id === state.currentMcqId);
      if (idx < 0) { idx = 0; state.currentMcqId = filtered[0].id; syncGridCellClass(state.currentMcqId); }
      host.appendChild(buildPracticeMcqCard(filtered[idx], idx + 1, filtered.length));
      $("#mcq-prev-btn").disabled = idx <= 0;
      $("#mcq-next-btn").disabled = idx >= filtered.length - 1;
    } else {
      pager.hidden = true;
      const listFrag = document.createDocumentFragment();
      filtered.forEach((q, i) => listFrag.appendChild(buildPracticeMcqCard(q, i + 1, filtered.length)));
      host.appendChild(listFrag);
    }
  }

  function movePracticeMcq(delta) {
    const f = getFilteredMcqs();
    if (!f.length) return;
    const idx = f.findIndex((q) => q.id === state.currentMcqId);
    const next = Math.min(f.length - 1, Math.max(0, (idx < 0 ? 0 : idx) + delta));
    state.currentMcqId = f[next].id;
    saveState();
    renderMcqPractice();
  }

  // ==================== SUB-VIEW 1: THI THỬ 75P (40 TN 7Đ + 1 OOP 3Đ) ====================
  function generateLocalMockExam(oopId) {
    const shuffle = (arr) => {
      const a = arr.slice();
      for (let i = a.length - 1; i > 0; i -= 1) {
        const j = Math.floor(Math.random() * (i + 1));
        [a[i], a[j]] = [a[j], a[i]];
      }
      return a;
    };
    const used = new Set();
    const pick = (pool, n) => {
      const chosen = shuffle(pool.filter((q) => !used.has(q.id))).slice(0, n);
      chosen.forEach((q) => used.add(q.id));
      return chosen;
    };
    const byG = (g) => state.questions.filter((q) => q.exam_group === g);
    const selected = [
      ...pick(byG("theory_basic"), 15),
      ...pick(byG("theory_pkg"), 5),
      ...pick(byG("prac_output"), 6),
      ...pick(byG("prac_chart"), 2),
      ...pick(byG("prac_fill"), 6),
      ...pick(byG("prac_error"), 6),
    ];
    if (selected.length < 40) selected.push(...pick(state.questions, 40 - selected.length));
    const oop = (oopId && oopId !== "random" ? state.oopProblems.find((p) => p.id === oopId) : null)
      || state.oopProblems[Math.floor(Math.random() * state.oopProblems.length)];
    return { duration_minutes: 75, question_ids: selected.slice(0, 40).map((q) => q.id), oop_problem_id: oop.id };
  }

  function renderExamLobby() {
    $("#exam-lobby").hidden = false;
    $("#exam-active").hidden = true;
    $("#exam-result").hidden = true;
    const list = $("#exam-history-list");
    clearEl(list);
    if (!state.examHistory.length) {
      list.appendChild(el("p", "muted-text", "Bạn chưa hoàn thành bài thi thử 75p nào."));
      return;
    }
    state.examHistory.slice().reverse().forEach((h) => {
      const row = el("div", "history-row");
      const left = el("div");
      left.appendChild(el("span", `pill-badge ${h.combined >= 7 ? "pill-green" : "pill-amber"}`, `Tổng: ${h.combined}/10đ`));
      left.appendChild(document.createTextNode(` · TN: ${h.mcq_correct}/${h.mcq_total} (${h.mcq_score_7}/7đ) · OOP (${h.oop_tag}): ${h.oop_score_3}/3đ · ${h.time}`));
      row.appendChild(left);
      list.appendChild(row);
    });
  }

  async function startNewMockExam() {
    const picker = $("#exam-oop-picker").value;
    let data = null;
    try {
      const res = await fetch("/api/exam/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ oop_problem_id: picker }),
      });
      if (res.ok) data = await res.json();
    } catch (_) {}
    if (!data || !Array.isArray(data.question_ids)) data = generateLocalMockExam(picker);

    const oopProb = state.oopProblems.find((p) => p.id === data.oop_problem_id) || state.oopProblems[0];
    state.examSession = {
      questionIds: data.question_ids,
      oopProblem: oopProb,
      answers: {},
      code: oopProb.starter_code,
      remainingSec: (data.duration_minutes || 75) * 60,
      activePart: 1,
      curIdx: 0,
    };

    // Populate Part 2 OOP prompt once
    $("#ex-oop-title").textContent = oopProb.title;
    $("#ex-oop-summary").textContent = oopProb.summary;
    const th = $("#ex-oop-thead"); const tb = $("#ex-oop-tbody");
    clearEl(th); clearEl(tb);
    const hr = el("tr");
    oopProb.table_headers.forEach((h) => hr.appendChild(el("th", "", h)));
    th.appendChild(hr);
    oopProb.specs_table.forEach((r) => {
      const tr = el("tr"); r.forEach((c) => tr.appendChild(el("td", "", c))); tb.appendChild(tr);
    });
    const reqs = $("#ex-oop-reqs"); clearEl(reqs);
    oopProb.requirements.forEach((r) => {
      const li = el("li"); li.appendChild(el("span", "req-part", r.part)); li.appendChild(document.createTextNode(r.text)); reqs.appendChild(li);
    });
    $("#ex-code-editor").value = state.examSession.code;
    $("#ex-console-out").textContent = "Nhấn Chạy thử nhanh để kiểm tra class của bạn...";

    $("#exam-lobby").hidden = true;
    $("#exam-result").hidden = true;
    $("#exam-active").hidden = false;

    if (state.examTimer) clearInterval(state.examTimer);
    updateExamTimerDisplay();
    state.examTimer = setInterval(() => {
      if (!state.examSession) return;
      state.examSession.remainingSec -= 1;
      updateExamTimerDisplay();
      if (state.examSession.remainingSec <= 0) submitActiveExam();
    }, 1000);

    renderActiveExam();
  }

  function updateExamTimerDisplay() {
    if (!state.examSession) return;
    const s = Math.max(0, state.examSession.remainingSec);
    const mm = String(Math.floor(s / 60)).padStart(2, "0");
    const ss = String(s % 60).padStart(2, "0");
    const tEl = $("#exam-timer");
    tEl.textContent = `${mm}:${ss}`;
    tEl.classList.toggle("urgent", s <= 300);
  }

  function renderActiveExam() {
    const ses = state.examSession;
    if (!ses) return;
    const doneCount = Object.keys(ses.answers).length;
    $("#exam-progress-text").textContent = `Trắc nghiệm: ${doneCount}/${ses.questionIds.length}`;
    $("#ex-part1-btn").classList.toggle("active", ses.activePart === 1);
    $("#ex-part2-btn").classList.toggle("active", ses.activePart === 2);
    $("#ex-part1-view").hidden = ses.activePart !== 1;
    $("#ex-part2-view").hidden = ses.activePart !== 2;

    if (ses.activePart !== 1) return;

    const grid = $("#ex-grid");
    clearEl(grid);
    ses.questionIds.forEach((qid, idx) => {
      const b = el("button", "grid-cell", String(idx + 1));
      b.type = "button";
      if (ses.answers[qid] !== undefined) b.classList.add("done");
      if (idx === ses.curIdx) b.classList.add("curr");
      b.addEventListener("click", () => { ses.curIdx = idx; renderActiveExam(); });
      grid.appendChild(b);
    });

    const qid = ses.questionIds[ses.curIdx];
    const q = state.qMap.get(qid);
    const host = $("#ex-q-card");
    clearEl(host);
    if (!q) return;

    const card = el("article", "pane-card q-card");
    const head = el("div", "q-head");
    const meta = el("div", "q-meta");
    meta.appendChild(el("span", "q-num", `Câu ${ses.curIdx + 1}/${ses.questionIds.length}`));
    meta.appendChild(el("span", "pill-badge pill-amber", state.examGroups[q.exam_group] || q.exam_group));
    meta.appendChild(el("span", "pill-badge pill-blue", q.topic));
    head.appendChild(meta);
    card.appendChild(head);

    const qp = el("p", "q-text");
    renderRichText(qp, q.question);
    card.appendChild(qp);
    appendQuestionMedia(card, q);

    const opts = el("div", "options-group");
    q.options.forEach((txt, oIdx) => {
      const btn = el("button", `option-btn${ses.answers[qid] === oIdx ? " selected" : ""}`);
      btn.type = "button";
      btn.appendChild(el("span", "option-letter", LETTERS[oIdx]));
      const sp = el("span"); renderRichText(sp, txt); btn.appendChild(sp);
      btn.addEventListener("click", () => {
        ses.answers[qid] = oIdx;
        renderActiveExam();
      });
      opts.appendChild(btn);
    });
    card.appendChild(opts);
    host.appendChild(card);

    $("#ex-prev-btn").disabled = ses.curIdx <= 0;
    $("#ex-next-btn").disabled = ses.curIdx >= ses.questionIds.length - 1;
  }

  function scoreExamMcqLocally(ses) {
    let ok = 0;
    const byGroup = {};
    const details = ses.questionIds.map((qid) => {
      const q = state.qMap.get(qid);
      const grp = q.exam_group;
      if (!byGroup[grp]) byGroup[grp] = { group: grp, label: state.examGroups[grp] || grp, correct: 0, total: 0 };
      byGroup[grp].total += 1;
      const sel = ses.answers[qid] !== undefined ? ses.answers[qid] : null;
      const isOk = sel === q.answer;
      if (isOk) { ok += 1; byGroup[grp].correct += 1; }
      return { id: qid, topic: q.topic, exam_group: grp, selected: sel, correct_answer: q.answer, is_correct: isOk, explanation: q.explanation };
    });
    const total = ses.questionIds.length || 40;
    return { correct_count: ok, total, score_7: Number(((ok / total) * 7.0).toFixed(2)), by_group: Object.values(byGroup), details };
  }

  async function submitActiveExam() {
    const ses = state.examSession;
    if (!ses) return;
    if (state.examTimer) clearInterval(state.examTimer);
    ses.code = $("#ex-code-editor").value;

    const btn = $("#submit-exam-btn");
    btn.disabled = true;
    btn.textContent = "Đang chấm bài...";

    let data = null;
    try {
      const res = await fetch("/api/exam/submit", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          question_ids: ses.questionIds,
          answers: ses.answers,
          problem_id: ses.oopProblem.id,
          code: ses.code,
        }),
      });
      if (res.ok) data = await res.json();
    } catch (_) {}

    if (!data) {
      const mcq = scoreExamMcqLocally(ses);
      data = { mcq, oop: null, oop_score_3: 0.0, combined_score: mcq.score_7 };
    }

    state.examResult = { ...data, oopTag: ses.oopProblem.code_tag };
    state.examHistory.push({
      time: new Date().toLocaleString("vi-VN"),
      mcq_correct: data.mcq.correct_count,
      mcq_total: data.mcq.total,
      mcq_score_7: data.mcq.score_7,
      oop_tag: ses.oopProblem.code_tag,
      oop_score_3: data.oop_score_3,
      combined: data.combined_score,
    });
    if (state.examHistory.length > 20) state.examHistory.shift();
    state.examSession = null;
    btn.disabled = false;
    btn.textContent = "✓ Nộp bài & Chấm điểm";
    saveState(true);
    renderExamResult();
  }

  function renderExamResult() {
    const res = state.examResult;
    if (!res) return;
    $("#exam-lobby").hidden = true;
    $("#exam-active").hidden = true;
    const host = $("#exam-result");
    host.hidden = false;
    clearEl(host);

    const summary = el("div", "pane-card lobby-hero");
    summary.appendChild(el("h1", "", `Kết quả Thi Thử 75p: ${res.combined_score} / 10.0 điểm`));
    const grid = el("div", "result-summary-grid");
    [
      ["Tổng điểm", `${res.combined_score} / 10.0`],
      ["Trắc nghiệm (7đ)", `${res.mcq.score_7} / 7.0 (${res.mcq.correct_count}/${res.mcq.total})`],
      [`Tự luận ${res.oopTag} (3đ)`, `${res.oop_score_3} / 3.0`],
    ].forEach(([lbl, val]) => {
      const t = el("div", "score-tile");
      t.appendChild(el("span", "muted-text", lbl));
      t.appendChild(el("strong", "", val));
      grid.appendChild(t);
    });
    summary.appendChild(grid);
    const backBtn = el("button", "btn-green", "← Quay lại Phòng Thi Thử");
    backBtn.type = "button";
    backBtn.addEventListener("click", renderExamLobby);
    summary.appendChild(backBtn);
    host.appendChild(summary);

    // Breakdown by 6 real exam groups
    if (res.mcq.by_group && res.mcq.by_group.length) {
      const gCard = el("div", "pane-card lobby-history");
      gCard.style.marginTop = "14px";
      gCard.appendChild(el("h2", "", "Phân tích đúng/sai theo 6 nhóm cấu trúc đề thi"));
      const tw = el("div", "table-wrap");
      const tbl = el("table", "spec-table");
      tbl.innerHTML = "<thead><tr><th>Nhóm câu hỏi</th><th>Đúng</th><th>Tổng</th><th>Tỷ lệ</th></tr></thead>";
      const tb = el("tbody");
      res.mcq.by_group.forEach((b) => {
        const tr = el("tr");
        const pct = b.total ? Math.round((b.correct / b.total) * 100) : 0;
        [b.label, String(b.correct), String(b.total), `${pct}%`].forEach((c) => tr.appendChild(el("td", "", c)));
        tb.appendChild(tr);
      });
      tbl.appendChild(tb);
      tw.appendChild(tbl);
      gCard.appendChild(tw);
      host.appendChild(gCard);
    }

    // OOP detailed results
    if (res.oop && res.oop.results) {
      const oCard = el("div", "pane-card lobby-history");
      oCard.style.marginTop = "14px";
      oCard.appendChild(el("h2", "", `Chi tiết chấm Tự luận OOP (${res.oop.total_score}/${res.oop.max_score} → ${res.oop_score_3}/3.0đ)`));
      const list = el("div", "grade-cases-list");
      res.oop.results.forEach((r) => {
        const row = el("div", `case-row ${r.passed ? "pass" : "fail"}`);
        row.appendChild(el("strong", "", `${r.passed ? "✓" : "✕"} ${r.label} (${r.earned}/${r.points}đ)`));
        row.appendChild(el("div", "muted-text", r.message));
        list.appendChild(row);
      });
      oCard.appendChild(list);
      host.appendChild(oCard);
    }

    // Review 40 MCQs
    const revCard = el("div", "pane-card lobby-history");
    revCard.style.marginTop = "14px";
    const rh = el("div", "spec-box-head");
    rh.appendChild(el("h2", "", `Chữa bài ${res.mcq.total} câu trắc nghiệm`));
    const sel = el("select", "select-compact");
    [["all", "Tất cả"], ["wrong", "Chỉ câu sai"], ["correct", "Chỉ câu đúng"]].forEach(([v, t]) => {
      const o = el("option", "", t); o.value = v; if (state.examReviewFilter === v) o.selected = true; sel.appendChild(o);
    });
    sel.addEventListener("change", () => { state.examReviewFilter = sel.value; renderExamResult(); });
    rh.appendChild(sel);
    revCard.appendChild(rh);

    const revList = el("div", "mcq-cards-host");
    revList.style.marginTop = "10px";
    res.mcq.details.forEach((d, idx) => {
      if (state.examReviewFilter === "wrong" && d.is_correct) return;
      if (state.examReviewFilter === "correct" && !d.is_correct) return;
      const q = state.qMap.get(d.id);
      if (!q) return;
      const card = el("article", "pane-card q-card");
      const h = el("div", "q-head");
      const m = el("div", "q-meta");
      m.appendChild(el("span", "q-num", `Câu ${idx + 1} (#${q.id})`));
      m.appendChild(el("span", "pill-badge pill-blue", q.topic));
      h.appendChild(m);
      h.appendChild(el("span", `pill-badge ${d.is_correct ? "pill-green" : "pill-red"}`, d.is_correct ? "ĐÚNG" : "SAI"));
      card.appendChild(h);
      const qp = el("p", "q-text"); renderRichText(qp, q.question); card.appendChild(qp);
      appendQuestionMedia(card, q);
      const opts = el("div", "options-group");
      q.options.forEach((txt, oIdx) => {
        const r = el("div", "option-btn");
        if (oIdx === d.correct_answer) r.classList.add("correct");
        else if (oIdx === d.selected && !d.is_correct) r.classList.add("wrong");
        r.appendChild(el("span", "option-letter", LETTERS[oIdx]));
        const sp = el("span"); renderRichText(sp, txt); r.appendChild(sp);
        opts.appendChild(r);
      });
      card.appendChild(opts);
      const exp = el("div", "explanation-box");
      exp.appendChild(el("strong", "", `Bạn chọn: ${d.selected !== null ? LETTERS[d.selected] : "Bỏ trống"} | Đáp án: ${LETTERS[d.correct_answer]}. `));
      renderRichText(exp, d.explanation);
      card.appendChild(exp);
      revList.appendChild(card);
    });
    revCard.appendChild(revList);
    host.appendChild(revCard);
  }

  // ==================== SUB-VIEW 3: LUYỆN CODE OOP (LAZY CODEMIRROR) ====================
  const getActiveOopProblem = () => state.oopProblems.find((p) => p.id === state.activeProblemId) || state.oopProblems[0];
  const getOopEditorCode = () => (state.cmEditor ? state.cmEditor.getValue() : $("#code-editor").value);
  const setOopEditorCode = (c) => { if (state.cmEditor) state.cmEditor.setValue(c); else $("#code-editor").value = c; };

  function applyEditorFontSize() {
    const px = `${state.editorFontSize}px`;
    if ($("#editor-body")) $("#editor-body").style.fontSize = px;
    if (state.cmEditor) { state.cmEditor.getWrapperElement().style.fontSize = px; state.cmEditor.refresh(); }
    else $("#code-editor").style.fontSize = px;
  }

  function initTextareaEditor() {
    const ta = $("#code-editor");
    ta.addEventListener("keydown", (e) => {
      if (e.key === "Tab") {
        e.preventDefault();
        const s = ta.selectionStart; const end = ta.selectionEnd;
        ta.value = `${ta.value.slice(0, s)}    ${ta.value.slice(end)}`;
        ta.selectionStart = ta.selectionEnd = s + 4;
      } else if ((e.ctrlKey || e.metaKey) && e.key === "Enter") {
        e.preventDefault();
        if (e.shiftKey) handleGradeOop(); else handleRunOop();
      }
    });
    ta.addEventListener("input", () => {
      const p = getActiveOopProblem();
      if (p) { state.oopCodes[p.id] = ta.value; saveState(); }
    });
    applyEditorFontSize();
  }

  function upgradeToCodeMirror() {
    if (state.cmEditor || typeof window.CodeMirror === "undefined") return;
    state.cmEditor = window.CodeMirror.fromTextArea($("#code-editor"), {
      mode: "python", lineNumbers: true, indentUnit: 4, tabSize: 4, indentWithTabs: false,
      theme: getRenderedScheme() === "dark" ? "material-darker" : "default",
      extraKeys: {
        Tab: (cm) => { if (cm.somethingSelected()) cm.indentSelection("add"); else cm.replaceSelection("    ", "end"); },
        "Ctrl-Enter": () => handleRunOop(),
        "Ctrl-Shift-Enter": () => handleGradeOop(),
      },
    });
    state.cmEditor.on("change", () => {
      const p = getActiveOopProblem();
      if (p) { state.oopCodes[p.id] = state.cmEditor.getValue(); saveState(); }
    });
    applyEditorFontSize();
  }

  function loadCodeMirrorLazy() {
    if (state.cmRequested || state.cmEditor) return;
    state.cmRequested = true;
    const head = document.head;
    ["https://cdn.jsdelivr.net/npm/codemirror@5.65.18/lib/codemirror.min.css",
     "https://cdn.jsdelivr.net/npm/codemirror@5.65.18/theme/material-darker.min.css"].forEach((href) => {
      const l = el("link"); l.rel = "stylesheet"; l.href = href; head.appendChild(l);
    });
    const core = el("script");
    core.src = "https://cdn.jsdelivr.net/npm/codemirror@5.65.18/lib/codemirror.min.js";
    core.async = true;
    core.onload = () => {
      const py = el("script");
      py.src = "https://cdn.jsdelivr.net/npm/codemirror@5.65.18/mode/python/python.min.js";
      py.async = true;
      py.onload = upgradeToCodeMirror;
      head.appendChild(py);
    };
    head.appendChild(core);
  }

  function switchLeftTab(tab) {
    state.leftTab = tab;
    [["desc", "#ltab-desc", "#lpanel-desc"], ["uml", "#ltab-uml", "#lpanel-uml"],
     ["sol", "#ltab-sol", "#lpanel-sol"], ["hist", "#ltab-hist", "#lpanel-hist"]].forEach(([id, b, p]) => {
      const on = id === tab;
      $(b).classList.toggle("active", on); $(b).setAttribute("aria-selected", String(on)); $(p).hidden = !on;
    });
    if (tab === "sol") loadSolutionIntoPanel();
    if (tab === "hist") renderOopHistory();
  }

  function switchDockTab(tab) {
    state.dockTab = tab;
    [["tests", "#dtab-tests", "#dpanel-tests"], ["scratch", "#dtab-scratch", "#dpanel-scratch"],
     ["result", "#dtab-result", "#dpanel-result"]].forEach(([id, b, p]) => {
      const on = id === tab;
      $(b).classList.toggle("active", on); $(b).setAttribute("aria-selected", String(on)); $(p).hidden = !on;
    });
  }

  async function loadSolutionIntoPanel() {
    const p = getActiveOopProblem();
    if (!p) return;
    const codeEl = $("#prob-solution-code");
    if (state.solutionsCache[p.id]) { codeEl.textContent = state.solutionsCache[p.id]; return; }
    codeEl.textContent = "Đang tải lời giải mẫu...";
    try {
      const res = await fetch(`/api/solution?problem_id=${encodeURIComponent(p.id)}`);
      const d = await res.json().catch(() => ({}));
      if (res.ok && d.reference_solution) { state.solutionsCache[p.id] = d.reference_solution; codeEl.textContent = d.reference_solution; }
      else codeEl.textContent = d.error || "Không tải được lời giải mẫu.";
    } catch (_) { codeEl.textContent = "Lỗi tải lời giải mẫu."; }
  }

  function renderOopHistory() {
    const p = getActiveOopProblem();
    const list = $("#prob-history-list");
    clearEl(list);
    if (!p) return;
    const items = state.oopHistory[p.id] || [];
    $("#hist-count").textContent = String(items.length);
    if (!items.length) { list.appendChild(el("p", "muted-text", "Chưa có lần nộp bài nào.")); return; }
    items.slice().reverse().forEach((item) => {
      const row = el("div", "history-row");
      const info = el("div");
      const ok = item.total_score >= item.max_score;
      info.appendChild(el("span", `pill-badge ${ok ? "pill-green" : "pill-amber"}`, `${item.total_score}/${item.max_score}đ (${item.passed_count}/${item.total_count})`));
      info.appendChild(document.createTextNode(` · ${item.time}`));
      const btn = el("button", "link-action-btn", "Khôi phục");
      btn.type = "button";
      btn.addEventListener("click", () => { state.oopCodes[p.id] = item.code; setOopEditorCode(item.code); saveState(); });
      row.appendChild(info); row.appendChild(btn); list.appendChild(row);
    });
  }

  function renderTestPillsAndDetail() {
    const p = getActiveOopProblem();
    if (!p) return;
    const row = $("#test-pills-row"); const box = $("#test-detail-box");
    clearEl(row); clearEl(box);
    const last = state.oopGrades[p.id];
    const map = new Map((last && last.results ? last.results : []).map((r) => [r.id, r]));
    if (state.selectedTestIdx >= p.tests.length) state.selectedTestIdx = 0;
    p.tests.forEach((t, i) => {
      const r = map.get(t.id);
      const pill = el("button", `test-pill${i === state.selectedTestIdx ? " active" : ""}${r ? (r.passed ? " pass" : " fail") : ""}`);
      pill.type = "button";
      pill.textContent = `${r ? (r.passed ? "✓ " : "✕ ") : ""}Ý (${t.id})`;
      pill.addEventListener("click", () => { state.selectedTestIdx = i; renderTestPillsAndDetail(); });
      row.appendChild(pill);
    });
    const cur = p.tests[state.selectedTestIdx];
    if (cur) {
      const r = map.get(cur.id);
      box.appendChild(el("div", "", `${cur.label} (${cur.points} điểm)`));
      box.appendChild(el("div", "muted-text", r ? `${r.passed ? `PASS (+${r.earned}đ)` : "FAIL (0đ)"} — ${r.message}` : "Nhấn Chấm bài để kiểm tra."));
    }
  }

  function renderActiveOopProblem() {
    const p = getActiveOopProblem();
    if (!p) return;
    const idx = state.oopProblems.findIndex((x) => x.id === p.id);
    $("#oop-total-count").textContent = String(state.oopProblems.length);
    $("#oop-prev-btn").disabled = idx <= 0;
    $("#oop-next-btn").disabled = idx >= state.oopProblems.length - 1;
    $("#oop-breadcrumb").textContent = p.title;
    $("#prob-title").textContent = p.title;

    const badges = $("#prob-badges"); clearEl(badges);
    badges.appendChild(el("span", "pill-badge pill-green", p.difficulty));
    badges.appendChild(el("span", "pill-badge pill-blue", p.chapter));
    if (p.is_exam_focus) badges.appendChild(el("span", "pill-badge pill-amber", "★ Trọng tâm Tự luận 3đ"));
    $("#prob-summary").textContent = p.summary;

    const th = $("#prob-spec-head"); const tb = $("#prob-spec-body");
    clearEl(th); clearEl(tb);
    const hr = el("tr"); p.table_headers.forEach((h) => hr.appendChild(el("th", "", h))); th.appendChild(hr);
    p.specs_table.forEach((r) => { const tr = el("tr"); r.forEach((c) => tr.appendChild(el("td", "", c))); tb.appendChild(tr); });

    const req = $("#prob-req-list"); clearEl(req);
    p.requirements.forEach((r) => {
      const li = el("li"); li.appendChild(el("span", "req-part", r.part)); li.appendChild(document.createTextNode(r.text)); req.appendChild(li);
    });
    $("#prob-sample-code").textContent = p.sample_usage;
    $("#prob-uml").textContent = p.uml_diagram;

    const hints = $("#prob-hints"); clearEl(hints);
    p.hints.forEach((h) => {
      const d = el("details", "hint-details"); d.appendChild(el("summary", "", h.title)); d.appendChild(el("p", "", h.body)); hints.appendChild(d);
    });

    setOopEditorCode(state.oopCodes[p.id] ?? p.starter_code);
    $("#scratch-editor").value = state.oopScratch[p.id] ?? p.sample_usage;
    renderTestPillsAndDetail();
    renderOopHistory();
    if (state.leftTab === "sol") loadSolutionIntoPanel();
    const last = state.oopGrades[p.id];
    if (last) renderOopGradeBanner(last);
    else {
      $("#dock-status-text").textContent = "Chưa chạy test";
      $("#grade-banner").className = "grade-banner muted-text";
      $("#grade-banner").textContent = "Nhấn Chạy thử hoặc Chấm bài để xem kết quả.";
      clearEl($("#grade-cases-list")); $("#console-pre").hidden = true;
    }
    updateTopStatusPills();
  }

  function renderOopGradeBanner(data) {
    const b = $("#grade-banner"); const list = $("#grade-cases-list"); clearEl(list);
    const ac = data.total_score >= data.max_score && data.max_score > 0;
    $("#dock-status-text").textContent = `${data.total_score}/${data.max_score}đ (${data.passed_count}/${data.total_count}) · ${data.duration_ms} ms`;
    b.className = `grade-banner ${ac ? "pass" : "fail"}`;
    b.textContent = data.error ? `Lỗi thực thi: ${data.error}` : `${ac ? "Accepted!" : "Chưa đạt tối đa:"} ${data.total_score}/${data.max_score}đ`;
    (data.results || []).forEach((r) => {
      const row = el("div", `case-row ${r.passed ? "pass" : "fail"}`);
      row.appendChild(el("strong", "", `${r.passed ? "✓" : "✕"} ${r.label} (${r.earned}/${r.points}đ)`));
      row.appendChild(el("div", "muted-text", r.message));
      list.appendChild(row);
    });
    $("#console-pre").hidden = !data.stdout;
    if (data.stdout) $("#console-output").textContent = data.stdout;
  }

  async function handleRunOop() {
    $("#run-code-btn").disabled = true; $("#grade-code-btn").disabled = true;
    switchDockTab("result");
    $("#dock-status-text").textContent = "Đang chạy thử...";
    clearEl($("#grade-cases-list"));
    const b = $("#grade-banner"); b.className = "grade-banner muted-text"; b.textContent = "Đang thực thi Python Sandbox...";
    $("#console-pre").hidden = false; $("#console-output").textContent = "";
    try {
      const res = await fetch("/api/run", {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ code: getOopEditorCode(), scratch_code: $("#scratch-editor").value }),
      });
      const d = await res.json().catch(() => ({}));
      b.className = `grade-banner ${res.ok && d.ok ? "pass" : "fail"}`;
      b.textContent = res.ok && d.ok ? `Chạy thử thành công (${d.duration_ms} ms)` : `Lỗi: ${d.error || res.status}`;
      $("#console-output").textContent = d.stdout || "(Không có stdout)";
    } catch (_) { b.className = "grade-banner fail"; b.textContent = "Lỗi kết nối server Sandbox."; }
    finally { $("#run-code-btn").disabled = false; $("#grade-code-btn").disabled = false; }
  }

  async function handleGradeOop() {
    const p = getActiveOopProblem(); if (!p) return;
    $("#run-code-btn").disabled = true; $("#grade-code-btn").disabled = true;
    switchDockTab("result");
    $("#dock-status-text").textContent = "Đang chấm test...";
    try {
      const code = getOopEditorCode();
      const res = await fetch("/api/grade", {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ problem_id: p.id, code }),
      });
      const d = await res.json().catch(() => ({}));
      if (!res.ok) { $("#grade-banner").className = "grade-banner fail"; $("#grade-banner").textContent = d.error || `HTTP ${res.status}`; return; }
      state.oopGrades[p.id] = d;
      state.oopHistory[p.id] = state.oopHistory[p.id] || [];
      state.oopHistory[p.id].push({ time: new Date().toLocaleTimeString("vi-VN"), total_score: d.total_score, max_score: d.max_score, passed_count: d.passed_count, total_count: d.total_count, code });
      if (state.oopHistory[p.id].length > 10) state.oopHistory[p.id].shift();
      renderOopGradeBanner(d); renderTestPillsAndDetail(); renderOopHistory(); updateTopStatusPills(); saveState(true);
    } catch (_) { $("#grade-banner").className = "grade-banner fail"; $("#grade-banner").textContent = "Không thể kết nối server chấm bài."; }
    finally { $("#run-code-btn").disabled = false; $("#grade-code-btn").disabled = false; }
  }

  function setupSplitResizer() {
    const resizer = $("#split-resizer"); const split = $("#ide-split");
    if (!resizer || !split) return;
    let drag = false;
    resizer.addEventListener("pointerdown", (e) => {
      if (window.innerWidth <= 980) return;
      drag = true; resizer.classList.add("dragging"); resizer.setPointerCapture(e.pointerId);
    });
    resizer.addEventListener("pointermove", (e) => {
      if (!drag) return;
      const r = split.getBoundingClientRect();
      const pct = Math.min(62, Math.max(26, ((e.clientX - r.left) / r.width) * 100));
      split.style.gridTemplateColumns = `${pct.toFixed(1)}% 6px minmax(360px, 1fr)`;
    });
    const stop = () => { if (!drag) return; drag = false; resizer.classList.remove("dragging"); if (state.cmEditor) state.cmEditor.refresh(); };
    resizer.addEventListener("pointerup", stop); resizer.addEventListener("pointercancel", stop);
  }

  // ==================== SUB-VIEW 4: TRACE TAY (20 BÀI · 0ms CHECK) ====================
  const normOut = (t) => String(t).replace(/\r\n/g, "\n").trim().split("\n").map((l) => l.trimEnd()).join("\n");
  const getFilteredTraces = () => state.traces.filter((t) => state.traceTopicFilter === "all" || t.topic === state.traceTopicFilter);

  function renderTraceView() {
    const f = getFilteredTraces();
    const list = $("#trace-list"); clearEl(list);
    if (!f.some((t) => t.id === state.activeTraceId) && f.length) state.activeTraceId = f[0].id;
    f.forEach((t) => {
      const res = state.traceResults[t.id];
      const item = el("button", `trace-item${t.id === state.activeTraceId ? " active" : ""}${res && res.correct ? " solved" : ""}`);
      item.type = "button";
      item.appendChild(el("span", "", t.title));
      item.appendChild(el("span", "muted-text", res && res.correct ? "✓" : t.difficulty));
      item.addEventListener("click", () => { state.activeTraceId = t.id; saveState(); renderTraceView(); });
      list.appendChild(item);
    });

    const cur = state.traces.find((t) => t.id === state.activeTraceId) || f[0];
    if (!cur) return;
    const idx = f.findIndex((t) => t.id === cur.id);
    $("#trace-prev-btn").disabled = idx <= 0;
    $("#trace-next-btn").disabled = idx >= f.length - 1;
    const badges = $("#trace-badges"); clearEl(badges);
    badges.appendChild(el("span", "pill-badge pill-green", cur.difficulty));
    badges.appendChild(el("span", "pill-badge pill-blue", cur.topic));
    $("#trace-title").textContent = cur.title;
    $("#trace-code").textContent = cur.code;
    $("#trace-hint-text").textContent = cur.hint;
    $("#trace-hint-details").open = false;
    $("#trace-user-input").value = state.traceInputs[cur.id] ?? "";

    const fb = $("#trace-feedback"); clearEl(fb);
    const saved = state.traceResults[cur.id];
    if (saved) {
      fb.hidden = false;
      fb.className = `trace-feedback ${saved.correct ? "pass" : "fail"}`;
      fb.appendChild(el("strong", "", saved.correct ? "✓ Chính xác! Bạn trace rất chuẩn." : "✕ Chưa khớp kết quả chuẩn."));
      const pre = el("pre", "code-pre"); pre.appendChild(el("code", "", saved.expected_output)); fb.appendChild(pre);
      fb.appendChild(el("div", "explanation-box", saved.explanation));
    } else fb.hidden = true;
  }

  function handleCheckTrace() {
    const cur = state.traces.find((t) => t.id === state.activeTraceId);
    if (!cur) return;
    const userOut = $("#trace-user-input").value;
    state.traceInputs[cur.id] = userOut;
    state.traceResults[cur.id] = {
      correct: normOut(userOut) === normOut(cur.expected_output),
      expected_output: cur.expected_output,
      explanation: cur.explanation,
    };
    saveState();
    renderTraceView();
  }

  async function handleRunTraceOnSandbox() {
    const cur = state.traces.find((t) => t.id === state.activeTraceId);
    if (!cur) return;
    const fb = $("#trace-feedback"); clearEl(fb); fb.hidden = false; fb.className = "trace-feedback";
    fb.appendChild(el("div", "muted-text", "Đang chạy trong Python Sandbox..."));
    try {
      const res = await fetch("/api/run", {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ code: cur.code }),
      });
      const d = await res.json().catch(() => ({}));
      clearEl(fb);
      fb.appendChild(el("strong", "", `Output thật từ Python (${d.duration_ms ?? 0} ms):`));
      const pre = el("pre", "code-pre"); pre.appendChild(el("code", "", d.ok ? d.stdout : d.error)); fb.appendChild(pre);
    } catch (_) { fb.textContent = "Lỗi kết nối server Sandbox."; }
  }

  // ==================== QUICK THEORY MODAL (TRA CỨU NHANH) ====================
  function openQuickTheoryModal() {
    const sel = $("#qt-chapter-select");
    if (!sel.options.length) {
      state.theoryChapters.forEach((ch) => {
        const o = el("option", "", `${ch.code} — ${ch.short_title}`); o.value = ch.id; sel.appendChild(o);
      });
      sel.value = "ch10_a4_cheatsheet";
      sel.addEventListener("change", () => {
        const ch = state.theoryChapters.find((c) => c.id === sel.value);
        if (ch) buildTheoryContentInto($("#qt-body"), ch, false);
      });
    }
    const ch = state.theoryChapters.find((c) => c.id === sel.value) || state.theoryChapters[state.theoryChapters.length - 1];
    if (ch) buildTheoryContentInto($("#qt-body"), ch, false);
    $("#quick-theory-dialog").showModal();
  }

  // ==================== BOOTSTRAP ====================
  async function bootstrap() {
    loadState();
    setupDialogFallbacks();
    setupSplitResizer();

    $("#pillar-theory").addEventListener("click", () => switchPillar("theory"));
    $("#pillar-practice").addEventListener("click", () => switchPillar("practice"));
    $("#sub-exam").addEventListener("click", () => switchSubTab("exam"));
    $("#sub-mcq").addEventListener("click", () => switchSubTab("mcq"));
    $("#sub-oop").addEventListener("click", () => switchSubTab("oop"));
    $("#sub-trace").addEventListener("click", () => switchSubTab("trace"));
    $("#theme-toggle-btn").addEventListener("click", toggleTheme);
    $("#quick-theory-btn").addEventListener("click", openQuickTheoryModal);

    try {
      const res = await fetch("/api/bootstrap");
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const data = await res.json();
      state.topics = data.topics || [];
      state.examGroups = data.exam_groups || {};
      state.examSpec = data.exam_spec || null;
      state.theoryChapters = data.theory_chapters || [];
      state.questions = data.questions || [];
      state.qMap = new Map(state.questions.map((q) => [q.id, q]));
      state.traces = data.traces || [];
      state.oopProblems = data.oop_problems || [];
      if (state.mcqOrder.length !== state.questions.length) state.mcqOrder = state.questions.map((q) => q.id);
      if (!state.oopProblems.some((p) => p.id === state.activeProblemId)) state.activeProblemId = state.oopProblems[0].id;
      if (!state.theoryChapters.some((c) => c.id === state.activeChapterId)) state.activeChapterId = state.theoryChapters[0].id;
    } catch (err) {
      $("#th-title").textContent = "Không tải được dữ liệu từ server";
      $("#th-summary").textContent = `Lỗi kết nối (${err.message}). Hãy thử tải lại trang.`;
      return;
    }

    // Populate filters
    Object.entries(state.examGroups).forEach(([k, label]) => {
      const cnt = state.questions.filter((q) => q.exam_group === k).length;
      const o = el("option", "", `${label} (${cnt})`); o.value = k; $("#mcq-group-filter").appendChild(o);
    });
    state.topics.forEach((t) => {
      const cnt = state.questions.filter((q) => q.topic === t).length;
      const o1 = el("option", "", `${t} (${cnt})`); o1.value = t; $("#mcq-topic-filter").appendChild(o1);
      const tc = state.traces.filter((x) => x.topic === t).length;
      if (tc > 0) { const o2 = el("option", "", `${t} (${tc})`); o2.value = t; $("#trace-topic-filter").appendChild(o2); }
    });
    state.oopProblems.forEach((p) => {
      const o = el("option", "", p.title); o.value = p.id; $("#exam-oop-picker").appendChild(o);
    });

    // Theory bindings
    $("#theory-search").addEventListener("input", (e) => { state.theorySearch = e.target.value; renderTheoryToc(); });
    $("#th-mark-done-btn").addEventListener("click", () => {
      if (state.theoryDone[state.activeChapterId]) delete state.theoryDone[state.activeChapterId];
      else state.theoryDone[state.activeChapterId] = true;
      saveState(); renderTheoryView();
    });
    $("#th-print-a4-btn").addEventListener("click", () => window.print());
    $("#th-go-practice-btn").addEventListener("click", () => {
      const ch = state.theoryChapters.find((c) => c.id === state.activeChapterId);
      state.mcqGroupFilter = "all";
      $("#mcq-group-filter").value = "all";
      if (ch && ch.practice_topic && ch.practice_topic !== "all") {
        state.mcqTopicFilter = ch.practice_topic;
        $("#mcq-topic-filter").value = ch.practice_topic;
      } else {
        state.mcqTopicFilter = "all";
        $("#mcq-topic-filter").value = "all";
      }
      renderMcqPractice();
      switchPillar("practice");
      switchSubTab("mcq");
    });
    $("#th-prev-btn").addEventListener("click", () => {
      const i = state.theoryChapters.findIndex((c) => c.id === state.activeChapterId);
      if (i > 0) { state.activeChapterId = state.theoryChapters[i - 1].id; saveState(); renderTheoryView(); window.scrollTo({ top: 0, behavior: "smooth" }); }
    });
    $("#th-next-btn").addEventListener("click", () => {
      const i = state.theoryChapters.findIndex((c) => c.id === state.activeChapterId);
      if (i >= 0 && i < state.theoryChapters.length - 1) { state.activeChapterId = state.theoryChapters[i + 1].id; saveState(); renderTheoryView(); window.scrollTo({ top: 0, behavior: "smooth" }); }
    });

    // MCQ bindings
    $("#mcq-group-filter").addEventListener("change", (e) => { state.mcqGroupFilter = e.target.value; renderMcqPractice(); });
    $("#mcq-topic-filter").addEventListener("change", (e) => { state.mcqTopicFilter = e.target.value; renderMcqPractice(); });
    $("#mcq-diff-filter").addEventListener("change", (e) => { state.mcqDiffFilter = e.target.value; renderMcqPractice(); });
    $("#mcq-status-filter").addEventListener("change", (e) => { state.mcqStatusFilter = e.target.value; renderMcqPractice(); });
    let searchTimer = null;
    $("#mcq-search").addEventListener("input", (e) => {
      state.mcqSearch = e.target.value;
      clearTimeout(searchTimer);
      searchTimer = setTimeout(renderMcqPractice, 140);
    });
    $("#mcq-single-btn").addEventListener("click", () => {
      state.mcqViewMode = "single"; $("#mcq-single-btn").classList.add("active"); $("#mcq-all-btn").classList.remove("active"); saveState(); renderMcqPractice();
    });
    $("#mcq-all-btn").addEventListener("click", () => {
      state.mcqViewMode = "all"; $("#mcq-all-btn").classList.add("active"); $("#mcq-single-btn").classList.remove("active"); saveState(); renderMcqPractice();
    });
    $("#mcq-shuffle-btn").addEventListener("click", () => {
      const ids = state.questions.map((q) => q.id);
      for (let i = ids.length - 1; i > 0; i -= 1) { const j = Math.floor(Math.random() * (i + 1)); [ids[i], ids[j]] = [ids[j], ids[i]]; }
      state.mcqOrder = ids; state.currentMcqId = ids[0]; saveState(); renderMcqPractice();
    });
    $("#mcq-reset-wrong-btn").addEventListener("click", () => {
      Object.entries(state.mcqChecks).forEach(([k, v]) => { if (v && !v.correct) { delete state.mcqChecks[k]; delete state.mcqAnswers[k]; } });
      saveState(); renderMcqPractice();
    });
    $("#mcq-prev-btn").addEventListener("click", () => movePracticeMcq(-1));
    $("#mcq-next-btn").addEventListener("click", () => movePracticeMcq(1));

    document.addEventListener("keydown", (e) => {
      if (state.activePillar !== "practice" || state.activeSubTab !== "mcq" || state.mcqViewMode !== "single") return;
      const tag = document.activeElement ? document.activeElement.tagName : "";
      if (tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT" || document.querySelector("dialog[open]")) return;
      if (e.key === "ArrowLeft") { e.preventDefault(); movePracticeMcq(-1); }
      else if (e.key === "ArrowRight") { e.preventDefault(); movePracticeMcq(1); }
      else if (["1", "2", "3", "4"].includes(e.key)) {
        const btn = document.querySelectorAll("#mcq-cards-host .option-btn")[Number(e.key) - 1];
        if (btn) btn.click();
      } else if (e.key.toLowerCase() === "f") {
        const fb = document.querySelector("#mcq-cards-host .flag-btn");
        if (fb) fb.click();
      }
    });

    // OOP bindings
    initTextareaEditor();
    $("#open-drawer-btn").addEventListener("click", () => {
      const list = $("#drawer-list"); clearEl(list);
      state.oopProblems.forEach((p) => {
        const b = el("button", `drawer-item${p.id === state.activeProblemId ? " active" : ""}`);
        b.type = "button"; b.appendChild(el("strong", "", p.title));
        b.appendChild(el("div", "muted-text", `${p.difficulty} · ${p.chapter}`));
        b.addEventListener("click", () => { state.activeProblemId = p.id; state.selectedTestIdx = 0; saveState(); renderActiveOopProblem(); $("#drawer-dialog").close(); });
        list.appendChild(b);
      });
      $("#drawer-dialog").showModal();
    });
    $("#oop-prev-btn").addEventListener("click", () => {
      const i = state.oopProblems.findIndex((p) => p.id === state.activeProblemId);
      if (i > 0) { state.activeProblemId = state.oopProblems[i - 1].id; saveState(); renderActiveOopProblem(); }
    });
    $("#oop-next-btn").addEventListener("click", () => {
      const i = state.oopProblems.findIndex((p) => p.id === state.activeProblemId);
      if (i >= 0 && i < state.oopProblems.length - 1) { state.activeProblemId = state.oopProblems[i + 1].id; saveState(); renderActiveOopProblem(); }
    });
    $("#ltab-desc").addEventListener("click", () => switchLeftTab("desc"));
    $("#ltab-uml").addEventListener("click", () => switchLeftTab("uml"));
    $("#ltab-sol").addEventListener("click", () => switchLeftTab("sol"));
    $("#ltab-hist").addEventListener("click", () => switchLeftTab("hist"));
    $("#dtab-tests").addEventListener("click", () => switchDockTab("tests"));
    $("#dtab-scratch").addEventListener("click", () => switchDockTab("scratch"));
    $("#dtab-result").addEventListener("click", () => switchDockTab("result"));
    $("#run-code-btn").addEventListener("click", handleRunOop);
    $("#grade-code-btn").addEventListener("click", handleGradeOop);
    $("#load-sample-btn").addEventListener("click", () => {
      const p = getActiveOopProblem(); if (!p) return;
      $("#scratch-editor").value = p.sample_usage; state.oopScratch[p.id] = p.sample_usage; saveState(); switchDockTab("scratch");
    });
    $("#scratch-editor").addEventListener("input", () => { const p = getActiveOopProblem(); if (p) { state.oopScratch[p.id] = $("#scratch-editor").value; saveState(); } });
    $("#clear-scratch-btn").addEventListener("click", () => { const p = getActiveOopProblem(); $("#scratch-editor").value = ""; if (p) { state.oopScratch[p.id] = ""; saveState(); } });
    $("#apply-template-btn").addEventListener("click", () => {
      const p = getActiveOopProblem(); if (!p) return;
      const m = $("#template-select").value;
      const c = m === "starter" ? p.starter_code : GENERIC_TEMPLATES[m];
      setOopEditorCode(c); state.oopCodes[p.id] = c; saveState();
    });
    $("#font-dec-btn").addEventListener("click", () => { state.editorFontSize = Math.max(12, state.editorFontSize - 1); applyEditorFontSize(); saveState(); });
    $("#font-inc-btn").addEventListener("click", () => { state.editorFontSize = Math.min(22, state.editorFontSize + 1); applyEditorFontSize(); saveState(); });
    $("#copy-editor-btn").addEventListener("click", () => navigator.clipboard?.writeText(getOopEditorCode()).catch(() => {}));
    $("#download-py-btn").addEventListener("click", () => {
      const p = getActiveOopProblem(); if (!p) return;
      const url = URL.createObjectURL(new Blob([getOopEditorCode()], { type: "text/x-python" }));
      const a = el("a"); a.href = url; a.download = `${p.id}.py`; a.click(); URL.revokeObjectURL(url);
    });
    $("#copy-sol-btn").addEventListener("click", () => navigator.clipboard?.writeText($("#prob-solution-code").textContent).catch(() => {}));
    $("#apply-sol-btn").addEventListener("click", () => {
      const p = getActiveOopProblem(); const s = $("#prob-solution-code").textContent;
      if (p && s) { setOopEditorCode(s); state.oopCodes[p.id] = s; saveState(); }
    });

    // Trace bindings
    $("#trace-topic-filter").addEventListener("change", (e) => { state.traceTopicFilter = e.target.value; renderTraceView(); });
    $("#trace-prev-btn").addEventListener("click", () => {
      const f = getFilteredTraces(); const i = f.findIndex((t) => t.id === state.activeTraceId);
      if (i > 0) { state.activeTraceId = f[i - 1].id; renderTraceView(); }
    });
    $("#trace-next-btn").addEventListener("click", () => {
      const f = getFilteredTraces(); const i = f.findIndex((t) => t.id === state.activeTraceId);
      if (i >= 0 && i < f.length - 1) { state.activeTraceId = f[i + 1].id; renderTraceView(); }
    });
    $("#trace-check-btn").addEventListener("click", handleCheckTrace);
    $("#trace-run-btn").addEventListener("click", handleRunTraceOnSandbox);

    // Exam bindings
    $("#start-exam-btn").addEventListener("click", startNewMockExam);
    $("#ex-part1-btn").addEventListener("click", () => { if (state.examSession) { state.examSession.activePart = 1; renderActiveExam(); } });
    $("#ex-part2-btn").addEventListener("click", () => { if (state.examSession) { state.examSession.activePart = 2; renderActiveExam(); } });
    $("#ex-prev-btn").addEventListener("click", () => { if (state.examSession && state.examSession.curIdx > 0) { state.examSession.curIdx -= 1; renderActiveExam(); } });
    $("#ex-next-btn").addEventListener("click", () => { if (state.examSession && state.examSession.curIdx < state.examSession.questionIds.length - 1) { state.examSession.curIdx += 1; renderActiveExam(); } });
    $("#ex-run-btn").addEventListener("click", async () => {
      $("#ex-console-out").textContent = "Đang chạy thử...";
      try {
        const res = await fetch("/api/run", {
          method: "POST", headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ code: $("#ex-code-editor").value }),
        });
        const d = await res.json().catch(() => ({}));
        $("#ex-console-out").textContent = res.ok && d.ok ? (d.stdout || "(Không có stdout)") : (d.error || "Lỗi chạy thử.");
      } catch (_) { $("#ex-console-out").textContent = "Lỗi kết nối server Sandbox."; }
    });
    const submitDialog = $("#submit-dialog");
    $("#submit-exam-btn").addEventListener("click", () => {
      if (!state.examSession) return;
      const n = Object.keys(state.examSession.answers).length;
      $("#submit-dialog-desc").textContent = `Bạn đã chọn ${n}/${state.examSession.questionIds.length} câu TN và làm bài tự luận ${state.examSession.oopProblem.code_tag}. Xác nhận nộp bài?`;
      submitDialog.showModal();
    });
    submitDialog.addEventListener("close", () => {
      const v = submitDialog.returnValue; submitDialog.returnValue = "";
      if (v === "confirm") submitActiveExam();
    });
    const cancelDialog = $("#cancel-dialog");
    $("#cancel-exam-btn").addEventListener("click", () => cancelDialog.showModal());
    cancelDialog.addEventListener("close", () => {
      const v = cancelDialog.returnValue; cancelDialog.returnValue = "";
      if (v === "exit") { if (state.examTimer) clearInterval(state.examTimer); state.examSession = null; renderExamLobby(); }
    });

    // Initial render
    renderTheoryView();
    renderMcqPractice();
    renderActiveOopProblem();
    renderTraceView();
    renderExamLobby();
    switchPillar(state.activePillar);
    announce("PyArena đã sẵn sàng.");
  }

  document.addEventListener("DOMContentLoaded", bootstrap);
})();
