(() => {
  "use strict";

  const STORAGE_KEY = "pyarena_v2_ippa233277";
  const LETTERS = ["A", "B", "C", "D"];

  const GENERIC_TEMPLATES = {
    abc: `from abc import ABC, abstractmethod


class BaseModel(ABC):
    def __init__(self, ma_id: str):
        self._ma_id = ma_id

    @property
    def ma_id(self) -> str:
        return self._ma_id

    @abstractmethod
    def tinh_gia_tri(self) -> float:
        pass
`,
    basic: `class Example:
    def __init__(self, name: str, value: float):
        self.name = name
        self.value = value

    def describe(self) -> str:
        info = f"{self.name}: {self.value}"
        print(info)
        return info
`,
  };

  const state = {
    topics: [],
    questions: [],
    traces: [],
    oopProblems: [],
    solutionsCache: {},

    activeNav: "oop", // Mặc định vào Luyện Code OOP
    activeProblemId: "delivery_fleet",
    leftTab: "desc",
    dockTab: "tests",
    selectedTestIdx: 0,
    editorFontSize: 14,
    cmEditor: null,

    oopCodes: {},
    oopScratch: {},
    oopGrades: {},
    oopHistory: {},

    activeTraceId: 1,
    traceTopicFilter: "all",
    traceInputs: {},
    traceResults: {},

    mcqOrder: [],
    mcqTopicFilter: "all",
    mcqDiffFilter: "all",
    mcqStatusFilter: "all",
    mcqViewMode: "single",
    currentMcqId: 1,
    mcqAnswers: {},
    mcqChecks: {},
    mcqFlags: {},

    examSession: null, // { questionIds, oopProblemId, answers, code, remainingSec, activePart, curIdx }
    examTimer: null,
    examResult: null,
    examHistory: [],
    examReviewFilter: "all",
  };

  const $ = (sel) => document.querySelector(sel);

  function el(tag, className, text) {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined && text !== null) node.textContent = String(text);
    return node;
  }

  function clearEl(node) {
    while (node.firstChild) node.removeChild(node.firstChild);
  }

  function announce(msg) {
    const live = $("#live-status");
    if (live) live.textContent = msg;
  }

  // ==================== THEME TOGGLE (2-STATE PATTERN) ====================
  const colorMeta = document.querySelector('meta[name="color-scheme"]');
  const darkMedia = window.matchMedia("(prefers-color-scheme: dark)");

  function getSystemScheme() {
    return darkMedia.matches ? "dark" : "light";
  }

  function getRenderedScheme() {
    const c = colorMeta ? colorMeta.content : "light dark";
    if (c === "dark" || c === "light") return c;
    return getSystemScheme();
  }

  function syncEditorTheme() {
    if (!state.cmEditor) return;
    state.cmEditor.setOption("theme", getRenderedScheme() === "dark" ? "material-darker" : "default");
  }

  function applyColorScheme(stored) {
    if (!colorMeta) return;
    colorMeta.content = stored === "light" || stored === "dark" ? stored : "light dark";
    syncEditorTheme();
  }

  function toggleTheme() {
    const current = getRenderedScheme();
    const target = current === "dark" ? "light" : "dark";
    const sys = getSystemScheme();
    try {
      if (target === sys) {
        localStorage.removeItem("color-scheme");
        applyColorScheme(null);
      } else {
        localStorage.setItem("color-scheme", target);
        applyColorScheme(target);
      }
    } catch (_) {
      applyColorScheme(target);
    }
    announce(`Đã chuyển sang giao diện ${target === "dark" ? "tối" : "sáng"}.`);
  }

  darkMedia.addEventListener("change", syncEditorTheme);
  window.addEventListener("storage", (e) => {
    if (e.key === "color-scheme") applyColorScheme(e.newValue);
  });

  // ==================== PERSISTENCE ====================
  function saveState() {
    try {
      localStorage.setItem(
        STORAGE_KEY,
        JSON.stringify({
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
        }),
      );
      const ind = $("#save-indicator");
      if (ind) ind.textContent = "Đã lưu";
    } catch (_) {}
  }

  function loadState() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) return;
      const d = JSON.parse(raw);
      if (!d || typeof d !== "object") return;
      if (typeof d.activeProblemId === "string") state.activeProblemId = d.activeProblemId;
      if (typeof d.editorFontSize === "number") state.editorFontSize = d.editorFontSize;
      if (d.oopCodes && typeof d.oopCodes === "object") state.oopCodes = d.oopCodes;
      if (d.oopScratch && typeof d.oopScratch === "object") state.oopScratch = d.oopScratch;
      if (d.oopGrades && typeof d.oopGrades === "object") state.oopGrades = d.oopGrades;
      if (d.oopHistory && typeof d.oopHistory === "object") state.oopHistory = d.oopHistory;
      if (typeof d.activeTraceId === "number") state.activeTraceId = d.activeTraceId;
      if (d.traceInputs && typeof d.traceInputs === "object") state.traceInputs = d.traceInputs;
      if (d.traceResults && typeof d.traceResults === "object") state.traceResults = d.traceResults;
      if (Array.isArray(d.mcqOrder)) state.mcqOrder = d.mcqOrder;
      if (d.mcqViewMode === "single" || d.mcqViewMode === "all") state.mcqViewMode = d.mcqViewMode;
      if (typeof d.currentMcqId === "number") state.currentMcqId = d.currentMcqId;
      if (d.mcqAnswers && typeof d.mcqAnswers === "object") state.mcqAnswers = d.mcqAnswers;
      if (d.mcqChecks && typeof d.mcqChecks === "object") state.mcqChecks = d.mcqChecks;
      if (d.mcqFlags && typeof d.mcqFlags === "object") state.mcqFlags = d.mcqFlags;
      if (Array.isArray(d.examHistory)) state.examHistory = d.examHistory;
    } catch (_) {}
  }

  // ==================== DIALOG FALLBACK ====================
  function setupDialogFallbacks() {
    if (!("closedBy" in HTMLDialogElement.prototype)) {
      const outside = (e, dialog) => {
        const r = dialog.getBoundingClientRect();
        return e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom;
      };
      document.querySelectorAll('dialog[closedby="any"]').forEach((dialog) => {
        let downOut = false;
        dialog.addEventListener("pointerdown", (e) => {
          downOut = outside(e, dialog);
        });
        dialog.addEventListener("pointerup", (e) => {
          if (downOut && outside(e, dialog)) dialog.close("");
        });
      });
    }
    document.querySelectorAll("dialog").forEach((d) => {
      d.addEventListener("close", () => {
        if (d.id !== "submit-dialog" && d.id !== "cancel-dialog") {
          d.returnValue = "";
        }
      });
    });
  }

  // ==================== TOP STATUS & NAVIGATION ====================
  function updateTopStatusPills() {
    const oopTotal = state.oopProblems.length || 6;
    const acCount = state.oopProblems.filter((p) => {
      const g = state.oopGrades[p.id];
      return g && g.total_score >= g.max_score && g.max_score > 0;
    }).length;
    $("#pill-oop-ac").textContent = `OOP: ${acCount}/${oopTotal} AC`;

    const mcqTotal = state.questions.length || 120;
    const mcqCorrect = Object.values(state.mcqChecks).filter((c) => c && c.correct).length;
    $("#pill-mcq-done").textContent = `TN: ${mcqCorrect}/${mcqTotal}`;
  }

  function switchMainTab(name) {
    state.activeNav = name;
    const map = [
      { id: "oop", btn: "#nav-oop", view: "#view-oop" },
      { id: "trace", btn: "#nav-trace", view: "#view-trace" },
      { id: "mcq", btn: "#nav-mcq", view: "#view-mcq" },
      { id: "exam", btn: "#nav-exam", view: "#view-exam" },
    ];
    for (const item of map) {
      const active = item.id === name;
      const b = $(item.btn);
      const v = $(item.view);
      b.classList.toggle("active", active);
      b.setAttribute("aria-selected", String(active));
      v.hidden = !active;
    }
    if (name === "oop" && state.cmEditor) {
      setTimeout(() => state.cmEditor.refresh(), 20);
    }
  }

  // ==================== VIEW 1: LUYỆN CODE OOP ====================
  function getActiveOopProblem() {
    return state.oopProblems.find((p) => p.id === state.activeProblemId) || state.oopProblems[0];
  }

  function getOopEditorCode() {
    return state.cmEditor ? state.cmEditor.getValue() : $("#code-editor").value;
  }

  function setOopEditorCode(code) {
    if (state.cmEditor) state.cmEditor.setValue(code);
    else $("#code-editor").value = code;
  }

  function applyEditorFontSize() {
    const px = `${state.editorFontSize}px`;
    const body = $("#editor-body");
    if (body) body.style.fontSize = px;
    if (state.cmEditor) {
      state.cmEditor.getWrapperElement().style.fontSize = px;
      state.cmEditor.refresh();
    } else {
      $("#code-editor").style.fontSize = px;
    }
  }

  function initTextareaEditor() {
    const ta = $("#code-editor");
    ta.addEventListener("keydown", (e) => {
      if (e.key === "Tab") {
        e.preventDefault();
        const s = ta.selectionStart;
        const end = ta.selectionEnd;
        ta.value = `${ta.value.slice(0, s)}    ${ta.value.slice(end)}`;
        ta.selectionStart = ta.selectionEnd = s + 4;
      } else if ((e.ctrlKey || e.metaKey) && e.key === "Enter") {
        e.preventDefault();
        if (e.shiftKey) handleGradeOop();
        else handleRunOop();
      }
    });
    ta.addEventListener("input", () => {
      const prob = getActiveOopProblem();
      if (prob) {
        state.oopCodes[prob.id] = ta.value;
        saveState();
      }
    });
    applyEditorFontSize();
  }

  function upgradeToCodeMirror() {
    if (state.cmEditor || typeof window.CodeMirror === "undefined") return;
    const ta = $("#code-editor");
    if (!ta) return;
    state.cmEditor = window.CodeMirror.fromTextArea(ta, {
      mode: "python",
      lineNumbers: true,
      indentUnit: 4,
      tabSize: 4,
      indentWithTabs: false,
      matchBrackets: true,
      theme: getRenderedScheme() === "dark" ? "material-darker" : "default",
      extraKeys: {
        Tab: (cm) => {
          if (cm.somethingSelected()) cm.indentSelection("add");
          else cm.replaceSelection("    ", "end");
        },
        "Ctrl-Enter": () => handleRunOop(),
        "Cmd-Enter": () => handleRunOop(),
        "Ctrl-Shift-Enter": () => handleGradeOop(),
        "Cmd-Shift-Enter": () => handleGradeOop(),
      },
    });
    state.cmEditor.on("change", () => {
      const prob = getActiveOopProblem();
      if (prob) {
        state.oopCodes[prob.id] = state.cmEditor.getValue();
        saveState();
      }
    });
    applyEditorFontSize();
    state.cmEditor.refresh();
  }

  function loadCodeMirrorAsync() {
    if (typeof window.CodeMirror !== "undefined") {
      upgradeToCodeMirror();
      return;
    }
    const head = document.head || document.documentElement;
    if (!head) return;

    const addCss = (href) => {
      const link = document.createElement("link");
      link.rel = "stylesheet";
      link.href = href;
      link.onerror = () => {};
      head.appendChild(link);
    };
    addCss("https://cdn.jsdelivr.net/npm/codemirror@5.65.18/lib/codemirror.min.css");
    addCss("https://cdn.jsdelivr.net/npm/codemirror@5.65.18/theme/material-darker.min.css");

    const core = document.createElement("script");
    core.src = "https://cdn.jsdelivr.net/npm/codemirror@5.65.18/lib/codemirror.min.js";
    core.async = true;
    core.onerror = () => {};
    core.onload = () => {
      const pyMode = document.createElement("script");
      pyMode.src = "https://cdn.jsdelivr.net/npm/codemirror@5.65.18/mode/python/python.min.js";
      pyMode.async = true;
      pyMode.onerror = () => {};
      pyMode.onload = () => upgradeToCodeMirror();
      head.appendChild(pyMode);
    };
    head.appendChild(core);
  }

  function switchLeftTab(tab) {
    state.leftTab = tab;
    const tabs = [
      { id: "desc", btn: "#ltab-desc", panel: "#lpanel-desc" },
      { id: "uml", btn: "#ltab-uml", panel: "#lpanel-uml" },
      { id: "sol", btn: "#ltab-sol", panel: "#lpanel-sol" },
      { id: "hist", btn: "#ltab-hist", panel: "#lpanel-hist" },
    ];
    for (const t of tabs) {
      const on = t.id === tab;
      $(t.btn).classList.toggle("active", on);
      $(t.btn).setAttribute("aria-selected", String(on));
      $(t.panel).hidden = !on;
    }
    if (tab === "sol") loadSolutionIntoPanel();
    if (tab === "hist") renderOopHistory();
  }

  function switchDockTab(tab) {
    state.dockTab = tab;
    const tabs = [
      { id: "tests", btn: "#dtab-tests", panel: "#dpanel-tests" },
      { id: "scratch", btn: "#dtab-scratch", panel: "#dpanel-scratch" },
      { id: "result", btn: "#dtab-result", panel: "#dpanel-result" },
    ];
    for (const t of tabs) {
      const on = t.id === tab;
      $(t.btn).classList.toggle("active", on);
      $(t.btn).setAttribute("aria-selected", String(on));
      $(t.panel).hidden = !on;
    }
  }

  async function loadSolutionIntoPanel() {
    const prob = getActiveOopProblem();
    if (!prob) return;
    const codeEl = $("#prob-solution-code");
    if (state.solutionsCache[prob.id]) {
      codeEl.textContent = state.solutionsCache[prob.id];
      return;
    }
    codeEl.textContent = "Đang tải lời giải mẫu...";
    try {
      const res = await fetch(`/api/solution?problem_id=${encodeURIComponent(prob.id)}`);
      const data = await res.json().catch(() => ({}));
      if (res.ok && data.reference_solution) {
        state.solutionsCache[prob.id] = data.reference_solution;
        codeEl.textContent = data.reference_solution;
      } else {
        codeEl.textContent = data.error || `Không tải được lời giải mẫu (HTTP ${res.status}).`;
      }
    } catch (_) {
      codeEl.textContent = "Lỗi tải lời giải mẫu.";
    }
  }

  function renderOopHistory() {
    const prob = getActiveOopProblem();
    const listEl = $("#prob-history-list");
    clearEl(listEl);
    if (!prob) return;
    const items = state.oopHistory[prob.id] || [];
    $("#hist-count").textContent = String(items.length);
    if (!items.length) {
      listEl.appendChild(el("p", "muted-text", "Chưa có lần nộp bài nào cho đề này."));
      return;
    }
    items.slice().reverse().forEach((item) => {
      const row = el("div", "history-row");
      const info = el("div");
      const ok = item.total_score >= item.max_score;
      const badge = el("span", `pill-badge ${ok ? "pill-green" : "pill-amber"}`, `${item.total_score}/${item.max_score}đ (${item.passed_count}/${item.total_count} ý)`);
      info.appendChild(badge);
      info.appendChild(document.createTextNode(` · ${item.time} · ${item.duration_ms} ms`));
      const restoreBtn = el("button", "link-action-btn", "Khôi phục code");
      restoreBtn.type = "button";
      restoreBtn.addEventListener("click", () => {
        state.oopCodes[prob.id] = item.code;
        setOopEditorCode(item.code);
        saveState();
        announce("Đã khôi phục code từ lịch sử nộp.");
      });
      row.appendChild(info);
      row.appendChild(restoreBtn);
      listEl.appendChild(row);
    });
  }

  function renderTestPillsAndDetail() {
    const prob = getActiveOopProblem();
    if (!prob) return;
    const pillsRow = $("#test-pills-row");
    const detailBox = $("#test-detail-box");
    clearEl(pillsRow);
    clearEl(detailBox);

    const lastGrade = state.oopGrades[prob.id];
    const resultsMap = new Map((lastGrade && lastGrade.results ? lastGrade.results : []).map((r) => [r.id, r]));

    if (state.selectedTestIdx >= prob.tests.length) state.selectedTestIdx = 0;

    prob.tests.forEach((t, idx) => {
      const r = resultsMap.get(t.id);
      const pill = el("button", "test-pill");
      pill.type = "button";
      let prefix = "";
      if (r) {
        prefix = r.passed ? "✓ " : "✕ ";
        pill.classList.add(r.passed ? "pass" : "fail");
      }
      if (idx === state.selectedTestIdx) pill.classList.add("active");
      pill.textContent = `${prefix}Ý (${t.id})`;
      pill.addEventListener("click", () => {
        state.selectedTestIdx = idx;
        renderTestPillsAndDetail();
      });
      pillsRow.appendChild(pill);
    });

    const cur = prob.tests[state.selectedTestIdx];
    if (cur) {
      const r = resultsMap.get(cur.id);
      detailBox.appendChild(el("div", "", `${cur.label} (${cur.points} điểm)`));
      if (r) {
        detailBox.appendChild(
          el("div", "muted-text", `Trạng thái: ${r.passed ? `PASS (+${r.earned}đ)` : "FAIL (0đ)"} — ${r.message}`),
        );
      } else {
        detailBox.appendChild(el("div", "muted-text", "Chưa chấm ý này. Nhấn Chấm bài để kiểm tra tự động."));
      }
    }
  }

  function renderActiveOopProblem() {
    const prob = getActiveOopProblem();
    if (!prob) return;
    const idx = state.oopProblems.findIndex((p) => p.id === prob.id);

    $("#oop-total-count").textContent = String(state.oopProblems.length);
    $("#oop-prev-btn").disabled = idx <= 0;
    $("#oop-next-btn").disabled = idx >= state.oopProblems.length - 1;
    $("#oop-breadcrumb").textContent = prob.title;

    $("#prob-title").textContent = prob.title;
    const badges = $("#prob-badges");
    clearEl(badges);
    badges.appendChild(el("span", "pill-badge pill-green", prob.difficulty));
    badges.appendChild(el("span", "pill-badge pill-blue", prob.chapter));
    if (prob.is_exam_focus) badges.appendChild(el("span", "pill-badge pill-amber", "★ Trọng tâm Thi CK"));
    badges.appendChild(el("span", "pill-badge pill-neutral", `${prob.tests.length} test · 4s · ${prob.badge}`));

    $("#prob-summary").textContent = prob.summary;

    const thead = $("#prob-spec-head");
    const tbody = $("#prob-spec-body");
    clearEl(thead);
    clearEl(tbody);
    const hr = el("tr");
    prob.table_headers.forEach((h) => {
      const th = el("th", "", h);
      th.scope = "col";
      hr.appendChild(th);
    });
    thead.appendChild(hr);
    prob.specs_table.forEach((row) => {
      const tr = el("tr");
      row.forEach((cell) => tr.appendChild(el("td", "", cell)));
      tbody.appendChild(tr);
    });

    const reqList = $("#prob-req-list");
    clearEl(reqList);
    prob.requirements.forEach((r) => {
      const li = el("li");
      li.appendChild(el("span", "req-part", r.part));
      li.appendChild(document.createTextNode(r.text));
      reqList.appendChild(li);
    });

    $("#prob-sample-code").textContent = prob.sample_usage;
    $("#prob-uml").textContent = prob.uml_diagram;

    const hintsBox = $("#prob-hints");
    clearEl(hintsBox);
    prob.hints.forEach((h) => {
      const det = el("details", "hint-details");
      det.appendChild(el("summary", "", h.title));
      det.appendChild(el("p", "", h.body));
      hintsBox.appendChild(det);
    });

    setOopEditorCode(state.oopCodes[prob.id] ?? prob.starter_code);
    $("#scratch-editor").value = state.oopScratch[prob.id] ?? prob.sample_usage;

    renderTestPillsAndDetail();
    renderOopHistory();
    if (state.leftTab === "sol") loadSolutionIntoPanel();

    const lastGrade = state.oopGrades[prob.id];
    if (lastGrade) {
      renderOopGradeBanner(lastGrade);
    } else {
      $("#dock-status-text").textContent = "Chưa chạy test";
      $("#grade-banner").className = "grade-banner muted-text";
      $("#grade-banner").textContent = "Nhấn Chạy thử hoặc Chấm bài để xem kết quả chi tiết.";
      clearEl($("#grade-cases-list"));
      $("#console-pre").hidden = true;
    }
    updateTopStatusPills();
  }

  function renderOopGradeBanner(data) {
    const banner = $("#grade-banner");
    const list = $("#grade-cases-list");
    clearEl(list);
    const ac = data.total_score >= data.max_score && data.max_score > 0;
    $("#dock-status-text").textContent = `${data.total_score}/${data.max_score}đ (${data.passed_count}/${data.total_count} PASS) · ${data.duration_ms} ms`;

    banner.className = `grade-banner ${ac ? "pass" : "fail"}`;
    banner.textContent = data.error
      ? `Lỗi thực thi: ${data.error}`
      : `${ac ? "Accepted!" : "Chưa đạt tối đa:"} ${data.total_score}/${data.max_score} điểm (${data.passed_count}/${data.total_count} ý đạt) · ${data.duration_ms} ms`;

    (data.results || []).forEach((r) => {
      const row = el("div", `case-row ${r.passed ? "pass" : "fail"}`);
      row.appendChild(el("strong", "", `${r.passed ? "✓" : "✕"} ${r.label} (${r.earned}/${r.points}đ)`));
      row.appendChild(el("div", "muted-text", r.message));
      list.appendChild(row);
    });

    if (data.stdout) {
      $("#console-pre").hidden = false;
      $("#console-output").textContent = data.stdout;
    } else {
      $("#console-pre").hidden = true;
    }
  }

  async function handleRunOop() {
    const runBtn = $("#run-code-btn");
    const gradeBtn = $("#grade-code-btn");
    runBtn.disabled = true;
    gradeBtn.disabled = true;
    switchDockTab("result");
    $("#dock-status-text").textContent = "Đang chạy thử...";
    clearEl($("#grade-cases-list"));
    const banner = $("#grade-banner");
    banner.className = "grade-banner muted-text";
    banner.textContent = "Đang thực thi mã nguồn trong Python Sandbox...";
    $("#console-pre").hidden = false;
    $("#console-output").textContent = "";

    try {
      const res = await fetch("/api/run", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          code: getOopEditorCode(),
          scratch_code: $("#scratch-editor").value,
        }),
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) {
        $("#dock-status-text").textContent = `Lỗi HTTP ${res.status}`;
        banner.className = "grade-banner fail";
        banner.textContent = data.error || `Lỗi server (HTTP ${res.status}).`;
        $("#console-output").textContent = "";
        return;
      }
      $("#dock-status-text").textContent = `Chạy thử · ${data.duration_ms ?? 0} ms`;
      banner.className = `grade-banner ${data.ok ? "pass" : "fail"}`;
      banner.textContent = data.ok
        ? `Chạy thử thành công (${data.duration_ms} ms)`
        : `Lỗi: ${data.error}`;
      $("#console-output").textContent = data.stdout || "(Không có dữ liệu print() ở stdout.)";
      announce(data.ok ? "Chạy thử thành công." : "Mã nguồn có lỗi.");
    } catch (_) {
      banner.className = "grade-banner fail";
      banner.textContent = "Lỗi kết nối server sandbox.";
    } finally {
      runBtn.disabled = false;
      gradeBtn.disabled = false;
    }
  }

  async function handleGradeOop() {
    const prob = getActiveOopProblem();
    if (!prob) return;
    const runBtn = $("#run-code-btn");
    const gradeBtn = $("#grade-code-btn");
    runBtn.disabled = true;
    gradeBtn.disabled = true;
    switchDockTab("result");
    $("#dock-status-text").textContent = "Đang chấm test cases...";

    try {
      const code = getOopEditorCode();
      const res = await fetch("/api/grade", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ problem_id: prob.id, code }),
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) {
        const msg = data.error || `Lỗi chấm bài từ server (HTTP ${res.status}).`;
        $("#dock-status-text").textContent = `Lỗi HTTP ${res.status}`;
        const banner = $("#grade-banner");
        banner.className = "grade-banner fail";
        banner.textContent = msg;
        clearEl($("#grade-cases-list"));
        announce(msg);
        return;
      }
      state.oopGrades[prob.id] = data;
      state.oopHistory[prob.id] = state.oopHistory[prob.id] || [];
      state.oopHistory[prob.id].push({
        time: new Date().toLocaleTimeString("vi-VN"),
        total_score: data.total_score,
        max_score: data.max_score,
        passed_count: data.passed_count,
        total_count: data.total_count,
        duration_ms: data.duration_ms,
        code,
      });
      if (state.oopHistory[prob.id].length > 12) {
        state.oopHistory[prob.id].shift();
      }
      renderOopGradeBanner(data);
      renderTestPillsAndDetail();
      renderOopHistory();
      updateTopStatusPills();
      saveState();
      announce(`Đã chấm bài ${prob.code_tag}: ${data.total_score}/${data.max_score} điểm.`);
    } catch (_) {
      $("#dock-status-text").textContent = "Lỗi kết nối khi chấm bài.";
      const banner = $("#grade-banner");
      banner.className = "grade-banner fail";
      banner.textContent = "Không thể kết nối server để chấm bài.";
    } finally {
      runBtn.disabled = false;
      gradeBtn.disabled = false;
    }
  }

  function renderDrawerList() {
    const list = $("#drawer-list");
    clearEl(list);
    state.oopProblems.forEach((p) => {
      const btn = el("button", `drawer-item${p.id === state.activeProblemId ? " active" : ""}`);
      btn.type = "button";
      const g = state.oopGrades[p.id];
      const top = el("div", "spec-box-head");
      top.appendChild(el("strong", "", p.title));
      if (g) {
        const ac = g.total_score >= g.max_score;
        top.appendChild(el("span", `pill-badge ${ac ? "pill-green" : "pill-amber"}`, `${g.total_score}/${g.max_score}`));
      }
      btn.appendChild(top);
      btn.appendChild(el("div", "muted-text", `${p.difficulty} · ${p.chapter}`));
      btn.addEventListener("click", () => {
        state.activeProblemId = p.id;
        state.selectedTestIdx = 0;
        saveState();
        renderActiveOopProblem();
        $("#drawer-dialog").close();
      });
      list.appendChild(btn);
    });
  }

  function setupSplitResizer() {
    const resizer = $("#split-resizer");
    const split = $("#ide-split");
    if (!resizer || !split) return;
    let dragging = false;
    resizer.addEventListener("pointerdown", (e) => {
      if (window.innerWidth <= 920) return;
      dragging = true;
      resizer.classList.add("dragging");
      resizer.setPointerCapture(e.pointerId);
    });
    resizer.addEventListener("pointermove", (e) => {
      if (!dragging) return;
      const rect = split.getBoundingClientRect();
      const pct = Math.min(62, Math.max(25, ((e.clientX - rect.left) / rect.width) * 100));
      split.style.gridTemplateColumns = `${pct.toFixed(1)}% 6px minmax(360px, 1fr)`;
    });
    const endDrag = () => {
      if (!dragging) return;
      dragging = false;
      resizer.classList.remove("dragging");
      if (state.cmEditor) state.cmEditor.refresh();
    };
    resizer.addEventListener("pointerup", endDrag);
    resizer.addEventListener("pointercancel", endDrag);
  }

  // ==================== VIEW 2: ĐỌC CODE & TRACE TAY ====================
  function getFilteredTraces() {
    return state.traces.filter((t) => state.traceTopicFilter === "all" || t.topic === state.traceTopicFilter);
  }

  function renderTraceView() {
    const filtered = getFilteredTraces();
    const list = $("#trace-list");
    clearEl(list);

    if (!filtered.some((t) => t.id === state.activeTraceId) && filtered.length) {
      state.activeTraceId = filtered[0].id;
    }

    filtered.forEach((t) => {
      const res = state.traceResults[t.id];
      const item = el("button", "trace-item");
      item.type = "button";
      if (t.id === state.activeTraceId) item.classList.add("active");
      if (res && res.correct) item.classList.add("solved");
      item.appendChild(el("span", "", t.title));
      item.appendChild(el("span", "muted-text", res && res.correct ? "✓" : t.difficulty));
      item.addEventListener("click", () => {
        state.activeTraceId = t.id;
        saveState();
        renderTraceView();
      });
      list.appendChild(item);
    });

    const cur = state.traces.find((t) => t.id === state.activeTraceId) || filtered[0];
    if (!cur) return;

    const curIdx = filtered.findIndex((t) => t.id === cur.id);
    $("#trace-prev-btn").disabled = curIdx <= 0;
    $("#trace-next-btn").disabled = curIdx >= filtered.length - 1;

    const badges = $("#trace-badges");
    clearEl(badges);
    badges.appendChild(el("span", "pill-badge pill-green", cur.difficulty));
    badges.appendChild(el("span", "pill-badge pill-blue", cur.topic));
    $("#trace-title").textContent = cur.title;
    $("#trace-code").textContent = cur.code;
    $("#trace-hint-text").textContent = cur.hint;
    $("#trace-hint-details").open = false;
    $("#trace-user-input").value = state.traceInputs[cur.id] ?? "";

    const fb = $("#trace-feedback");
    clearEl(fb);
    const saved = state.traceResults[cur.id];
    if (saved) {
      fb.hidden = false;
      fb.className = `trace-feedback ${saved.correct ? "pass" : "fail"}`;
      fb.appendChild(el("strong", "", saved.correct ? "✓ Chính xác! Bạn trace rất chuẩn." : "✕ Chưa khớp kết quả chuẩn."));
      fb.appendChild(el("div", "", `Đáp án chuẩn:\n`));
      const expPre = el("pre", "code-pre");
      expPre.appendChild(el("code", "", saved.expected_output));
      fb.appendChild(expPre);
      fb.appendChild(el("div", "explanation-box", saved.explanation));
    } else {
      fb.hidden = true;
    }
  }

  async function handleCheckTrace() {
    const cur = state.traces.find((t) => t.id === state.activeTraceId);
    if (!cur) return;
    const userOut = $("#trace-user-input").value;
    state.traceInputs[cur.id] = userOut;
    const fb = $("#trace-feedback");
    try {
      const res = await fetch("/api/trace/check", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ trace_id: cur.id, user_output: userOut }),
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) {
        clearEl(fb);
        fb.hidden = false;
        fb.className = "trace-feedback fail";
        fb.appendChild(el("strong", "", data.error || `Không kiểm tra được đáp án (HTTP ${res.status}).`));
        return;
      }
      state.traceResults[cur.id] = data;
      saveState();
      renderTraceView();
      announce(data.correct ? "Đáp án Trace chính xác." : "Đáp án Trace chưa đúng.");
    } catch (_) {
      clearEl(fb);
      fb.hidden = false;
      fb.className = "trace-feedback fail";
      fb.appendChild(el("strong", "", "Lỗi kết nối server khi kiểm tra đáp án Trace."));
    }
  }

  async function handleRunTraceOnSandbox() {
    const cur = state.traces.find((t) => t.id === state.activeTraceId);
    if (!cur) return;
    const fb = $("#trace-feedback");
    clearEl(fb);
    fb.hidden = false;
    fb.className = "trace-feedback";
    fb.appendChild(el("div", "muted-text", "Đang chạy đoạn code trong Python Sandbox..."));
    try {
      const res = await fetch("/api/run", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ code: cur.code }),
      });
      const data = await res.json().catch(() => ({}));
      clearEl(fb);
      if (!res.ok) {
        fb.className = "trace-feedback fail";
        fb.appendChild(el("strong", "", data.error || `Lỗi chạy Sandbox (HTTP ${res.status}).`));
        return;
      }
      fb.appendChild(el("strong", "", `Output thật từ Python (${data.duration_ms} ms):`));
      const pre = el("pre", "code-pre");
      pre.appendChild(el("code", "", data.ok ? data.stdout : data.error));
      fb.appendChild(pre);
    } catch (_) {
      clearEl(fb);
      fb.className = "trace-feedback fail";
      fb.appendChild(el("strong", "", "Lỗi kết nối server Sandbox."));
    }
  }

  // ==================== VIEW 3: TRẮC NGHIỆM 120 CÂU (LUYỆN TẬP) ====================
  function getOrderedMcqs() {
    const map = new Map(state.questions.map((q) => [q.id, q]));
    if (state.mcqOrder.length === state.questions.length) {
      const list = state.mcqOrder.map((id) => map.get(id)).filter(Boolean);
      if (list.length === state.questions.length) return list;
    }
    return state.questions;
  }

  function getFilteredMcqs() {
    return getOrderedMcqs().filter((q) => {
      if (state.mcqTopicFilter !== "all" && q.topic !== state.mcqTopicFilter) return false;
      if (state.mcqDiffFilter !== "all" && q.difficulty !== state.mcqDiffFilter) return false;
      if (state.mcqStatusFilter === "unanswered" && state.mcqAnswers[q.id] !== undefined) return false;
      if (state.mcqStatusFilter === "wrong") {
        const c = state.mcqChecks[q.id];
        if (!c || c.correct) return false;
      }
      if (state.mcqStatusFilter === "flagged" && !state.mcqFlags[q.id]) return false;
      return true;
    });
  }

  function buildPracticeMcqCard(q, indexNum, totalNum) {
    const card = el("article", "pane-card q-card");
    const head = el("div", "q-head");
    const meta = el("div", "q-meta");
    meta.appendChild(el("span", "q-num", `Câu ${indexNum}/${totalNum} (#${q.id})`));
    meta.appendChild(el("span", "pill-badge pill-blue", q.topic));
    meta.appendChild(el("span", "pill-badge pill-neutral", q.difficulty));

    const flagged = Boolean(state.mcqFlags[q.id]);
    const flagBtn = el("button", `flag-btn${flagged ? " flagged" : ""}`, flagged ? "Đã đánh dấu" : "Đánh dấu");
    flagBtn.type = "button";
    flagBtn.addEventListener("click", () => {
      if (state.mcqFlags[q.id]) delete state.mcqFlags[q.id];
      else state.mcqFlags[q.id] = true;
      saveState();
      renderMcqPractice();
    });

    head.appendChild(meta);
    head.appendChild(flagBtn);
    card.appendChild(head);
    card.appendChild(el("p", "q-text", q.question));

    if (q.code) {
      const pre = el("pre", "code-pre scroller");
      pre.setAttribute("role", "region");
      pre.tabIndex = 0;
      pre.appendChild(el("code", "", q.code));
      card.appendChild(pre);
    }

    const opts = el("div", "options-group");
    const selected = state.mcqAnswers[q.id];
    const check = state.mcqChecks[q.id];

    q.options.forEach((txt, idx) => {
      const btn = el("button", "option-btn");
      btn.type = "button";
      const isSel = selected === idx;
      if (isSel) btn.classList.add("selected");
      if (check) {
        if (idx === check.correct_answer) btn.classList.add("correct");
        else if (isSel && !check.correct) btn.classList.add("wrong");
      }
      btn.appendChild(el("span", "option-letter", LETTERS[idx]));
      btn.appendChild(el("span", "", txt));
      btn.addEventListener("click", () => handleSelectPracticeOption(q.id, idx));
      opts.appendChild(btn);
    });
    card.appendChild(opts);

    if (check) {
      const exp = el("div", "explanation-box");
      const prefix = check.correct
        ? `✓ Chính xác (${LETTERS[check.correct_answer]}). `
        : `✕ Chưa đúng — Đáp án đúng: ${LETTERS[check.correct_answer]}. `;
      exp.appendChild(el("strong", "", prefix));
      exp.appendChild(document.createTextNode(check.explanation));
      card.appendChild(exp);
    }
    return card;
  }

  async function handleSelectPracticeOption(qid, idx) {
    state.mcqAnswers[qid] = idx;
    state.currentMcqId = qid;
    try {
      const res = await fetch("/api/mcq/check", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question_id: qid, selected: idx }),
      });
      const data = await res.json().catch(() => ({}));
      if (res.ok && typeof data.correct === "boolean") {
        state.mcqChecks[qid] = data;
      } else {
        announce(data.error || `Không kiểm tra được đáp án (HTTP ${res.status}).`);
      }
    } catch (_) {
      announce("Lỗi kết nối server khi kiểm tra đáp án trắc nghiệm.");
    }
    saveState();
    renderMcqPractice();
  }

  function renderMcqPractice() {
    const ordered = getOrderedMcqs();
    const total = ordered.length || 120;
    const answeredCount = Object.keys(state.mcqAnswers).length;
    const correctCount = Object.values(state.mcqChecks).filter((c) => c && c.correct).length;
    const wrongCount = Object.values(state.mcqChecks).filter((c) => c && !c.correct).length;
    const flagCount = Object.keys(state.mcqFlags).filter((k) => state.mcqFlags[k]).length;

    $("#mcq-correct-chip").textContent = `Đúng: ${correctCount}`;
    $("#mcq-wrong-chip").textContent = `Sai: ${wrongCount}`;
    $("#mcq-flag-count").textContent = `${flagCount} đánh dấu`;
    $("#mcq-progress").max = total;
    $("#mcq-progress").value = answeredCount;
    $("#mcq-progress-label").textContent = `${answeredCount} / ${total} câu`;
    updateTopStatusPills();

    const grid = $("#mcq-grid");
    clearEl(grid);
    ordered.forEach((q, idx) => {
      const cell = el("button", "grid-cell", String(idx + 1));
      cell.type = "button";
      const chk = state.mcqChecks[q.id];
      if (chk) cell.classList.add(chk.correct ? "ok" : "err");
      else if (state.mcqAnswers[q.id] !== undefined) cell.classList.add("done");
      if (state.mcqFlags[q.id]) cell.classList.add("flg");
      if (q.id === state.currentMcqId) cell.classList.add("curr");
      cell.addEventListener("click", () => {
        state.currentMcqId = q.id;
        saveState();
        renderMcqPractice();
      });
      grid.appendChild(cell);
    });

    const host = $("#mcq-cards-host");
    clearEl(host);
    const filtered = getFilteredMcqs();
    const indexMap = new Map(ordered.map((q, i) => [q.id, i + 1]));
    const pager = $("#mcq-pager");

    if (!filtered.length) {
      host.appendChild(el("div", "pane-card q-card muted-text", "Không có câu nào khớp bộ lọc hiện tại."));
      pager.hidden = true;
      return;
    }

    if (state.mcqViewMode === "single") {
      let curIdx = filtered.findIndex((q) => q.id === state.currentMcqId);
      if (curIdx === -1) {
        curIdx = 0;
        state.currentMcqId = filtered[0].id;
      }
      const q = filtered[curIdx];
      host.appendChild(buildPracticeMcqCard(q, indexMap.get(q.id), total));
      pager.hidden = false;
      $("#mcq-prev-btn").disabled = curIdx <= 0;
      $("#mcq-next-btn").disabled = curIdx >= filtered.length - 1;
    } else {
      filtered.forEach((q) => host.appendChild(buildPracticeMcqCard(q, indexMap.get(q.id), total)));
      pager.hidden = true;
    }
  }

  function movePracticeMcq(delta) {
    const filtered = getFilteredMcqs();
    if (!filtered.length) return;
    let idx = filtered.findIndex((q) => q.id === state.currentMcqId);
    if (idx === -1) idx = 0;
    const next = idx + delta;
    if (next >= 0 && next < filtered.length) {
      state.currentMcqId = filtered[next].id;
      saveState();
      renderMcqPractice();
    }
  }

  // ==================== VIEW 4: THI THỬ 90 PHÚT ====================
  function renderExamLobby() {
    $("#exam-lobby").hidden = false;
    $("#exam-active").hidden = true;
    $("#exam-result").hidden = true;

    const box = $("#exam-history-box");
    clearEl(box);
    if (!state.examHistory.length) {
      box.appendChild(el("p", "muted-text", "Bạn chưa hoàn thành bài thi thử nào."));
      return;
    }
    const tbl = el("table", "spec-table");
    const thead = el("thead");
    const hr = el("tr");
    ["Thời điểm nộp", "Đề OOP", "Trắc nghiệm", "Tự luận OOP", "Tổng điểm"].forEach((t) => {
      const th = el("th", "", t);
      th.scope = "col";
      hr.appendChild(th);
    });
    thead.appendChild(hr);
    tbl.appendChild(thead);

    const tbody = el("tbody");
    state.examHistory.slice().reverse().forEach((item) => {
      const tr = el("tr");
      tr.appendChild(el("td", "", item.time));
      tr.appendChild(el("td", "", item.oopTitle));
      tr.appendChild(el("td", "", `${item.mcqScore}/10 (${item.mcqCorrect}/${item.mcqTotal})`));
      tr.appendChild(el("td", "", `${item.oopScore}/10`));
      tr.appendChild(el("td", "", `${item.combined}/10`));
      tbody.appendChild(tr);
    });
    tbl.appendChild(tbody);
    box.appendChild(tbl);
  }

  function formatMMSS(sec) {
    const m = Math.floor(sec / 60);
    const s = sec % 60;
    return `${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
  }

  function startExamTimer() {
    if (state.examTimer) clearInterval(state.examTimer);
    const updateClock = () => {
      if (!state.examSession) return;
      $("#exam-timer-text").textContent = formatMMSS(state.examSession.remainingSec);
      $("#exam-timer-pill").classList.toggle("warning", state.examSession.remainingSec <= 300);
    };
    updateClock();
    state.examTimer = setInterval(() => {
      if (!state.examSession) {
        clearInterval(state.examTimer);
        return;
      }
      if (state.examSession.remainingSec > 0) {
        state.examSession.remainingSec -= 1;
        updateClock();
      } else {
        clearInterval(state.examTimer);
        announce("Hết giờ thi 90 phút! Đang tự động nộp bài.");
        submitActiveExam();
      }
    }, 1000);
  }

  async function startNewMockExam() {
    const pickedOop = $("#exam-oop-picker").value;
    const btn = $("#start-exam-btn");
    btn.disabled = true;
    try {
      const res = await fetch("/api/exam/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ oop_problem_id: pickedOop }),
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok || !Array.isArray(data.question_ids)) {
        announce(data.error || `Không tạo được đề thi (HTTP ${res.status}).`);
        return;
      }
      const prob = state.oopProblems.find((p) => p.id === data.oop_problem_id) || state.oopProblems[0];
      if (!prob) {
        announce("Chưa có dữ liệu đề OOP để bắt đầu thi.");
        return;
      }

      state.examResult = null;
      state.examSession = {
        questionIds: data.question_ids,
        oopProblem: prob,
        answers: {},
        code: prob.starter_code,
        remainingSec: data.duration_minutes * 60,
        activePart: 1,
        curIdx: 0,
      };
      $("#exam-lobby").hidden = true;
      $("#exam-active").hidden = false;
      $("#exam-result").hidden = true;
      $("#ex-code-editor").value = prob.starter_code;
      $("#ex-console-out").textContent = "Nhấn Chạy thử để kiểm tra code của bạn trước khi nộp bài.";

      renderActiveExam();
      startExamTimer();
      announce("Đã bắt đầu bài thi thử 90 phút.");
    } catch (_) {
      announce("Không thể tạo đề thi mới.");
    } finally {
      btn.disabled = false;
    }
  }

  function renderActiveExam() {
    const sess = state.examSession;
    if (!sess) return;
    const isP1 = sess.activePart === 1;
    $("#ex-part1-btn").classList.toggle("active", isP1);
    $("#ex-part2-btn").classList.toggle("active", !isP1);
    $("#exam-part1").hidden = !isP1;
    $("#exam-part2").hidden = isP1;

    const ansCount = Object.keys(sess.answers).length;
    $("#ex-ans-count").textContent = String(ansCount);

    const qMap = new Map(state.questions.map((q) => [q.id, q]));
    const grid = $("#ex-grid");
    clearEl(grid);
    sess.questionIds.forEach((qid, idx) => {
      const cell = el("button", "grid-cell", String(idx + 1));
      cell.type = "button";
      if (sess.answers[qid] !== undefined) cell.classList.add("done");
      if (idx === sess.curIdx) cell.classList.add("curr");
      cell.addEventListener("click", () => {
        sess.curIdx = idx;
        renderActiveExam();
      });
      grid.appendChild(cell);
    });

    const curQid = sess.questionIds[sess.curIdx];
    const q = qMap.get(curQid);
    const host = $("#exam-mcq-host");
    clearEl(host);
    if (q) {
      const card = el("article", "pane-card q-card");
      const head = el("div", "q-head");
      const meta = el("div", "q-meta");
      meta.appendChild(el("span", "q-num", `Câu ${sess.curIdx + 1}/${sess.questionIds.length}`));
      meta.appendChild(el("span", "pill-badge pill-blue", q.topic));
      head.appendChild(meta);
      card.appendChild(head);
      card.appendChild(el("p", "q-text", q.question));
      if (q.code) {
        const pre = el("pre", "code-pre scroller");
        pre.appendChild(el("code", "", q.code));
        card.appendChild(pre);
      }
      const opts = el("div", "options-group");
      q.options.forEach((txt, idx) => {
        const btn = el("button", `option-btn${sess.answers[q.id] === idx ? " selected" : ""}`);
        btn.type = "button";
        btn.appendChild(el("span", "option-letter", LETTERS[idx]));
        btn.appendChild(el("span", "", txt));
        btn.addEventListener("click", () => {
          sess.answers[q.id] = idx;
          renderActiveExam();
        });
        opts.appendChild(btn);
      });
      card.appendChild(opts);
      host.appendChild(card);
    }

    $("#ex-pos-label").textContent = `Câu ${sess.curIdx + 1} / ${sess.questionIds.length}`;
    $("#ex-prev-btn").disabled = sess.curIdx <= 0;
    $("#ex-next-btn").disabled = sess.curIdx >= sess.questionIds.length - 1;

    // Render OOP part 2
    const prob = sess.oopProblem;
    $("#ex-oop-title").textContent = prob.title;
    $("#ex-oop-summary").textContent = prob.summary;
    const thead = $("#ex-oop-thead");
    const tbody = $("#ex-oop-tbody");
    clearEl(thead);
    clearEl(tbody);
    const hr = el("tr");
    prob.table_headers.forEach((h) => hr.appendChild(el("th", "", h)));
    thead.appendChild(hr);
    prob.specs_table.forEach((row) => {
      const tr = el("tr");
      row.forEach((c) => tr.appendChild(el("td", "", c)));
      tbody.appendChild(tr);
    });
    const reqs = $("#ex-oop-reqs");
    clearEl(reqs);
    prob.requirements.forEach((r) => {
      const li = el("li");
      li.appendChild(el("span", "req-part", r.part));
      li.appendChild(document.createTextNode(r.text));
      reqs.appendChild(li);
    });
  }

  async function submitActiveExam() {
    const sess = state.examSession;
    if (!sess) return;
    if (state.examTimer) clearInterval(state.examTimer);
    $("#submit-exam-btn").disabled = true;

    try {
      const code = $("#ex-code-editor").value;
      const res = await fetch("/api/exam/submit", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          question_ids: sess.questionIds,
          answers: sess.answers,
          problem_id: sess.oopProblem.id,
          code,
        }),
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok || !data.mcq) {
        announce(data.error || `Lỗi chấm bài thi từ server (HTTP ${res.status}).`);
        return;
      }
      state.examResult = {
        ...data,
        questionIds: sess.questionIds,
        oopTitle: sess.oopProblem.title,
        time: new Date().toLocaleString("vi-VN"),
      };
      state.examHistory.push({
        time: state.examResult.time,
        oopTitle: sess.oopProblem.code_tag,
        mcqScore: data.mcq.score_10,
        mcqCorrect: data.mcq.correct_count,
        mcqTotal: data.mcq.total,
        oopScore: data.oop ? data.oop.total_score : 0,
        combined: data.combined_score,
      });
      if (state.examHistory.length > 20) state.examHistory.shift();
      state.examSession = null;
      saveState();
      renderExamResult();
      announce("Đã nộp bài thi và chấm xong điểm.");
    } catch (_) {
      announce("Lỗi khi nộp bài thi.");
    } finally {
      $("#submit-exam-btn").disabled = false;
    }
  }

  function renderExamResult() {
    const res = state.examResult;
    if (!res) {
      renderExamLobby();
      return;
    }
    $("#exam-lobby").hidden = true;
    $("#exam-active").hidden = true;
    const host = $("#exam-result");
    host.hidden = false;
    clearEl(host);

    const hero = el("div", "pane-card score-hero");
    const c1 = el("div", "score-card");
    c1.appendChild(el("div", "muted-text", "Tổng điểm (50% TN + 50% OOP)"));
    c1.appendChild(el("div", "score-val", `${res.combined_score} / 10`));
    c1.appendChild(el("div", "muted-text", `Nộp lúc: ${res.time}`));

    const c2 = el("div", "score-card");
    c2.appendChild(el("div", "muted-text", "Phần I — Trắc nghiệm (50 câu)"));
    c2.appendChild(el("div", "score-val", `${res.mcq.score_10} / 10`));
    c2.appendChild(el("div", "muted-text", `Đúng ${res.mcq.correct_count} / ${res.mcq.total} câu`));

    const c3 = el("div", "score-card");
    c3.appendChild(el("div", "muted-text", `Phần II — ${res.oopTitle}`));
    c3.appendChild(el("div", "score-val", `${res.oop ? res.oop.total_score : 0} / 10`));
    c3.appendChild(el("div", "muted-text", res.oop ? `Đạt ${res.oop.passed_count}/${res.oop.total_count} ý` : ""));

    const c4 = el("div", "score-card");
    c4.appendChild(el("div", "muted-text", "Hành động"));
    const backBtn = el("button", "btn-green", "Quay về phòng thi thử");
    backBtn.type = "button";
    backBtn.style.marginTop = "8px";
    backBtn.addEventListener("click", renderExamLobby);
    c4.appendChild(backBtn);

    hero.appendChild(c1);
    hero.appendChild(c2);
    hero.appendChild(c3);
    hero.appendChild(c4);
    host.appendChild(hero);

    if (res.oop && res.oop.results) {
      const oopCard = el("div", "pane-card lobby-history");
      oopCard.appendChild(el("h2", "", "Chi tiết chấm phần Tự luận OOP"));
      if (res.oop.error) {
        const err = el("div", "grade-banner fail", res.oop.error);
        oopCard.appendChild(err);
      }
      const list = el("div", "grade-cases-list");
      res.oop.results.forEach((r) => {
        const row = el("div", `case-row ${r.passed ? "pass" : "fail"}`);
        row.appendChild(el("strong", "", `${r.passed ? "✓" : "✕"} ${r.label} (${r.earned}/${r.points}đ)`));
        row.appendChild(el("div", "muted-text", r.message));
        list.appendChild(row);
      });
      oopCard.appendChild(list);
      host.appendChild(oopCard);
    }

    const topicCard = el("div", "pane-card lobby-history");
    topicCard.appendChild(el("h2", "", "Tỷ lệ đúng theo từng chuyên đề"));
    const wrap = el("div", "table-wrap");
    const tbl = el("table", "spec-table");
    const thead = el("thead");
    const hr = el("tr");
    ["Chuyên đề", "Đúng", "Tổng câu", "Tỷ lệ"].forEach((t) => hr.appendChild(el("th", "", t)));
    thead.appendChild(hr);
    tbl.appendChild(thead);
    const tbody = el("tbody");
    res.mcq.by_topic.forEach((b) => {
      const tr = el("tr");
      const pct = b.total ? Math.round((b.correct / b.total) * 100) : 0;
      tr.appendChild(el("td", "", b.topic));
      tr.appendChild(el("td", "", String(b.correct)));
      tr.appendChild(el("td", "", String(b.total)));
      tr.appendChild(el("td", "", `${pct}%`));
      tbody.appendChild(tr);
    });
    tbl.appendChild(tbody);
    wrap.appendChild(tbl);
    topicCard.appendChild(wrap);
    host.appendChild(topicCard);

    const revCard = el("div", "pane-card lobby-history");
    const revHead = el("div", "spec-box-head");
    revHead.appendChild(el("h2", "", "Chữa bài 50 câu trắc nghiệm"));
    const sel = el("select", "select-compact");
    [
      ["all", "Tất cả (50 câu)"],
      ["wrong", "Chỉ các câu làm sai"],
      ["correct", "Chỉ các câu làm đúng"],
    ].forEach(([v, t]) => {
      const o = el("option", "", t);
      o.value = v;
      if (state.examReviewFilter === v) o.selected = true;
      sel.appendChild(o);
    });
    sel.addEventListener("change", () => {
      state.examReviewFilter = sel.value;
      renderExamResult();
    });
    revHead.appendChild(sel);
    revCard.appendChild(revHead);

    const qMap = new Map(state.questions.map((q) => [q.id, q]));
    const revList = el("div", "mcq-cards-host");
    res.mcq.details.forEach((d) => {
      if (state.examReviewFilter === "wrong" && d.is_correct) return;
      if (state.examReviewFilter === "correct" && !d.is_correct) return;
      const q = qMap.get(d.id);
      if (!q) return;
      const card = el("article", "pane-card q-card");
      const head = el("div", "q-head");
      const meta = el("div", "q-meta");
      meta.appendChild(el("span", "q-num", `Câu #${q.id}`));
      meta.appendChild(el("span", "pill-badge pill-blue", q.topic));
      head.appendChild(meta);
      head.appendChild(el("span", `pill-badge ${d.is_correct ? "pill-green" : "pill-amber"}`, d.is_correct ? "ĐÚNG" : "SAI"));
      card.appendChild(head);
      card.appendChild(el("p", "q-text", q.question));
      if (q.code) {
        const pre = el("pre", "code-pre scroller");
        pre.appendChild(el("code", "", q.code));
        card.appendChild(pre);
      }
      const opts = el("div", "options-group");
      q.options.forEach((txt, idx) => {
        const row = el("div", "option-btn");
        if (idx === d.correct_answer) row.classList.add("correct");
        else if (idx === d.selected && !d.is_correct) row.classList.add("wrong");
        row.appendChild(el("span", "option-letter", LETTERS[idx]));
        row.appendChild(el("span", "", txt));
        opts.appendChild(row);
      });
      card.appendChild(opts);
      const exp = el("div", "explanation-box");
      const chosen = d.selected !== null ? LETTERS[d.selected] : "Chưa chọn";
      exp.appendChild(el("strong", "", `Bạn chọn: ${chosen} | Đáp án đúng: ${LETTERS[d.correct_answer]}. `));
      exp.appendChild(document.createTextNode(d.explanation));
      card.appendChild(exp);
      revList.appendChild(card);
    });
    revCard.appendChild(revList);
    host.appendChild(revCard);
  }

  function showBootstrapError(err) {
    const isStaleServer = err && err.status === 404;
    const msg = isStaleServer
      ? 'Server đang chạy trên port 8000 là phiên bản cũ (thiếu /api/bootstrap). Hãy quay lại terminal đang chạy "python -B app.py", nhấn Ctrl+C để dừng rồi chạy lại "python -B app.py", sau đó bấm "Tải lại trang".'
      : `Không tải được dữ liệu đề thi (${(err && err.message) || "lỗi kết nối"}). Hãy kiểm tra server Python và thử tải lại.`;

    $("#prob-title").textContent = "Không thể tải dữ liệu từ server";
    $("#prob-summary").textContent = msg;
    const badges = $("#prob-badges");
    clearEl(badges);
    const reloadBtn = el("button", "btn-green", "↻ Tải lại trang");
    reloadBtn.type = "button";
    reloadBtn.addEventListener("click", () => window.location.reload());
    badges.appendChild(reloadBtn);

    $("#trace-title").textContent = "Không thể tải dữ liệu Trace từ server";
    const mcqHost = $("#mcq-cards-host");
    clearEl(mcqHost);
    const errCard = el("div", "pane-card q-card");
    errCard.appendChild(el("strong", "", "Không thể tải ngân hàng câu hỏi"));
    errCard.appendChild(el("p", "muted-text", msg));
    mcqHost.appendChild(errCard);
    announce("Không thể tải dữ liệu từ server.");
  }

  // ==================== BOOTSTRAP ====================
  async function bootstrap() {
    loadState();
    setupDialogFallbacks();
    setupSplitResizer();

    // Main nav tabs & theme always work even if backend fetch fails
    $("#nav-oop").addEventListener("click", () => switchMainTab("oop"));
    $("#nav-trace").addEventListener("click", () => switchMainTab("trace"));
    $("#nav-mcq").addEventListener("click", () => switchMainTab("mcq"));
    $("#nav-exam").addEventListener("click", () => switchMainTab("exam"));
    $("#theme-toggle-btn").addEventListener("click", toggleTheme);

    try {
      const res = await fetch("/api/bootstrap", { cache: "no-store" });
      if (!res.ok) {
        const err = new Error(`HTTP ${res.status}`);
        err.status = res.status;
        throw err;
      }
      const data = await res.json();
      if (
        !Array.isArray(data.oop_problems) ||
        !data.oop_problems.length ||
        !Array.isArray(data.questions) ||
        !data.questions.length
      ) {
        throw new Error("Dữ liệu trả về từ server bị rỗng hoặc sai định dạng.");
      }
      state.topics = data.topics || [];
      state.questions = data.questions;
      state.traces = data.traces || [];
      state.oopProblems = data.oop_problems;
      if (state.mcqOrder.length !== state.questions.length) {
        state.mcqOrder = state.questions.map((q) => q.id);
      }
      if (!state.oopProblems.some((p) => p.id === state.activeProblemId)) {
        state.activeProblemId = state.oopProblems[0].id;
      }
    } catch (err) {
      showBootstrapError(err);
      return;
    }

    // Populate filter dropdowns
    state.topics.forEach((t) => {
      const mcqCount = state.questions.filter((q) => q.topic === t).length;
      const o1 = el("option", "", `${t} (${mcqCount})`);
      o1.value = t;
      $("#mcq-topic-filter").appendChild(o1);

      const trCount = state.traces.filter((x) => x.topic === t).length;
      if (trCount > 0) {
        const o2 = el("option", "", `${t} (${trCount})`);
        o2.value = t;
        $("#trace-topic-filter").appendChild(o2);
      }
    });

    state.oopProblems.forEach((p) => {
      const opt = el("option", "", p.title);
      opt.value = p.id;
      $("#exam-oop-picker").appendChild(opt);
    });

    initTextareaEditor();

    // OOP controls
    $("#open-drawer-btn").addEventListener("click", () => {
      renderDrawerList();
      $("#drawer-dialog").showModal();
    });
    $("#oop-prev-btn").addEventListener("click", () => {
      const idx = state.oopProblems.findIndex((p) => p.id === state.activeProblemId);
      if (idx > 0) {
        state.activeProblemId = state.oopProblems[idx - 1].id;
        state.selectedTestIdx = 0;
        saveState();
        renderActiveOopProblem();
      }
    });
    $("#oop-next-btn").addEventListener("click", () => {
      const idx = state.oopProblems.findIndex((p) => p.id === state.activeProblemId);
      if (idx >= 0 && idx < state.oopProblems.length - 1) {
        state.activeProblemId = state.oopProblems[idx + 1].id;
        state.selectedTestIdx = 0;
        saveState();
        renderActiveOopProblem();
      }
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
      const prob = getActiveOopProblem();
      if (!prob) return;
      $("#scratch-editor").value = prob.sample_usage;
      state.oopScratch[prob.id] = prob.sample_usage;
      saveState();
      switchDockTab("scratch");
      announce("Đã nạp ví dụ vào khung Tự chạy thử.");
    });

    $("#scratch-editor").addEventListener("input", () => {
      const prob = getActiveOopProblem();
      if (prob) {
        state.oopScratch[prob.id] = $("#scratch-editor").value;
        saveState();
      }
    });
    $("#clear-scratch-btn").addEventListener("click", () => {
      const prob = getActiveOopProblem();
      $("#scratch-editor").value = "";
      if (prob) {
        state.oopScratch[prob.id] = "";
        saveState();
      }
    });

    $("#apply-template-btn").addEventListener("click", () => {
      const prob = getActiveOopProblem();
      if (!prob) return;
      const mode = $("#template-select").value;
      const code = mode === "starter" ? prob.starter_code : GENERIC_TEMPLATES[mode];
      setOopEditorCode(code);
      state.oopCodes[prob.id] = code;
      saveState();
      announce("Đã áp dụng khung mẫu vào trình soạn thảo.");
    });

    $("#font-dec-btn").addEventListener("click", () => {
      state.editorFontSize = Math.max(12, state.editorFontSize - 1);
      applyEditorFontSize();
      saveState();
    });
    $("#font-inc-btn").addEventListener("click", () => {
      state.editorFontSize = Math.min(22, state.editorFontSize + 1);
      applyEditorFontSize();
      saveState();
    });
    $("#copy-editor-btn").addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(getOopEditorCode());
        announce("Đã sao chép code từ editor.");
      } catch (_) {}
    });
    $("#download-py-btn").addEventListener("click", () => {
      const prob = getActiveOopProblem();
      if (!prob) return;
      const blob = new Blob([getOopEditorCode()], { type: "text/x-python;charset=utf-8" });
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = `${prob.id}.py`;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      URL.revokeObjectURL(url);
    });
    $("#copy-sol-btn").addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText($("#prob-solution-code").textContent);
        announce("Đã sao chép lời giải mẫu.");
      } catch (_) {}
    });
    $("#apply-sol-btn").addEventListener("click", () => {
      const prob = getActiveOopProblem();
      if (!prob) return;
      const sol = $("#prob-solution-code").textContent;
      if (sol) {
        setOopEditorCode(sol);
        state.oopCodes[prob.id] = sol;
        saveState();
        announce("Đã nạp lời giải mẫu vào editor.");
      }
    });

    // Trace controls
    $("#trace-topic-filter").addEventListener("change", (e) => {
      state.traceTopicFilter = e.target.value;
      renderTraceView();
    });
    $("#trace-prev-btn").addEventListener("click", () => {
      const f = getFilteredTraces();
      const idx = f.findIndex((t) => t.id === state.activeTraceId);
      if (idx > 0) {
        state.activeTraceId = f[idx - 1].id;
        renderTraceView();
      }
    });
    $("#trace-next-btn").addEventListener("click", () => {
      const f = getFilteredTraces();
      const idx = f.findIndex((t) => t.id === state.activeTraceId);
      if (idx >= 0 && idx < f.length - 1) {
        state.activeTraceId = f[idx + 1].id;
        renderTraceView();
      }
    });
    $("#trace-check-btn").addEventListener("click", handleCheckTrace);
    $("#trace-run-btn").addEventListener("click", handleRunTraceOnSandbox);

    // Practice MCQ controls
    $("#mcq-topic-filter").addEventListener("change", (e) => {
      state.mcqTopicFilter = e.target.value;
      renderMcqPractice();
    });
    $("#mcq-diff-filter").addEventListener("change", (e) => {
      state.mcqDiffFilter = e.target.value;
      renderMcqPractice();
    });
    $("#mcq-status-filter").addEventListener("change", (e) => {
      state.mcqStatusFilter = e.target.value;
      renderMcqPractice();
    });
    $("#mcq-single-btn").addEventListener("click", () => {
      state.mcqViewMode = "single";
      $("#mcq-single-btn").classList.add("active");
      $("#mcq-single-btn").setAttribute("aria-pressed", "true");
      $("#mcq-all-btn").classList.remove("active");
      $("#mcq-all-btn").setAttribute("aria-pressed", "false");
      saveState();
      renderMcqPractice();
    });
    $("#mcq-all-btn").addEventListener("click", () => {
      state.mcqViewMode = "all";
      $("#mcq-all-btn").classList.add("active");
      $("#mcq-all-btn").setAttribute("aria-pressed", "true");
      $("#mcq-single-btn").classList.remove("active");
      $("#mcq-single-btn").setAttribute("aria-pressed", "false");
      saveState();
      renderMcqPractice();
    });
    $("#mcq-shuffle-btn").addEventListener("click", () => {
      const ids = state.questions.map((q) => q.id);
      for (let i = ids.length - 1; i > 0; i -= 1) {
        const j = Math.floor(Math.random() * (i + 1));
        [ids[i], ids[j]] = [ids[j], ids[i]];
      }
      state.mcqOrder = ids;
      state.currentMcqId = ids[0];
      saveState();
      renderMcqPractice();
      announce("Đã trộn ngẫu nhiên 120 câu hỏi.");
    });
    $("#mcq-reset-wrong-btn").addEventListener("click", () => {
      for (const [qid, chk] of Object.entries(state.mcqChecks)) {
        if (chk && !chk.correct) {
          delete state.mcqChecks[qid];
          delete state.mcqAnswers[qid];
        }
      }
      saveState();
      renderMcqPractice();
      announce("Đã xóa kết quả các câu làm sai để bạn làm lại.");
    });
    $("#mcq-prev-btn").addEventListener("click", () => movePracticeMcq(-1));
    $("#mcq-next-btn").addEventListener("click", () => movePracticeMcq(1));

    // Phím tắt trên tab Trắc nghiệm
    document.addEventListener("keydown", (e) => {
      if (state.activeNav !== "mcq" || state.mcqViewMode !== "single") return;
      const tag = document.activeElement ? document.activeElement.tagName : "";
      if (tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT") return;
      if (document.querySelector("dialog[open]")) return;
      if (e.key === "ArrowLeft") {
        e.preventDefault();
        movePracticeMcq(-1);
      } else if (e.key === "ArrowRight") {
        e.preventDefault();
        movePracticeMcq(1);
      } else if (["1", "2", "3", "4"].includes(e.key)) {
        handleSelectPracticeOption(state.currentMcqId, Number(e.key) - 1);
      } else if (e.key.toLowerCase() === "f") {
        if (state.mcqFlags[state.currentMcqId]) delete state.mcqFlags[state.currentMcqId];
        else state.mcqFlags[state.currentMcqId] = true;
        saveState();
        renderMcqPractice();
      }
    });

    // Mock exam controls
    $("#start-exam-btn").addEventListener("click", startNewMockExam);
    $("#ex-part1-btn").addEventListener("click", () => {
      if (!state.examSession) return;
      state.examSession.activePart = 1;
      renderActiveExam();
    });
    $("#ex-part2-btn").addEventListener("click", () => {
      if (!state.examSession) return;
      state.examSession.activePart = 2;
      renderActiveExam();
    });
    $("#ex-prev-btn").addEventListener("click", () => {
      if (state.examSession && state.examSession.curIdx > 0) {
        state.examSession.curIdx -= 1;
        renderActiveExam();
      }
    });
    $("#ex-next-btn").addEventListener("click", () => {
      if (state.examSession && state.examSession.curIdx < state.examSession.questionIds.length - 1) {
        state.examSession.curIdx += 1;
        renderActiveExam();
      }
    });
    $("#ex-run-btn").addEventListener("click", async () => {
      const code = $("#ex-code-editor").value;
      $("#ex-console-out").textContent = "Đang chạy thử...";
      try {
        const res = await fetch("/api/run", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ code }),
        });
        const data = await res.json().catch(() => ({}));
        if (!res.ok) {
          $("#ex-console-out").textContent = data.error || `Lỗi chạy thử từ server (HTTP ${res.status}).`;
          return;
        }
        $("#ex-console-out").textContent = data.ok ? data.stdout || "(Chạy xong, không có output)" : data.error;
      } catch (_) {
        $("#ex-console-out").textContent = "Lỗi kết nối server sandbox.";
      }
    });

    const submitDialog = $("#submit-dialog");
    $("#submit-exam-btn").addEventListener("click", () => {
      if (!state.examSession) return;
      const ans = Object.keys(state.examSession.answers).length;
      $("#submit-dialog-desc").textContent =
        `Bạn đã chọn ${ans}/50 câu trắc nghiệm và viết bài OOP (${state.examSession.oopProblem.code_tag}). Xác nhận nộp bài?`;
      submitDialog.showModal();
    });
    submitDialog.addEventListener("close", () => {
      const val = submitDialog.returnValue;
      submitDialog.returnValue = "";
      if (val === "confirm") submitActiveExam();
    });

    const cancelDialog = $("#cancel-dialog");
    $("#cancel-exam-btn").addEventListener("click", () => cancelDialog.showModal());
    cancelDialog.addEventListener("close", () => {
      const val = cancelDialog.returnValue;
      cancelDialog.returnValue = "";
      if (val === "exit") {
        if (state.examTimer) clearInterval(state.examTimer);
        state.examSession = null;
        renderExamLobby();
      }
    });

    if (state.mcqViewMode === "all") {
      $("#mcq-all-btn").classList.add("active");
      $("#mcq-all-btn").setAttribute("aria-pressed", "true");
      $("#mcq-single-btn").classList.remove("active");
      $("#mcq-single-btn").setAttribute("aria-pressed", "false");
    }

    renderActiveOopProblem();
    renderTraceView();
    renderMcqPractice();
    renderExamLobby();
    updateTopStatusPills();
    loadCodeMirrorAsync();
  }

  document.addEventListener("DOMContentLoaded", bootstrap);
})();
