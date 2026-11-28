/* ============================================================
   Análise Cega — lógica do app
   Um veredito por efeito. Nenhum dado de avaliação externa
   é carregado aqui.
   ============================================================ */

const STORAGE_KEY = "ddw-efeitos-cego-v3";
const LEGACY_KEYS = ["ddw-efeitos-cego-v2"];
const API = "/api/state";
const RATING_VALUES = ["1", "2", "3"];

const byId = Object.fromEntries(EFFECTS.map(e => [e.id, e]));
const $ = (sel) => document.querySelector(sel);

let state = defaultState();
let saveTimer = null;
let toastTimer = null;
let saveNoteTimer = null;
let apiOnline = false;

function defaultState() {
  return {
    ratings: {},
    notes: {},
    order: EFFECTS.map(e => e.id),
    selectedId: EFFECTS[0] ? EFFECTS[0].id : "",
    showDist: false,
    updatedAt: null
  };
}

/* ---------- migração / normalização ---------- */

function migrateRating(value) {
  // versões antigas guardavam um objeto por lente: {bal, fun, opt, con}
  if (value && typeof value === "object") {
    value = value.con || value.bal || value.fun || value.opt || "";
  }
  return RATING_VALUES.includes(value) ? value : "";
}

function migrateNote(value) {
  if (value && typeof value === "object") {
    value = [value.con, value.bal, value.fun, value.opt]
      .filter(v => typeof v === "string" && v.trim())
      .join("\n\n");
  }
  return typeof value === "string" ? value : "";
}

function normalize(raw) {
  const src = (raw && typeof raw === "object") ? raw : {};
  const rawRatings = (src.ratings && typeof src.ratings === "object") ? src.ratings : {};
  const rawNotes = (src.notes && typeof src.notes === "object") ? src.notes : {};

  const s = { ...src, ratings: {}, notes: {} };
  const ids = EFFECTS.map(e => e.id);

  s.order = Array.isArray(src.order) ? src.order.filter(id => byId[id]) : [];
  for (const id of ids) {
    if (!s.order.includes(id)) s.order.push(id);
    s.ratings[id] = migrateRating(rawRatings[id]);
    s.notes[id] = migrateNote(rawNotes[id]);
  }
  if (!byId[s.selectedId]) s.selectedId = ids[0] || "";
  s.showDist = !!s.showDist;
  return s;
}

function hasData(s) {
  if (!s || typeof s !== "object") return false;
  const rated = s.ratings && Object.values(s.ratings).some(v => v && (typeof v === "object" ? Object.values(v).some(Boolean) : true));
  const notes = s.notes && Object.values(s.notes).some(n => n && (typeof n === "object" ? Object.values(n).some(v => typeof v === "string" && v.trim()) : String(n).trim()));
  return !!(rated || notes);
}

async function init() {
  let serverState = null;
  let localState = null;

  try {
    const res = await fetch(API, { cache: "no-store" });
    if (res.ok) {
      serverState = await res.json();
      apiOnline = true;
    }
  } catch (e) { apiOnline = false; }

  try {
    const raw = localStorage.getItem(STORAGE_KEY) ||
      LEGACY_KEYS.map(k => localStorage.getItem(k)).find(Boolean);
    if (raw) localState = JSON.parse(raw);
  } catch (e) { localState = null; }

  let chosen = null;
  if (hasData(serverState)) chosen = serverState;
  else if (hasData(localState)) chosen = localState;
  else chosen = serverState || localState || defaultState();

  state = normalize(chosen);
  bind();
  renderAll();
  setSync(apiOnline ? "servidor" : "local");
  if (apiOnline) {
    loadStatus();
    // estado antigo (ou vazio) no servidor, dados novos no navegador: sobe
    if (!hasData(serverState) && hasData(state)) save();
  }
}

async function loadStatus() {
  try {
    const res = await fetch("/api/status", { cache: "no-store" });
    if (!res.ok) return;
    const info = await res.json();
    if (!info || !info.csv) return;
    const el = $("#csvInfo");
    el.querySelector("code").textContent = info.csv;
    el.hidden = false;
    $("#jsonInfo").hidden = false;
  } catch (e) { /* sem servidor: o help fica sem essa linha */ }
}

function bind() {
  $("#btnMenu").addEventListener("click", openDrawer);
  $("#btnList").addEventListener("click", openDrawer);
  $("#btnCloseDrawer").addEventListener("click", closeDrawer);
  $("#overlay").addEventListener("click", closeDrawer);

  $("#btnPrev").addEventListener("click", () => go(-1));
  $("#btnNext").addEventListener("click", () => go(1));
  $("#btnUnrated").addEventListener("click", nextUnrated);

  $("#verdictGrid").addEventListener("click", (ev) => {
    const btn = ev.target.closest("button[data-v]");
    if (btn) setRating(btn.dataset.v);
  });

  $("#note").addEventListener("input", (ev) => {
    state.notes[state.selectedId] = ev.target.value;
    save();
    updateNoteHint();
  });

  $("#btnClearNote").addEventListener("click", () => {
    state.notes[state.selectedId] = "";
    $("#note").value = "";
    save();
    updateNoteHint();
    toast("Nota limpa.");
  });

  $("#search").addEventListener("input", renderList);
  $("#familyFilter").addEventListener("change", renderList);
  $("#statusFilter").addEventListener("change", renderList);
  $("#showDist").addEventListener("change", (ev) => {
    state.showDist = ev.target.checked;
    save();
    renderDist();
  });

  $("#btnExport").addEventListener("click", exportCSV);
  $("#btnBackup").addEventListener("click", backupJSON);
  $("#importFile").addEventListener("change", importJSON);
  $("#btnReset").addEventListener("click", resetAll);

  $("#btnHelp").addEventListener("click", openHelp);
  $("#btnCloseHelp").addEventListener("click", closeHelp);
  $("#helpModal").addEventListener("click", (ev) => {
    if (ev.target === $("#helpModal")) closeHelp();
  });

  document.addEventListener("keydown", (ev) => {
    const t = ev.target;
    if (t && t.matches && (t.matches("input, textarea, select") || t.isContentEditable)) return;
    if (RATING_VALUES.includes(ev.key)) {
      setRating(ev.key);
      ev.preventDefault();
      return;
    }
    if (ev.key === "ArrowLeft" || ev.key === "k" || ev.key === "K") { go(-1); ev.preventDefault(); }
    if (ev.key === "ArrowRight" || ev.key === "j" || ev.key === "J") { go(1); ev.preventDefault(); }
    if (ev.key === "Escape") { closeDrawer(); closeHelp(); }
  });

  // swipe horizontal no card principal
  let tx = 0, ty = 0, tracking = false;
  const screen = $("#screen");
  screen.addEventListener("touchstart", (ev) => {
    if (ev.target.closest("textarea, input, select, button, summary, .drawer, .modal")) { tracking = false; return; }
    const t = ev.changedTouches[0];
    tx = t.clientX; ty = t.clientY; tracking = true;
  }, { passive: true });
  screen.addEventListener("touchend", (ev) => {
    if (!tracking) return;
    tracking = false;
    const t = ev.changedTouches[0];
    const dx = t.clientX - tx;
    const dy = t.clientY - ty;
    if (Math.abs(dx) > 72 && Math.abs(dx) > Math.abs(dy) * 1.6) {
      if (dx < 0) go(1); else go(-1);
    }
  }, { passive: true });

  window.addEventListener("beforeunload", () => {
    if (!apiOnline) return;
    try {
      navigator.sendBeacon(API, new Blob([JSON.stringify(state)], { type: "application/json" }));
    } catch (e) { /* noop */ }
  });
}

/* ---------- navegação ---------- */

function choose(id) {
  if (!byId[id]) return;
  state.selectedId = id;
  save();
  renderList();
  renderEffect();
  renderReview();
  window.scrollTo({ top: 0, behavior: "smooth" });
  closeDrawer();
}

function visibleEffects() {
  const q = ($("#search").value || "").trim().toLowerCase();
  const fam = $("#familyFilter").value;
  const st = $("#statusFilter").value;
  return state.order.map(id => byId[id]).filter(e => {
    if (!e) return false;
    if (fam && e.familia !== fam) return false;
    if (q) {
      const hay = `${e.id} ${e.nome} ${e.familia} ${e.tipo} ${e.mecanica}`.toLowerCase();
      if (!hay.includes(q)) return false;
    }
    const r = state.ratings[e.id];
    const n = state.notes[e.id] || "";
    if (st === "unrated" && r) return false;
    if (st === "incomplete" && !(r === "2" && !n.trim())) return false;
    if (RATING_VALUES.includes(st) && r !== st) return false;
    return true;
  });
}

function go(delta) {
  const vis = visibleEffects();
  if (!vis.length) { toast("Nenhum efeito neste filtro."); return; }
  let idx = vis.findIndex(e => e.id === state.selectedId);
  if (idx < 0) idx = delta > 0 ? -1 : 0;
  const next = vis[(idx + delta + vis.length) % vis.length];
  choose(next.id);
}

function nextUnrated() {
  const vis = visibleEffects();
  if (!vis.length) { toast("Nenhum efeito neste filtro."); return; }
  const start = Math.max(0, vis.findIndex(e => e.id === state.selectedId));
  const ordered = vis.slice(start + 1).concat(vis.slice(0, start + 1));
  const target = ordered.find(e => !state.ratings[e.id]);
  if (target) choose(target.id);
  else toast("Todos os efeitos visíveis já têm veredito.");
}

function setRating(value) {
  if (!RATING_VALUES.includes(value)) return;
  const id = state.selectedId;
  state.ratings[id] = state.ratings[id] === value ? "" : value;
  save();
  vibrate(8);
  renderAll();
}

function ratingClass(v) {
  return v === "1" ? "r1" : v === "2" ? "r2" : v === "3" ? "r3" : "";
}

/* ---------- render ---------- */

function renderAll() {
  renderProgress();
  renderFamilyFilter();
  renderList();
  renderEffect();
  renderReview();
  renderDist();
  $("#showDist").checked = state.showDist;
}

function renderProgress() {
  const rated = EFFECTS.filter(e => state.ratings[e.id]).length;
  const pending = EFFECTS.length - rated;
  $("#progress").innerHTML =
    `<span class="pchip done"><i class="d"></i>Avaliados <b>${rated}</b>/${EFFECTS.length}</span>` +
    `<span class="pchip todo"><i class="d"></i>Pendentes <b>${pending}</b></span>`;
}

function renderFamilyFilter() {
  const sel = $("#familyFilter");
  const current = sel.value;
  const fams = [...new Set(EFFECTS.map(e => e.familia).filter(Boolean))].sort((a, b) => a.localeCompare(b, "pt-BR"));
  sel.innerHTML = `<option value="">Todas as famílias</option>` +
    fams.map(f => `<option value="${esc(f)}">${esc(f)}</option>`).join("");
  if (fams.includes(current)) sel.value = current;
}

function renderList() {
  const vis = visibleEffects();
  const list = $("#list");
  $("#listCount").textContent = `${vis.length}/${EFFECTS.length}`;
  if (!vis.length) {
    list.innerHTML = `<div class="empty">Nenhum efeito com esses filtros.</div>`;
    return;
  }
  list.innerHTML = vis.map(e => {
    const r = state.ratings[e.id];
    const active = e.id === state.selectedId ? " active" : "";
    return `<button class="item${active}" data-id="${e.id}" role="option" aria-selected="${e.id === state.selectedId}">
      <span class="item-id">${e.id}</span>
      <span class="item-body"><span class="item-name">${esc(e.nome)}</span><span class="item-fam">${esc(e.familia)}</span></span>
      <span class="dots"><span class="d ${ratingClass(r)}"></span></span>
    </button>`;
  }).join("");
  list.querySelectorAll("button[data-id]").forEach(btn => {
    btn.addEventListener("click", () => choose(btn.dataset.id));
  });
}

function renderEffect() {
  const e = byId[state.selectedId];
  if (!e) return;
  $("#eId").textContent = e.id;
  $("#eName").textContent = e.nome;
  $("#eMecanica").textContent = e.mecanica;
  $("#eFamilia").textContent = e.familia;
  $("#eTipo").textContent = e.tipo;
  $("#eGatilho").textContent = e.gatilho;
  $("#eAlvo").textContent = e.alvo;
  $("#eCusto").textContent = e.custo;
  $("#eDuracao").textContent = e.duracao;
  $("#eEscala").textContent = e.escala;
  $("#eSinergias").textContent = e.sinergias;
  $("#eExemplo").textContent = e.exemplo;
  $("#eCategorias").textContent = e.categorias || "—";

  $("#eTags").innerHTML =
    `<span class="tag gold">${esc(e.familia)}</span>` +
    `<span class="tag teal">${esc(e.tipo)}</span>`;

  $("#ePills").innerHTML = [
    ["Custo", e.custo],
    ["Duração", e.duracao],
    ["Alvo", e.alvo]
  ].map(([k, v]) => `<span class="pill">${esc(k)}: ${esc(v)}</span>`).join("");
}

function renderReview() {
  const id = state.selectedId;
  if (!byId[id]) return;

  document.querySelectorAll("#verdictGrid .verdict").forEach(btn => {
    btn.classList.toggle("active", state.ratings[id] === btn.dataset.v);
  });

  $("#note").placeholder = "O que muda, ou por que descartar…";
  $("#note").value = state.notes[id] || "";
  updateNoteHint();
}

function updateNoteHint() {
  const id = state.selectedId;
  const missing = state.ratings[id] === "2" && !(state.notes[id] || "").trim();
  const hint = $("#noteHint");
  hint.textContent = missing ? "obrigatória para “Ajustar”" : "opcional, mas ajuda a lembrar por quê";
  hint.classList.toggle("req", missing);
}

function renderDist() {
  const dist = $("#dist");
  if (!state.showDist) {
    dist.classList.remove("show");
    dist.innerHTML = "";
    return;
  }
  dist.classList.add("show");
  const total = EFFECTS.filter(e => state.ratings[e.id]).length;
  const labels = { "1": "Bom", "2": "Ajustar", "3": "Descartar" };
  dist.innerHTML = RATING_VALUES.map(v => {
    const count = EFFECTS.filter(e => state.ratings[e.id] === v).length;
    const pct = total ? Math.round((count / total) * 100) : 0;
    return `<div class="dist-row">
      <span>${v}. ${labels[v]}</span>
      <div class="bar" title="${count} de ${total}"><i class="b${v}" style="width:${pct}%"></i></div>
      <span>${count}</span>
    </div>`;
  }).join("");
}

/* ---------- persistência ---------- */

function save() {
  state.updatedAt = new Date().toISOString();
  try { localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); } catch (e) { /* storage bloqueado */ }
  flashSaved();

  if (apiOnline) {
    setSync("salvando…");
    clearTimeout(saveTimer);
    saveTimer = setTimeout(async () => {
      try {
        const res = await fetch(API, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(state)
        });
        if (!res.ok) throw new Error("HTTP " + res.status);
        setSync("servidor");
      } catch (e) {
        apiOnline = false;
        setSync("local");
        toast("Servidor indisponível; mantendo no navegador.");
      }
    }, 350);
  } else {
    setSync("local");
  }
}

function setSync(text) {
  const el = $("#syncBadge");
  el.textContent = text;
  el.classList.toggle("on", text === "servidor");
}

function flashSaved() {
  const el = $("#saveNote");
  el.textContent = "salvo agora";
  el.classList.add("flash");
  clearTimeout(saveNoteTimer);
  saveNoteTimer = setTimeout(() => {
    el.textContent = "salvo local";
    el.classList.remove("flash");
  }, 1200);
}

/* ---------- export / import ---------- */

function csvCell(v) {
  return '"' + String(v == null ? "" : v).replace(/"/g, '""') + '"';
}

function pendingNotes() {
  return EFFECTS.filter(e => state.ratings[e.id] === "2" && !(state.notes[e.id] || "").trim()).length;
}

function exportCSV() {
  const header = ["ID", "Efeito", "Familia", "Tipo", "Avaliacao", "Nota"];
  const lines = [header.map(csvCell).join(",")];
  for (const e of EFFECTS) {
    lines.push([
      e.id, e.nome, e.familia, e.tipo,
      state.ratings[e.id] || "",
      state.notes[e.id] || ""
    ].map(csvCell).join(","));
  }
  const blob = new Blob(["\ufeff" + lines.join("\r\n")], { type: "text/csv;charset=utf-8" });
  download(blob, `minha-avaliacao-efeitos-${today()}.csv`);
  const pending = pendingNotes();
  toast(pending
    ? `CSV exportado — ${pending} veredito(s) 2 sem nota.`
    : "CSV exportado.");
}

function backupJSON() {
  const data = {
    version: 3,
    exportedAt: new Date().toISOString(),
    ratings: state.ratings,
    notes: state.notes,
    order: state.order
  };
  const blob = new Blob([JSON.stringify(data, null, 2)], { type: "application/json" });
  download(blob, `backup-avaliacao-efeitos-${today()}.json`);
  toast("Backup JSON exportado.");
}

async function importJSON(ev) {
  const file = ev.target.files && ev.target.files[0];
  if (!file) return;
  try {
    const text = await file.text();
    const data = JSON.parse(text);
    if (!data || (!data.ratings && !data.notes)) throw new Error("Formato não reconhecido");
    if (!confirm("Substituir a avaliação atual por este backup?")) return;
    state = normalize({
      ...state,
      ratings: data.ratings || {},
      notes: data.notes || {},
      order: Array.isArray(data.order) ? data.order : state.order
    });
    save();
    renderAll();
    closeDrawer();
    toast("Backup importado.");
  } catch (err) {
    toast("Não consegui importar: " + err.message);
  } finally {
    ev.target.value = "";
  }
}

function resetAll() {
  if (!confirm("Apagar todos os vereditos e notas deste navegador e do servidor?")) return;
  state = normalize(defaultState());
  save();
  renderAll();
  closeDrawer();
  toast("Tudo limpo.");
}

function download(blob, filename) {
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1500);
}

function today() {
  const d = new Date();
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
}

/* ---------- ui helpers ---------- */

function openDrawer() {
  $("#overlay").classList.add("open");
  $("#drawer").classList.add("open");
  document.body.style.overflow = "hidden";
  $("#search").focus({ preventScroll: true });
}

function closeDrawer() {
  $("#overlay").classList.remove("open");
  $("#drawer").classList.remove("open");
  document.body.style.overflow = "";
}

function openHelp() {
  $("#helpModal").classList.add("open");
  document.body.style.overflow = "hidden";
}

function closeHelp() {
  $("#helpModal").classList.remove("open");
  document.body.style.overflow = "";
}

function toast(msg) {
  const el = $("#toast");
  el.textContent = msg;
  el.classList.add("show");
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => el.classList.remove("show"), 2400);
}

function vibrate(ms) {
  try { if (navigator.vibrate) navigator.vibrate(ms); } catch (e) { /* noop */ }
}

function esc(s) {
  return String(s == null ? "" : s).replace(/[&<>"']/g, c => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
  }[c]));
}

init();
