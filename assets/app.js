(function () {
  const config = window.SI_APP_CONFIG || {};
  const rawSetId = String(config.setId || "default");
  const setId = rawSetId.toLowerCase().replace(/[^a-z0-9_-]/g, "_");
  const setLabel = String(config.setLabel || "Simulador de test");

  const STORAGE_FAILED = `si_tests_${setId}_failed_v1`;
  const STORAGE_HISTORY = `si_tests_${setId}_history_v1`;
  const STORAGE_SETTINGS = `si_tests_${setId}_settings_v1`;

  const QUESTIONS = Array.isArray(window.SI_QUESTIONS) ? window.SI_QUESTIONS : [];
  const UNIT_TITLES = window.SI_UNIT_TITLES || {};

  if (!QUESTIONS.length) {
    alert("No se han cargado las preguntas de este set.");
    return;
  }

  const availableUnits = getAvailableUnits();

  const state = {
    mode: "unit",
    unit: availableUnits[0] || 1,
    questionCount: 20,
    currentIndex: 0,
    activeQuestions: [],
    answers: [],
  };

  const el = {
    datasetTitle: document.getElementById("dataset-title"),
    datasetSubtitle: document.getElementById("dataset-subtitle"),
    viewHome: document.getElementById("view-home"),
    viewTest: document.getElementById("view-test"),
    viewResults: document.getElementById("view-results"),
    setupForm: document.getElementById("setup-form"),
    unitSelect: document.getElementById("unit-select"),
    questionCount: document.getElementById("question-count"),
    failedCount: document.getElementById("failed-count"),
    historyCount: document.getElementById("history-count"),
    testMeta: document.getElementById("test-meta"),
    questionBox: document.getElementById("question-box"),
    prevBtn: document.getElementById("prev-btn"),
    nextBtn: document.getElementById("next-btn"),
    finishBtn: document.getElementById("finish-btn"),
    scoreBox: document.getElementById("score-box"),
    reviewBox: document.getElementById("review-box"),
    restartBtn: document.getElementById("restart-btn"),
  };

  function readJson(key, fallback) {
    try {
      const raw = localStorage.getItem(key);
      return raw ? JSON.parse(raw) : fallback;
    } catch (err) {
      return fallback;
    }
  }

  function writeJson(key, value) {
    localStorage.setItem(key, JSON.stringify(value));
  }

  function getFailedMap() {
    return readJson(STORAGE_FAILED, {});
  }

  function getHistory() {
    return readJson(STORAGE_HISTORY, []);
  }

  function setFailedMap(map) {
    writeJson(STORAGE_FAILED, map);
  }

  function setHistory(items) {
    writeJson(STORAGE_HISTORY, items.slice(-50));
  }

  function saveSettings() {
    writeJson(STORAGE_SETTINGS, {
      mode: state.mode,
      unit: state.unit,
      questionCount: state.questionCount,
    });
  }

  function loadSettings() {
    const s = readJson(STORAGE_SETTINGS, null);
    if (!s) return;
    if (["unit", "mixed", "failed"].includes(s.mode)) state.mode = s.mode;
    if (Number.isInteger(s.unit) && availableUnits.includes(s.unit)) state.unit = s.unit;
    if ([10, 15, 20].includes(s.questionCount)) state.questionCount = s.questionCount;
  }

  function setView(name) {
    el.viewHome.classList.toggle("active", name === "home");
    el.viewTest.classList.toggle("active", name === "test");
    el.viewResults.classList.toggle("active", name === "results");
  }

  function getAvailableUnits() {
    const unitSet = new Set();
    QUESTIONS.forEach((q) => {
      if (Number.isInteger(q.unit)) unitSet.add(q.unit);
    });
    return Array.from(unitSet).sort((a, b) => a - b);
  }

  function shuffleCopy(list) {
    const copy = list.slice();
    for (let i = copy.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [copy[i], copy[j]] = [copy[j], copy[i]];
    }
    return copy;
  }

  function sample(list, count) {
    return shuffleCopy(list).slice(0, count);
  }

  function formatDate(isoStr) {
    const d = new Date(isoStr);
    return d.toLocaleString("es-ES");
  }

  function modeLabel(mode) {
    if (mode === "unit") return "Por unidad";
    if (mode === "mixed") return "Mixto";
    return "Falladas";
  }

  function getModePool() {
    if (state.mode === "unit") return QUESTIONS.filter((q) => q.unit === state.unit);
    if (state.mode === "mixed") return QUESTIONS;
    const failedMap = getFailedMap();
    return QUESTIONS.filter((q) => failedMap[q.id]);
  }

  function renderHomeStats() {
    const failedTotal = Object.keys(getFailedMap()).length;
    const history = getHistory();
    el.failedCount.textContent = `Preguntas falladas registradas: ${failedTotal}`;
    el.historyCount.textContent = `Intentos guardados: ${history.length}`;
  }

  function renderQuestion() {
    const q = state.activeQuestions[state.currentIndex];
    const answerIndex = state.answers[state.currentIndex];
    const pos = state.currentIndex + 1;
    const total = state.activeQuestions.length;
    const modeText = state.mode === "unit" ? `${modeLabel(state.mode)} - Unidad ${state.unit}` : modeLabel(state.mode);

    el.testMeta.textContent = `${setLabel} | ${modeText} | Pregunta ${pos}/${total}`;

    let html = `<h3>${escapeHtml(q.statement)}</h3>`;
    html += `<p class="muted">Referencia: ${escapeHtml(q.topicRef)}</p>`;
    html += "<ul>";
    q.options.forEach((opt, idx) => {
      const checked = answerIndex === idx ? "checked" : "";
      html += `<li><label><input type="radio" name="answer" value="${idx}" ${checked} /> <span>${escapeHtml(opt)}</span></label></li>`;
    });
    html += "</ul>";

    el.questionBox.innerHTML = html;
    el.prevBtn.disabled = state.currentIndex === 0;
    el.nextBtn.disabled = state.currentIndex >= total - 1;
  }

  function storeCurrentAnswer() {
    const checked = el.questionBox.querySelector("input[name='answer']:checked");
    if (!checked) return;
    state.answers[state.currentIndex] = Number(checked.value);
  }

  function updateFailedAndHistory(result) {
    const failedMap = getFailedMap();
    result.review.forEach((item) => {
      if (!item.correct) {
        failedMap[item.id] = (failedMap[item.id] || 0) + 1;
      } else if (failedMap[item.id]) {
        failedMap[item.id] -= 1;
        if (failedMap[item.id] <= 0) delete failedMap[item.id];
      }
    });
    setFailedMap(failedMap);

    const history = getHistory();
    history.push({
      date: new Date().toISOString(),
      setId,
      mode: state.mode,
      unit: state.mode === "unit" ? state.unit : null,
      total: result.total,
      correct: result.correct,
      wrong: result.wrong,
      score: result.score,
      percent: result.percent,
    });
    setHistory(history);
  }

  function evaluateTest() {
    const review = state.activeQuestions.map((q, idx) => {
      const selected = state.answers[idx];
      const correct = selected === q.correctIndex;
      return {
        id: q.id,
        statement: q.statement,
        options: q.options,
        selected,
        correctIndex: q.correctIndex,
        correct,
        explanation: q.explanation,
        topicRef: q.topicRef,
      };
    });

    const total = review.length;
    const correct = review.filter((r) => r.correct).length;
    const wrong = total - correct;
    const percent = total ? (correct / total) * 100 : 0;
    const score = total ? (correct / total) * 10 : 0;

    return {
      total,
      correct,
      wrong,
      percent,
      score,
      review,
    };
  }

  function renderResults(result) {
    const history = getHistory();
    const last = history.length ? history[history.length - 1] : null;
    const base = [
      `<p><strong>Nota:</strong> ${result.score.toFixed(2)} / 10</p>`,
      `<p><strong>Aciertos:</strong> ${result.correct} | <strong>Fallos:</strong> ${result.wrong} | <strong>Porcentaje:</strong> ${result.percent.toFixed(1)}%</p>`,
    ];
    if (last) base.push(`<p class="muted">Intento guardado: ${formatDate(last.date)}</p>`);
    el.scoreBox.innerHTML = base.join("");

    const reviewHtml = result.review
      .map((item, idx) => {
        const userText = item.selected == null ? "Sin responder" : item.options[item.selected];
        const className = item.correct ? "ok" : "bad";
        return `
          <article class="review-item ${className}">
            <p><strong>${idx + 1}. ${escapeHtml(item.statement)}</strong></p>
            <p><strong>Tu respuesta:</strong> ${escapeHtml(userText)}</p>
            <p><strong>Respuesta correcta:</strong> ${escapeHtml(item.options[item.correctIndex])}</p>
            <p><strong>Explicacion:</strong> ${escapeHtml(item.explanation)}</p>
            <p class="muted"><strong>Referencia:</strong> ${escapeHtml(item.topicRef)}</p>
          </article>
        `;
      })
      .join("");
    el.reviewBox.innerHTML = reviewHtml;
  }

  function escapeHtml(text) {
    return String(text)
      .replaceAll("&", "&amp;")
      .replaceAll("<", "&lt;")
      .replaceAll(">", "&gt;")
      .replaceAll('"', "&quot;")
      .replaceAll("'", "&#39;");
  }

  function getUnitTitle(unitNumber) {
    const fromMap = UNIT_TITLES[unitNumber] || UNIT_TITLES[String(unitNumber)];
    if (fromMap) return String(fromMap);
    return `Unidad ${unitNumber}`;
  }

  function initUnitSelect() {
    el.unitSelect.innerHTML = availableUnits
      .map((u) => `<option value="${u}">Unidad ${u} - ${escapeHtml(getUnitTitle(u))}</option>`)
      .join("");
  }

  function syncFormFromState() {
    const modeInput = el.setupForm.querySelector(`input[name='mode'][value='${state.mode}']`);
    if (modeInput) modeInput.checked = true;
    el.unitSelect.value = String(state.unit);
    el.questionCount.value = String(state.questionCount);
    el.unitSelect.disabled = state.mode !== "unit";
  }

  function startTest() {
    const pool = getModePool();
    if (!pool.length) {
      alert("No hay preguntas disponibles para este modo. Responde antes algunos tests.");
      return;
    }

    const count = Math.min(state.questionCount, pool.length);
    if (pool.length < state.questionCount) {
      alert(`Solo hay ${pool.length} preguntas disponibles en este modo. Se iniciara con ${count}.`);
    }

    state.activeQuestions = sample(pool, count);
    state.answers = new Array(count).fill(null);
    state.currentIndex = 0;

    renderQuestion();
    setView("test");
  }

  function onSubmitSetup(ev) {
    ev.preventDefault();
    const data = new FormData(el.setupForm);
    state.mode = String(data.get("mode"));
    state.unit = Number(data.get("unit"));
    if (!availableUnits.includes(state.unit)) state.unit = availableUnits[0];
    state.questionCount = Number(data.get("questionCount"));
    saveSettings();
    startTest();
  }

  function onFinish() {
    storeCurrentAnswer();
    const unanswered = state.answers.filter((x) => x == null).length;
    if (unanswered > 0) {
      const ok = confirm(`Hay ${unanswered} preguntas sin responder. Quieres entregar igualmente?`);
      if (!ok) return;
    }

    const result = evaluateTest();
    updateFailedAndHistory(result);
    renderResults(result);
    renderHomeStats();
    setView("results");
  }

  function bindEvents() {
    el.setupForm.addEventListener("submit", onSubmitSetup);
    el.setupForm.addEventListener("change", (ev) => {
      if (ev.target && ev.target.name === "mode") {
        state.mode = ev.target.value;
        el.unitSelect.disabled = state.mode !== "unit";
      }
    });

    el.prevBtn.addEventListener("click", () => {
      storeCurrentAnswer();
      if (state.currentIndex > 0) {
        state.currentIndex -= 1;
        renderQuestion();
      }
    });

    el.nextBtn.addEventListener("click", () => {
      storeCurrentAnswer();
      if (state.currentIndex < state.activeQuestions.length - 1) {
        state.currentIndex += 1;
        renderQuestion();
      }
    });

    el.finishBtn.addEventListener("click", onFinish);
    el.restartBtn.addEventListener("click", () => {
      setView("home");
      renderHomeStats();
    });
  }

  function initBranding() {
    document.title = `${setLabel} | Simulador de test`;
    if (el.datasetTitle) el.datasetTitle.textContent = setLabel;
    if (el.datasetSubtitle) el.datasetSubtitle.textContent = `URL activa: ${window.location.pathname}`;
  }

  function init() {
    initBranding();
    loadSettings();
    initUnitSelect();
    syncFormFromState();
    bindEvents();
    renderHomeStats();
    setView("home");
  }

  init();
})();
