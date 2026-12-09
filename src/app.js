/* PyZero app. Built into index.html by build.py together with i18n.js, illustrations.js, the course data and the Python harness. */
const PYODIDE = "https://cdn.jsdelivr.net/pyodide/v0.27.2/full/";
const TIMEOUT_MS = 12000;
const REDUCED = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
const LEVELS = [
  {name:"Beginner", slug:"exam-beginner", min:25},
  {name:"Intermediate", slug:"exam-intermediate", min:30},
  {name:"Advanced", slug:"exam-advanced", min:35},
  {name:"Professional", slug:"exam-professional", min:35},
  {name:"Projects", slug:"exam-projects", min:40}];
const mods = COURSE.mods;
const $ = s => document.querySelector(s);
const esc = s => String(s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const smooth = () => (REDUCED ? "auto" : "smooth");

/* ---------- saved progress (this browser only) ---------- */
const KEY = "pyzero.v1";
let store = {done:{}, code:{}, quiz:{}, exams:{}, tries:{}};
try { const raw = localStorage.getItem(KEY); if (raw) store = Object.assign(store, JSON.parse(raw)); } catch (e) {}
["done", "code", "quiz", "exams", "tries"].forEach(k => { if (!store[k] || typeof store[k] !== "object") store[k] = {}; });
let saveT;
const flush = () => { clearTimeout(saveT); try { localStorage.setItem(KEY, JSON.stringify(store)); } catch (e) {} };
function save(){ clearTimeout(saveT); saveT = setTimeout(flush, 300); }
addEventListener("pagehide", flush);
document.addEventListener("visibilitychange", () => { if (document.visibilityState === "hidden") flush(); });
const exKey = (m, i) => m.id + ":" + i;
const modDone = m => m.E.filter((_, i) => store.done[exKey(m, i)]).length;
const totalEx = mods.reduce((a, m) => a + m.E.length, 0);
const allDone = () => mods.reduce((a, m) => a + modDone(m), 0);

/* ---------- language ---------- */
let LANG = store.lang || ((navigator.language || "en").toLowerCase().startsWith("fr") ? "fr" : "en");
function t(k, ...a){ const s = (I18N[LANG] && I18N[LANG][k]) != null ? I18N[LANG][k] : (I18N.en[k] != null ? I18N.en[k] : k); return String(s).replace(/\{(\d)\}/g, (_, i) => a[+i]); }
const LV = name => t("lv_" + name.toLowerCase());
const LVD = name => t("lvd_" + name.toLowerCase());

/* ---------- Python runtime in a Web Worker ---------- */
const FAIL = () => t("rt_fail");
const FN = {run:"run_program", grade:"grade", trace:"trace_program"};
const Runtime = {
  worker:null, ready:false, failed:false, queue:[], busy:null, seq:0, mainPy:null, mode:"worker", src:null, version:"",
  setStatus(){ const d = $("#dot"); d.className = "dot " + (this.failed ? "bad" : this.ready ? "ok" : ""); $("#stxt").textContent = this.failed ? t("rt_bad") : this.ready ? t("rt_ok", this.version) : t("rt_loading"); },
  start(){
    this.ready = false; this.setStatus();
    if (!this.src) this.src = /^https?:$/.test(location.protocol) ? "file" : "blob";
    try {
      const w = this.src === "file" ? new Worker("worker.js") : new Worker(URL.createObjectURL(new Blob([WORKER_SRC], {type:"text/javascript"})));
      this.worker = w;
      w.onmessage = e => this.onMsg(e.data);
      w.onerror = ev => { if (ev && ev.preventDefault) ev.preventDefault(); if (this.ready) return; try { w.terminate(); } catch (_) {} if (this.src === "file") { this.src = "blob"; this.start(); } else this.fallback(); };
    } catch (e) { if (this.src === "file") { this.src = "blob"; this.start(); } else this.fallback(); }
  },
  onMsg(d){
    if (d.type === "ready") { this.ready = true; this.version = d.version; this.setStatus(); this.pump(); }
    else if (d.type === "fatal") { if (this.src === "file") { this.worker.terminate(); this.src = "blob"; this.start(); } else this.fallback(); }
    else if (d.type === "result" && this.busy && this.busy.id === d.id) { clearTimeout(this.busy.timer); const job = this.busy; this.busy = null; job.resolve(JSON.parse(d.res)); this.pump(); }
  },
  async fallback(){
    if (this.mode === "main") return;
    this.mode = "main";
    if (this.worker) { try { this.worker.terminate(); } catch (e) {} this.worker = null; }
    try {
      await new Promise((ok, bad) => { const s = document.createElement("script"); s.src = PYODIDE + "pyodide.js"; s.onload = ok; s.onerror = bad; document.head.appendChild(s); });
      this.mainPy = await loadPyodide({indexURL:PYODIDE});
      this.mainPy.runPython(HARNESS);
      this.version = this.mainPy.runPython("import sys; sys.version.split()[0]");
      this.ready = true; this.setStatus(); this.pump();
    } catch (e) {
      this.failed = true; this.setStatus();
      this.queue.splice(0).forEach(j => j.resolve({out:"", err:FAIL(), results:[], passed:false, steps:[]}));
    }
  },
  run(job){
    if (this.failed) return Promise.resolve({out:"", err:FAIL(), results:[], passed:false, steps:[]});
    return new Promise(resolve => { job.resolve = resolve; job.id = ++this.seq; this.queue.push(job); this.pump(); });
  },
  async pump(){
    if (!this.ready || this.busy || !this.queue.length) return;
    const job = this.busy = this.queue.shift();
    if (this.mode === "main") {
      let res;
      try {
        try { await this.mainPy.loadPackagesFromImports(job.code); } catch (_) {}
        const fn = this.mainPy.globals.get(FN[job.mode]);
        res = JSON.parse(job.mode === "grade" ? fn(job.code, job.tests, job.stdin) : fn(job.code, job.stdin)); fn.destroy();
      } catch (e) { res = {out:"", err:String(e), results:[], passed:false, steps:[]}; }
      this.busy = null; job.resolve(res); this.pump(); return;
    }
    job.timer = setTimeout(() => {
      this.busy = null;
      job.resolve({out:"", err:t("rt_timeout", TIMEOUT_MS / 1000), results:[], passed:false, steps:[], timeout:true});
      this.worker.terminate(); this.start();
    }, TIMEOUT_MS + (/import\s+(matplotlib|numpy|pandas)|from\s+(matplotlib|numpy|pandas)/.test(job.code) ? 40000 : 0));
    this.worker.postMessage({id:job.id, mode:job.mode, code:job.code, tests:job.tests || "", stdin:job.stdin || ""});
  }
};

/* ---------- effects ---------- */
const fx = $("#fx"), fxc = fx.getContext && fx.getContext("2d");
let parts = [], fxRun = false;
function confetti(x, y, n = 90){
  if (REDUCED || !fxc) return;
  fx.width = innerWidth * devicePixelRatio; fx.height = innerHeight * devicePixelRatio;
  const cols = ["#ffd43b", "#4b8bbe", "#9cc7ea", "#3fcf8e", "#e9eef6"];
  for (let i = 0; i < n; i++) parts.push({x, y, vx:(Math.random() - .5) * 13, vy:-Math.random() * 12 - 4, r:Math.random() * 6 + 4, c:cols[i % 5], a:Math.random() * 6, va:(Math.random() - .5) * .4, life:90 + Math.random() * 40});
  if (!fxRun) { fxRun = true; requestAnimationFrame(tick); }
}
function tick(){
  const d = devicePixelRatio; fxc.clearRect(0, 0, fx.width, fx.height);
  parts = parts.filter(p => p.life-- > 0);
  parts.forEach(p => { p.vy += .35; p.vx *= .99; p.x += p.vx; p.y += p.vy; p.a += p.va;
    fxc.save(); fxc.globalAlpha = Math.min(1, p.life / 30); fxc.translate(p.x * d, p.y * d); fxc.rotate(p.a); fxc.fillStyle = p.c; fxc.fillRect(-p.r * d / 2, -p.r * d / 4, p.r * d, p.r * d / 2); fxc.restore(); });
  if (parts.length) requestAnimationFrame(tick); else { fxRun = false; fxc.clearRect(0, 0, fx.width, fx.height); }
}
const burstFrom = el => { if (!el) return; const r = el.getBoundingClientRect(); confetti(r.left + r.width / 2, r.top + Math.min(r.height, 80)); };
let io = null;
function reveal(root){
  const els = root.querySelectorAll(".rv");
  if (REDUCED || !("IntersectionObserver" in window)) { els.forEach(e => e.classList.add("in")); return; }
  if (!io) io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }), {rootMargin:"0px 0px -8% 0px"});
  els.forEach(e => io.observe(e));
}
function countUp(root){
  root.querySelectorAll("[data-count]").forEach(el => {
    const end = +el.dataset.count; if (REDUCED || !end) { el.textContent = end; return; }
    const t0 = performance.now(), dur = 900;
    const step = now => { const k = Math.min(1, (now - t0) / dur); el.textContent = Math.round(end * (1 - Math.pow(1 - k, 3))); if (k < 1) requestAnimationFrame(step); };
    requestAnimationFrame(step);
  });
}
let tT;
function toast(msg){ const el = $("#toast"); el.textContent = "✓ " + msg; el.classList.add("show"); clearTimeout(tT); tT = setTimeout(() => el.classList.remove("show"), 2600); }
const spin = label => '<i class="sp" aria-hidden="true"></i>' + label;

/* ---------- editors ---------- */
const PY_WORDS = ("False None True and as assert async await break class continue def del elif else except finally for from global if import in is lambda nonlocal not or pass raise return try while with yield match case self cls "
 + "abs all any bin bool breakpoint bytes callable chr classmethod compile complex dict dir divmod enumerate eval filter float format frozenset getattr globals hasattr hash help hex id input int isinstance issubclass iter len list locals map max min next object oct open ord pow print property range repr reversed round set setattr slice sorted staticmethod str sum super tuple type vars zip "
 + "append extend insert remove pop clear index count sort reverse copy keys values items get setdefault update split join strip lstrip rstrip replace upper lower title startswith endswith find isdigit isalpha "
 + "math random collections itertools functools datetime json csv pathlib dataclasses typing enum abc heapq bisect logging unittest re os sys time turtle matplotlib pyplot "
 + "forward backward left right penup pendown goto circle color begin_fill end_fill plot show xlabel ylabel title legend bar scatter "
 + "ValueError TypeError KeyError IndexError ZeroDivisionError Exception RuntimeError FileNotFoundError AttributeError NameError StopIteration NotImplementedError __init__ __str__ __repr__ __eq__ __len__ __iter__ __name__ __main__").split(" ");
function hinter(cm){
  const cur = cm.getCursor(), line = cm.getLine(cur.line);
  let s = cur.ch; while (s > 0 && /[\w]/.test(line.charAt(s - 1))) s--;
  const word = line.slice(s, cur.ch);
  if (word.length < 2) return null;
  const pool = new Set(PY_WORDS);
  (cm.getValue().match(/[A-Za-z_]\w{2,}/g) || []).forEach(w => pool.add(w));
  const list = [...pool].filter(w => w.startsWith(word) && w !== word).sort((a, b) => a.length - b.length || a.localeCompare(b)).slice(0, 14);
  return list.length ? {list, from:CodeMirror.Pos(cur.line, s), to:CodeMirror.Pos(cur.line, cur.ch)} : null;
}
function makeEditor(host, code, onRun, onChange, label){
  if (window.CodeMirror) {
    const cm = CodeMirror(host, {value:code, mode:"python", lineNumbers:true, indentUnit:4, tabSize:4, indentWithTabs:false,
      matchBrackets:true, autoCloseBrackets:true, styleActiveLine:true, viewportMargin:Infinity, lineWrapping:innerWidth < 640,
      extraKeys:{"Ctrl-Enter":onRun, "Cmd-Enter":onRun, "Ctrl-/":"toggleComment", "Cmd-/":"toggleComment", "Ctrl-Space":"autocomplete",
        Tab:c => c.somethingSelected() ? c.indentSelection("add") : c.replaceSelection("    ", "end"), "Shift-Tab":c => c.indentSelection("subtract"),
        Esc:c => c.getInputField().blur()},
      hintOptions:{hint:hinter, completeSingle:false}});
    cm.getInputField().setAttribute("aria-label", label || t("a_editor"));
    cm.on("inputRead", (c, ch) => { if (c.showHint && /^\w$/.test(ch.text[0] || "") && ch.origin === "+input") c.showHint({hint:hinter, completeSingle:false}); });
    let mark = null, vz = [];
    const clearViz = () => { vz.forEach(([n, c]) => cm.removeLineClass(n, "background", c)); vz = []; };
    cm.on("change", () => { if (mark !== null) { cm.removeLineClass(mark, "background", "errline"); mark = null; } onChange && onChange(cm.getValue()); });
    return {cm, get:() => cm.getValue(), set:v => cm.setValue(v), refresh:() => cm.refresh(), clearViz,
      markLine:x => { const n = x && typeof x === "object" ? x.line : x; if (mark !== null) cm.removeLineClass(mark, "background", "errline"); if (n >= 1 && n <= cm.lineCount()) { mark = n - 1; cm.addLineClass(mark, "background", "errline"); } },
      viz:(next, prev) => { clearViz(); if (prev >= 1 && prev <= cm.lineCount() && prev !== next) { cm.addLineClass(prev - 1, "background", "vzprev"); vz.push([prev - 1, "vzprev"]); }
        if (next >= 1 && next <= cm.lineCount()) { cm.addLineClass(next - 1, "background", "vznext"); vz.push([next - 1, "vznext"]); cm.scrollIntoView({line:next - 1, ch:0}, 60); } }};
  }
  const ta = document.createElement("textarea"); ta.className = "fallback"; ta.value = code; ta.spellcheck = false; ta.setAttribute("aria-label", label || t("a_editor"));
  ta.addEventListener("keydown", e => { if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) { e.preventDefault(); onRun(); } if (e.key === "Tab" && !e.shiftKey) { e.preventDefault(); ta.setRangeText("    ", ta.selectionStart, ta.selectionEnd, "end"); } });
  ta.addEventListener("input", () => onChange && onChange(ta.value));
  host.appendChild(ta);
  return {ta, get:() => ta.value, set:v => { ta.value = v; }, refresh(){}, markLine(){}, viz(){}, clearViz(){}};
}

/* ---------- multi-file programs: tabs over one editor ---------- */
const PAYLOAD = "#PYZERO-FILES\n";
const isFiles = c => typeof c === "string" && c.startsWith(PAYLOAD);
const unpackFiles = c => JSON.parse(c.slice(PAYLOAD.length));
const packFiles = (files, entry) => PAYLOAD + JSON.stringify({files, entry});
const FILE_RE = /^[A-Za-z_][\w]*(\/[A-Za-z_][\w]*)*\.py$/;
function makeCodeEditor(host, code, onRun, onChange, label){
  if (!isFiles(code)) return makeEditor(host, code, onRun, onChange, label);
  let {files, entry} = unpackFiles(code);
  let cur = entry, docs = {};
  host.classList.add("multi");
  const bar = document.createElement("div"); bar.className = "ftabs"; bar.setAttribute("role", "tablist"); bar.setAttribute("aria-label", t("a_files"));
  const area = document.createElement("div");
  host.append(bar, area);
  const order = () => Object.keys(files).sort((a, b) => a === entry ? -1 : b === entry ? 1 : a.localeCompare(b));
  let inner = null;
  const emit = () => onChange && onChange(get());
  const sync = () => { if (inner && inner.cm) files[cur] = docs[cur].getValue(); else if (inner) files[cur] = inner.get(); };
  const get = () => { sync(); return packFiles(Object.assign({}, files), entry); };
  inner = makeEditor(area, files[cur], onRun, () => { sync(); emit(); }, label);
  const mkDocs = () => { docs = {}; if (inner.cm) { Object.keys(files).forEach(f => { docs[f] = CodeMirror.Doc(files[f], "python"); }); inner.cm.swapDoc(docs[cur]); } };
  const show = f => {
    if (!(f in files)) return;
    sync(); cur = f;
    if (inner.cm) inner.cm.swapDoc(docs[f]); else inner.set(files[f]);
    if (inner.cm) inner.cm.getInputField().setAttribute("aria-label", (label || t("a_editor")) + " · " + f);
    draw();
  };
  let armedDel = null;
  const draw = () => {
    bar.innerHTML = order().map(f => '<span class="ftab' + (f === cur ? " on" : "") + '"><button type="button" role="tab" aria-selected="' + (f === cur) + '" data-f="' + esc(f) + '">' + esc(f) + (f === entry ? ' <small>' + t("entry") + "</small>" : "") + "</button>" +
      (f !== entry ? '<button type="button" class="fdel" data-d="' + esc(f) + '" aria-label="' + esc(t("del_file", f)) + '" title="' + esc(t("del_file", f)) + '">' + (armedDel === f ? "?" : "×") + "</button>" : "") + "</span>").join("") +
      '<button type="button" class="fadd">+ ' + t("add_file") + '</button><span class="fnew"><input type="text" placeholder="name.py" aria-label="' + esc(t("new_file_name")) + '" spellcheck="false"><button type="button" class="btn">' + t("create") + '</button><em role="alert"></em></span>';
    bar.querySelectorAll("button[data-f]").forEach(b => b.onclick = () => show(b.dataset.f));
    bar.querySelectorAll(".fdel").forEach(b => b.onclick = () => {
      const f = b.dataset.d; sync();
      if (files[f].trim() && armedDel !== f) { armedDel = f; draw(); setTimeout(() => { if (armedDel === f) { armedDel = null; draw(); } }, 3000); return; }
      armedDel = null; delete files[f]; delete docs[f]; if (cur === f) { cur = entry; if (inner.cm) inner.cm.swapDoc(docs[entry]); else inner.set(files[entry]); } draw(); emit();
    });
    const nw = bar.querySelector(".fnew"), inp = nw.querySelector("input"), msg = nw.querySelector("em");
    bar.querySelector(".fadd").onclick = () => { nw.classList.toggle("show"); inp.focus(); };
    const create = () => {
      const name = inp.value.trim();
      if (!FILE_RE.test(name)) { msg.textContent = t("bad_file"); return; }
      if (name in files) { msg.textContent = t("file_exists"); return; }
      sync(); files[name] = ""; if (inner.cm) docs[name] = CodeMirror.Doc("", "python");
      show(name); emit(); if (inner.cm) inner.cm.focus();
    };
    nw.querySelector("button").onclick = create;
    inp.onkeydown = e => { if (e.key === "Enter") { e.preventDefault(); create(); } if (e.key === "Escape") nw.classList.remove("show"); };
  };
  mkDocs(); draw();
  return {cm:inner.cm, get, refresh:() => inner.refresh(), clearViz:() => inner.clearViz(),
    set(v){ if (isFiles(v)) { ({files, entry} = unpackFiles(v)); cur = entry; mkDocs(); if (!inner.cm) inner.set(files[cur]); draw(); emit(); } },
    markLine(x){ if (x && typeof x === "object" && x.file && x.file in files && x.file !== cur) show(x.file); inner.markLine(x); },
    viz(next, prev, file){ if (file && file in files && file !== cur) show(file); inner.viz(next, prev); }};
}
function highlightStatic(root){
  if (!window.CodeMirror || !CodeMirror.runMode) return;
  root.querySelectorAll("pre.static.py code:not([data-hl])").forEach(el => { const s = el.textContent; el.textContent = ""; el.dataset.hl = 1; CodeMirror.runMode(s, "python", el); });
}
function showOutput(el, r){
  el.classList.add("show");
  let h = r.out ? esc(r.out) : "";
  if (r.err) h += '<span class="e">' + esc(r.err) + "</span>";
  if (!h && !(r.images && r.images.length) && !r.svg) h = '<span class="m">' + t("no_output") + "</span>";
  (r.images || []).forEach((src, i) => { if (/^data:image\/png;base64,[A-Za-z0-9+/=]+$/.test(src)) h += '<img class="plot" alt="' + esc(t("a_chart", i + 1)) + '" src="' + src + '">'; });
  if (r.svg && /^<svg[\s>]/.test(r.svg)) h += '<div class="tsvg">' + r.svg + "</div>";
  el.innerHTML = h;
}
const errLine = err => {
  const all = [...(err || "").matchAll(/File "([^"]+)", line (\d+)/g)];
  if (all.length) { const m = all[all.length - 1]; return {file:m[1], line:+m[2]}; }
  const ms = [...(err || "").matchAll(/line (\d+)/g)];
  return ms.length ? {line:+ms[ms.length - 1][1]} : {line:0};
};
const B = (cls, icon, label) => '<button class="btn ' + cls + '" type="button"><span aria-hidden="true">' + icon + '</span> <span class="tx">' + label + "</span></button>";
const STDIN_HTML = () => '<div class="stdin"><label>' + t("stdin_label") + '<textarea spellcheck="false"></textarea></label></div>';

/* ---------- step-by-step visualiser ---------- */
function vval(v){
  if (!v) return "";
  if (v.p != null) return '<code class="vp">' + esc(v.p) + "</code>";
  if (v.f) return '<span class="vk">' + t("vz_function") + " " + esc(v.f) + "</span>";
  if (v.c) return '<span class="vk">' + t("vz_class") + " " + esc(v.c) + "</span>";
  if (v.m) return '<span class="vk">module ' + esc(v.m) + "</span>";
  if (v.r) return '<button type="button" class="vref" data-r="' + v.r + '">#' + v.r + "</button>";
  return "";
}
function vobj(id, o){
  if (!o) return "";
  let body = "";
  if (o.items) body = '<div class="vcells">' + o.items.map((x, i) => '<div class="vcell">' + vval(x) + (o.k === "set" || o.k === "frozenset" ? "" : "<small>" + i + "</small>") + "</div>").join("") + (o.more ? '<div class="vcell more">+' + o.more + "</div>" : "") + (o.items.length ? "" : '<em class="vk">' + t("vz_emptyc") + "</em>") + "</div>";
  else if (o.kv) body = '<table class="vkv">' + o.kv.map(([a, b]) => "<tr><td>" + (o.obj ? esc(a.p) : vval(a)) + "</td><td>" + vval(b) + "</td></tr>").join("") + (o.more ? '<tr><td colspan="2">+' + o.more + "</td></tr>" : "") + "</table>" + (o.kv.length ? "" : '<em class="vk">' + t("vz_emptyc") + "</em>");
  else body = '<code class="vp">' + esc(o.text || "") + "</code>";
  return '<div class="vobj" data-id="' + id + '"><div class="vh"><b>#' + id + "</b> " + esc(o.k) + "</div>" + body + "</div>";
}
function showViz(panel, ed, r){
  ed.clearViz();
  const steps = r.steps || [];
  panel.classList.add("show");
  if (!steps.length) { panel.innerHTML = '<div class="vz-top"><b>' + t("vz_title") + '</b><button type="button" class="btn vz-x">✕ <span class="tx">' + t("close") + '</span></button></div><p class="vk" style="padding:12px 14px;margin:0">' + esc(r.err ? r.err.trim().split("\n").pop() : t("vz_nosteps")) + "</p>"; panel.querySelector(".vz-x").onclick = () => panel.classList.remove("show"); return; }
  let i = 0, timer = null;
  panel.innerHTML = '<div class="vz-top"><b>' + t("vz_title") + '</b><span class="vz-pos" aria-live="polite"></span><button type="button" class="btn vz-x">✕ <span class="tx">' + t("close") + "</span></button></div>" +
    '<div class="vz-ctl">' + ["⏮|first", "◀|prev", "▶|play", "▷|next", "⏭|last"].map(s => { const [ic, k] = s.split("|"); return '<button type="button" class="btn vz-' + k + '" aria-label="' + esc(t("vz_" + k)) + '">' + ic + "</button>"; }).join("") +
    '<input type="range" min="0" max="' + (steps.length - 1) + '" value="0" aria-label="' + esc(t("vz_slider")) + '"></div>' +
    '<div class="vz-legend">' + t("vz_legend") + "</div>" + (r.note ? '<div class="vz-legend">' + esc(r.note) + "</div>" : "") +
    '<div class="vz-body"><div><h5>' + t("vz_frames") + '</h5><div class="vz-frames"></div></div><div><h5>' + t("vz_objects") + '</h5><div class="vz-heap"></div></div></div><div class="vz-out"><h5>' + t("vz_output") + "</h5><pre></pre></div>";
  const pos = panel.querySelector(".vz-pos"), rng = panel.querySelector("input[type=range]"), play = panel.querySelector(".vz-play");
  const stop = () => { clearInterval(timer); timer = null; play.textContent = "▶"; play.setAttribute("aria-label", t("vz_play")); };
  const draw = () => {
    const s = steps[i];
    rng.value = i;
    pos.textContent = t("vz_pos", i + 1, steps.length, s.line) + (s.file ? " · " + s.file : "") + (s.ev === "return" ? " · " + t("vz_returning") : "") + (s.ev === "exception" ? " · " + t("vz_exception") : "");
    const prevSame = i > 0 && steps[i - 1].file === s.file ? steps[i - 1].line : 0;
    if (s.ev === "line") ed.viz(s.line, prevSame, s.file); else ed.viz(0, s.line, s.file);
    panel.querySelector(".vz-frames").innerHTML = s.frames.map((f, fi) => '<div class="vfr' + (fi === s.frames.length - 1 ? " cur" : "") + '"><div class="vh">' + esc(f.name) + "</div>" +
      (f.vars.length ? '<table class="vkv">' + f.vars.map(([k, v]) => "<tr><td>" + esc(k) + "</td><td>" + vval(v) + "</td></tr>").join("") + "</table>" : '<em class="vk">' + t("vz_novars") + "</em>") +
      (fi === s.frames.length - 1 && s.ret ? '<div class="vret">' + t("vz_returns") + " " + vval(s.ret) + "</div>" : "") + "</div>").join("") +
      (s.exc ? '<div class="vexc">' + esc(s.exc) + "</div>" : "");
    const ids = Object.keys(s.heap).map(Number).sort((a, b) => a - b);
    panel.querySelector(".vz-heap").innerHTML = ids.length ? ids.map(id => vobj(id, s.heap[id])).join("") : '<em class="vk">' + t("vz_noobj") + "</em>";
    panel.querySelector(".vz-out pre").textContent = (r.out || "").slice(0, s.o) || "";
  };
  const go = n => { i = Math.max(0, Math.min(steps.length - 1, n)); draw(); };
  panel.querySelector(".vz-first").onclick = () => { stop(); go(0); };
  panel.querySelector(".vz-prev").onclick = () => { stop(); go(i - 1); };
  panel.querySelector(".vz-next").onclick = () => { stop(); go(i + 1); };
  panel.querySelector(".vz-last").onclick = () => { stop(); go(steps.length - 1); };
  rng.oninput = () => { stop(); go(+rng.value); };
  play.onclick = () => { if (timer) return stop(); play.textContent = "⏸"; play.setAttribute("aria-label", t("vz_pause")); if (i >= steps.length - 1) go(0); timer = setInterval(() => { if (i >= steps.length - 1) stop(); else go(i + 1); }, 700); };
  panel.querySelector(".vz-x").onclick = () => { stop(); ed.clearViz(); panel.classList.remove("show"); };
  panel.onkeydown = e => { if (e.target.tagName === "INPUT") return; if (e.key === "ArrowRight") { stop(); go(i + 1); e.preventDefault(); } if (e.key === "ArrowLeft") { stop(); go(i - 1); e.preventDefault(); } };
  const hl = (r0, on) => panel.querySelectorAll('[data-id="' + r0 + '"],.vref[data-r="' + r0 + '"]').forEach(x => x.classList.toggle("hot", on));
  panel.onmouseover = e => { const b = e.target.closest(".vref"); if (b) hl(b.dataset.r, true); };
  panel.onmouseout = e => { const b = e.target.closest(".vref"); if (b) hl(b.dataset.r, false); };
  panel.onclick = e => { const b = e.target.closest(".vref"); if (b) { const o = panel.querySelector('.vobj[data-id="' + b.dataset.r + '"]'); if (o) { o.scrollIntoView({block:"nearest", behavior:smooth()}); o.classList.remove("flash"); void o.offsetWidth; o.classList.add("flash"); } } };
  go(0);
}

/* A run box: editor + Run + Step + optional input + output. Used by lessons, exams and the playground. */
function runBox(host, code, stdin, label, onChange){
  host.classList.add("box");
  host.innerHTML = '<div class="bar2"><span class="lab">' + esc(isFiles(code) ? t("n_files", Object.keys(unpackFiles(code).files).length) : (label || "example.py")) + "</span>" + B("run", "▶", t("run")) + B("stp", "⇥", t("step")) + B("ib", "⌨", t("input")) + B("rs", "↺", t("reset")) + '</div><div class="ed"></div>' + STDIN_HTML() + '<div class="viz" tabindex="-1"></div><div class="out" aria-live="polite"></div>';
  const [runB, stB, inB, rsB] = host.querySelectorAll(".bar2 button");
  const sd = host.querySelector(".stdin"), sta = sd.querySelector("textarea"), out = host.querySelector(".out"), vz = host.querySelector(".viz");
  sta.value = stdin || ""; if (stdin) sd.classList.add("show");
  const keep = [runB.innerHTML, stB.innerHTML];
  const busy = (on, b, l) => { runB.disabled = stB.disabled = on; if (on) b.innerHTML = spin(l); else { runB.innerHTML = keep[0]; stB.innerHTML = keep[1]; } };
  const pre = () => { if (/\binput\s*\(/.test(ed.get()) && !sta.value) sd.classList.add("show"); if (!Runtime.ready) { out.classList.add("show"); out.innerHTML = '<span class="m">' + t("waiting") + "</span>"; } };
  const go = async () => { pre(); busy(true, runB, t("running")); const r = await Runtime.run({mode:"run", code:ed.get(), stdin:sta.value}); busy(false); showOutput(out, r); if (r.err) ed.markLine(errLine(r.err)); };
  const step = async () => { pre(); busy(true, stB, t("tracing")); const r = await Runtime.run({mode:"trace", code:ed.get(), stdin:sta.value}); busy(false); showViz(vz, ed, r); showOutput(out, r); vz.focus({preventScroll:true}); };
  const ed = makeCodeEditor(host.querySelector(".ed"), code, go, onChange, label);
  runB.onclick = go; stB.onclick = step;
  inB.onclick = () => sd.classList.toggle("show");
  rsB.onclick = () => { ed.set(code); out.classList.remove("show"); vz.classList.remove("show"); ed.clearViz(); };
  ed.stdin = () => sta.value;
  return ed;
}

/* test results with expected / got */
function diffPair(a, b){
  let i = 0; while (i < a.length && i < b.length && a[i] === b[i]) i++;
  let j = 0; while (j < a.length - i && j < b.length - i && a[a.length - 1 - j] === b[b.length - 1 - j]) j++;
  const mk = s => esc(s.slice(0, i)) + (s.length - j > i ? "<mark>" + esc(s.slice(i, s.length - j)) + "</mark>" : "") + esc(s.slice(s.length - j));
  return [mk(a), mk(b)];
}
function resultItems(results){
  return results.map((x, j) => {
    let h = '<li class="' + (x.ok ? "y" : "n") + '" style="animation-delay:' + j * .05 + 's"><b aria-hidden="true">' + (x.ok ? "✓" : "✗") + '</b><span><span class="sr">' + (x.ok ? t("passed") : t("failed")) + ": </span>" + esc(x.msg);
    if (!x.ok && x.expr != null) { const [e, g] = diffPair(x.exp, x.got);
      h += '<span class="eg"><span>' + t("called") + "</span><code>" + esc(x.expr) + "</code><span>" + t("expected") + "</span><code>" + e + "</code><span>" + t("got") + "</span><code>" + g + "</code></span>"; }
    return h + "</span></li>";
  }).join("");
}

/* ---------- sidebar & search ---------- */
function renderSide(active){
  const done = allDone(), fin = store.exams["exam-final"];
  let h = '<div class="overall"><div><span>' + t("solved") + "</span><span>" + done + " / " + totalEx + '</span></div><div class="bar" role="progressbar" aria-valuemin="0" aria-valuemax="' + totalEx + '" aria-valuenow="' + done + '" aria-label="' + esc(t("solved")) + '"><i id="ovb"></i></div></div>';
  const link = (href, icon, label, extra) => '<a href="#' + href + '"' + (active === href ? ' class="on" aria-current="page"' : "") + '><span class="n" aria-hidden="true">' + icon + "</span>" + label + (extra || "") + "</a>";
  h += link("home", "⌂", t("nav_home")) + link("exams", "✎", t("nav_exams"), '<span class="p">' + Object.values(store.exams).filter(x => x.passed).length + "/5 " + t("passed_s") + "</span>") + link("playground", "›_", t("nav_play"));
  LEVELS.forEach(L => {
    h += "<h5>" + LV(L.name) + "</h5>";
    mods.forEach((m, i) => { if (m.lv !== L.name) return;
      const d = modDone(m);
      h += '<a href="#' + m.id + '"' + (active === m.id ? ' class="on" aria-current="page"' : "") + '><span class="n" aria-hidden="true">' + String(i + 1).padStart(2, "0") + "</span>" + esc(m.t) + '<span class="p' + (d === m.E.length ? " full" : "") + '">' + d + "/" + m.E.length + "</span></a>"; });
  });
  h += "<h5>" + t("nav_tools") + "</h5>" + link("certificate", fin && fin.passed ? "★" : "☆", t("nav_cert")) + link("progress", "⇅", t("nav_progress")) + link("selftest", "✓", t("nav_selftest"));
  $("#side").innerHTML = h;
  requestAnimationFrame(() => { const b = $("#ovb"); if (b) b.style.width = (done / totalEx * 100).toFixed(1) + "%"; });
  $("#tExams").classList.toggle("on", active.startsWith("exam"));
  $("#tPlay").classList.toggle("on", active === "playground");
}
let index = [];
function buildIndex(){
  index = [];
  mods.forEach(m => {
    index.push({t:m.t, s:t("s_module") + " · " + LV(m.lv), h:"#" + m.id, k:(m.t + " " + m.b).toLowerCase()});
    m.L.forEach((l, i) => index.push({t:l.t, s:t("s_lesson", m.t), h:"#" + m.id, a:"L" + i, k:(l.t + " " + l.h.replace(/<[^>]+>/g, " ")).toLowerCase()}));
    m.E.forEach((e, i) => index.push({t:e.t, s:t("s_exercise", m.t), h:"#" + m.id, a:"E" + i, k:(e.t + " " + e.q.replace(/<[^>]+>/g, " ")).toLowerCase()}));
    index.push({t:m.t + " · " + t("module_exam"), s:t("s_quiz", m.Q.length), h:"#" + m.id, a:"QZ", k:(m.t + " exam quiz test examen").toLowerCase()});
  });
  LEVELS.forEach(L => index.push({t:t("exam_of", LV(L.name)), s:t("timed_exam"), h:"#" + L.slug, k:(L.name + " exam test examen " + LV(L.name)).toLowerCase()}));
  [["exam-final", t("final_exam"), "final exam examen certificate"], ["certificate", t("nav_cert"), "certificate certificat"], ["progress", t("nav_progress"), "backup export import restore sauvegarde"], ["playground", t("nav_play"), "playground turtle matplotlib chart"]]
    .forEach(([h, title, k]) => index.push({t:title, s:"PyZero", h:"#" + h, k}));
}
let pendingAnchor = null;
const q = $("#q"), sres = $("#sres");
q.addEventListener("input", () => {
  const v = q.value.trim().toLowerCase();
  if (v.length < 2) { sres.style.display = "none"; q.setAttribute("aria-expanded", "false"); return; }
  const hits = index.filter(x => x.t.toLowerCase().includes(v)).concat(index.filter(x => !x.t.toLowerCase().includes(v) && x.k.includes(v))).slice(0, 12);
  sres.innerHTML = hits.length ? hits.map((x, i) => '<a href="' + x.h + '" data-i="' + i + '">' + esc(x.t) + "<small>" + esc(x.s) + "</small></a>").join("") : '<a href="#home">' + t("no_match") + "<small>" + t("no_match_tip") + "</small></a>";
  sres.style.display = "block"; q.setAttribute("aria-expanded", "true");
  sres.querySelectorAll("a[data-i]").forEach(a => a.addEventListener("click", () => { pendingAnchor = hits[+a.dataset.i].a || null; sres.style.display = "none"; q.value = ""; if (location.hash === a.getAttribute("href")) route(); }));
});
q.addEventListener("keydown", e => { if (e.key === "ArrowDown") { const f = sres.querySelector("a"); if (f) { e.preventDefault(); f.focus(); } } if (e.key === "Escape") { sres.style.display = "none"; q.value = ""; } });
sres.addEventListener("keydown", e => { const as = [...sres.querySelectorAll("a")], i = as.indexOf(document.activeElement);
  if (e.key === "ArrowDown" && i < as.length - 1) { e.preventDefault(); as[i + 1].focus(); }
  if (e.key === "ArrowUp") { e.preventDefault(); (i > 0 ? as[i - 1] : q).focus(); }
  if (e.key === "Escape") { sres.style.display = "none"; q.focus(); } });
document.addEventListener("click", e => { if (!e.target.closest(".search")) sres.style.display = "none"; if (!e.target.closest(".side,.menu")) $("#side").classList.remove("open"); });
$("#menuBtn").onclick = () => { if (innerWidth <= 960) $("#side").classList.toggle("open"); else { $("#wrap").classList.toggle("collapsed"); setTimeout(() => document.querySelectorAll(".CodeMirror").forEach(c => c.CodeMirror && c.CodeMirror.refresh()), 320); } };

/* ---------- home ---------- */
function home(){
  const next = mods.find(m => modDone(m) < m.E.length) || mods[0];
  const map = LEVELS.map(L => {
    const ms = mods.map((m, i) => [m, i]).filter(([m]) => m.lv === L.name);
    const tot = ms.reduce((a, [m]) => a + m.E.length, 0), dn = ms.reduce((a, [m]) => a + modDone(m), 0);
    const ex = store.exams[L.slug];
    return '<section class="lvgrp rv" aria-label="' + esc(LV(L.name)) + '"><div class="lvhead"><h3>' + LV(L.name) + "<small>" + LVD(L.name) + " · " + t("n_modules", ms.length) + '</small></h3><div class="lvprog"><div class="sbar"><i class="' + (dn === tot ? "pass" : "") + '" style="width:' + (dn / tot * 100).toFixed(1) + '%"></i></div><span>' + dn + "/" + tot + '</span><a href="#' + L.slug + '">' + (ex ? (ex.passed ? "✓ " : "") + t("exam_best", ex.best) : t("level_exam") + " →") + "</a></div></div>" +
      '<div class="mcards">' + ms.map(([m, i]) => { const d = modDone(m), full = d === m.E.length, qz = store.quiz[m.id];
        return '<a class="mc' + (full ? " done" : "") + (m === next ? " next" : "") + '" href="#' + m.id + '"><div class="th" aria-hidden="true">' + ill(m.id, "") + "</div>" + (full ? '<span class="badge">✓ ' + t("done") + "</span>" : m === next ? '<span class="badge">' + t("up_next") + "</span>" : "") +
          '<div class="bd"><span class="ix">' + t("module_n", String(i + 1).padStart(2, "0")) + "</span><h4>" + esc(m.t) + '</h4><div class="meta"><div class="row"><span>' + t("n_ex_done", d, m.E.length) + "</span><span>" + t("exam_short", qz != null ? qz + "%" : "–") + '</span></div><div class="sbar"><i class="' + (full ? "pass" : "") + '" style="width:' + (d / m.E.length * 100).toFixed(1) + '%"></i></div></div></div></a>'; }).join("") + "</div></section>";
  }).join("");
  const nLessons = mods.reduce((a, m) => a + m.L.length, 0), nQ = mods.reduce((a, m) => a + m.Q.length, 0);
  $("#main").innerHTML = '<section class="band hero"><div class="inner"><div class="hgrid"><div><h1>' + t("hero_h1") + '</h1><p class="lead">' + t("hero_lead") + "</p>" +
    '<div class="stats">' + [[mods.length, t("st_modules")], [nLessons, t("st_lessons")], [totalEx, t("st_ex")], [nQ, t("st_q")], [allDone(), t("st_solved")]].map(([n, l]) => '<div><span data-count="' + n + '">' + n + "</span><small>" + l + "</small></div>").join("") + "</div>" +
    '<div class="ctas"><a class="cta" href="#' + next.id + '">' + (allDone() ? t("continue") : t("start")) + ": " + esc(next.t) + ' →</a><a class="cta ghost" href="#exams">' + t("take_exam") + '</a></div></div><div class="hpic" aria-hidden="true">' + HERO() + "</div></div></div></section>" +
    '<section class="band"><div class="inner"><h2 class="hsec rv">' + t("course_modules") + '</h2><div id="map">' + map + "</div></div></section>" +
    '<section class="band" style="padding-top:0"><div class="inner"><div class="examband rv"><div><h2>' + t("ready_h") + "</h2><p>" + t("ready_p") + '</p><a class="cta" href="#exams">' + t("open_exams") + ' →</a></div><svg viewBox="0 0 240 180" aria-hidden="true">' + ILL_EXAM() + "</svg></div></div></section>" +
    '<section class="band" style="padding-top:0"><div class="inner"><div class="feat">' + [1, 2, 3, 4, 5, 6].map(n => '<div class="rv"><h4>' + t("f" + n + "_h") + "</h4><p>" + t("f" + n + "_p") + "</p></div>").join("") +
    '</div><p style="color:var(--mute);font-size:.88rem;margin-top:22px">' + t("shortcuts") + "</p></div></section>";
  countUp($("#main"));
  reveal($("#main"));
}

/* ---------- module page ---------- */
function moduleView(mi){
  const m = mods[mi];
  const prev = mods[mi - 1], next = mods[mi + 1];
  const qbest = store.quiz[m.id];
  let h = '<section class="band mhead"><div class="inner"><div class="mgrid"><div><div class="crumb"><span class="lvl">' + LV(m.lv) + "</span>" + t("module_of", mi + 1, mods.length) + "</div><h1>" + esc(m.t) + "</h1><p>" + esc(m.b) + "</p>" +
    (LANG !== "en" ? '<p class="langnote">' + t("content_en") + "</p>" : "") +
    '<div class="mstat"><span><b>' + m.L.length + "</b> " + t("lessons") + "</span><span><b>" + modDone(m) + "/" + m.E.length + "</b> " + t("ex_solved") + "</span><span><b>" + (qbest != null ? qbest + "%" : "–") + "</b> " + t("exam_best_lbl") + "</span></div>" +
    '<nav class="toc" aria-label="' + esc(t("on_page")) + '">' + m.L.map((l, i) => '<a href="#' + m.id + '" data-a="L' + i + '">' + (i + 1) + ". " + esc(l.t) + "</a>").join("") + '<a class="ex" href="#' + m.id + '" data-a="EX">✎ ' + t("exercises") + " (" + m.E.length + ')</a><a class="qz" href="#' + m.id + '" data-a="QZ">★ ' + t("module_exam") + "</a></nav></div>" + '<div aria-hidden="true">' + ill(m.id, "") + "</div></div></div></section>";
  h += '<section class="band"><div class="read">';
  m.L.forEach((l, i) => { h += '<article class="lesson rv" id="L' + i + '"><h2><small>' + (mi + 1) + "." + (i + 1) + "</small>" + esc(l.t) + "</h2>" + l.h + "</article>"; });
  h += '<h2 class="sec" id="EX">' + t("exercises") + '</h2><p class="secsub">' + t("ex_intro") + ' <span class="diff d1">' + t("easy") + '</span> <span class="diff d2">' + t("medium") + '</span> <span class="diff d3">' + t("hard") + "</span></p>";
  m.E.forEach((e, i) => {
    h += '<div class="ex rv' + (store.done[exKey(m, i)] ? " done" : "") + '" id="E' + i + '"><header><span class="num">' + (mi + 1) + "." + (i + 1) + "</span><h3>" + esc(e.t) + '</h3><span class="diff d' + e.lv + '">' + [0, t("easy"), t("medium"), t("hard")][e.lv] + '</span><span class="tick">✓ ' + t("solved_one") + '</span></header><div class="task">' + e.q + "</div>" +
      (e.step ? '<p class="stepnote"><span class="stepb">' + t("step_n", e.step[0], e.step[1]) + "</span>" + (e.step[0] > 1 ? t("step_cont") : t("step_first")) + (e.stub != null && store.code[exKey(m, i - 1)] != null ? ' <button type="button" class="btn contbtn">⤵ ' + t("continue_mine") + "</button>" : "") + "</p>" : "") +
      '<div class="box"><div class="bar2"><span class="lab">' + (isFiles(e.s) ? t("n_files", Object.keys(unpackFiles(e.s).files).length) : "solution.py") + "</span>" + B("run", "▶", t("run")) + B("chk", "✓", t("check")) + B("stp", "⇥", t("step")) + B("hb", "💡", t("hint")) + B("ib", "⌨", t("input")) + B("rs", "↺", t("reset")) + '</div><div class="ed"></div>' + STDIN_HTML() + '<div class="viz" tabindex="-1"></div><div class="res" aria-live="polite"></div><div class="out"></div></div><div class="help"></div></div>';
  });
  h += '<h2 class="sec" id="QZ">' + t("module_exam") + '</h2><p class="secsub">' + t("quiz_intro", m.Q.length) + '</p><div id="quiz"></div>';
  h += '<nav class="pager" aria-label="' + esc(t("a_modnav")) + '">' + (prev ? '<a href="#' + prev.id + '"><small>← ' + t("prev_mod") + "</small>" + esc(prev.t) + "</a>" : "<span></span>") + (next ? '<a class="nx" href="#' + next.id + '"><small>' + t("next_mod") + " →</small>" + esc(next.t) + "</a>" : '<a class="nx" href="#exam-final"><small>' + t("finish_line") + " →</small>" + t("final_exam") + "</a>") + "</nav></div></section>";
  $("#main").innerHTML = h;
  $("#main").querySelectorAll(".runbox").forEach(el => { const c = COURSE.codes[+el.dataset.i]; runBox(el, c.c, c.in); });
  $("#main").querySelectorAll(".toc a").forEach(a => a.addEventListener("click", ev => { ev.preventDefault(); const tg = document.getElementById(a.dataset.a); tg.classList.add("in"); tg.scrollIntoView({behavior:smooth()}); }));
  m.E.forEach((e, i) => wireExercise(m, i, e, document.getElementById("E" + i)));
  moduleQuiz(m, $("#quiz"));
  highlightStatic($("#main"));
  reveal($("#main"));
}

function mergeStub(prev, stub){
  if (isFiles(prev) && stub && typeof stub === "object") {
    const p = unpackFiles(prev);
    for (const [f, txt] of Object.entries(stub)) p.files[f] = p.files[f] != null ? p.files[f].replace(/\s*$/, "") + "\n\n\n" + txt : txt;
    return packFiles(p.files, p.entry);
  }
  return String(prev).replace(/\s*$/, "") + "\n\n\n" + stub;
}
function wireExercise(m, i, e, card){
  const k = exKey(m, i);
  const [runB, chkB, stB, hB, inB, rsB] = card.querySelectorAll(".bar2 button");
  const sd = card.querySelector(".stdin"), sta = sd.querySelector("textarea"), out = card.querySelector(".out"), res = card.querySelector(".res"), vz = card.querySelector(".viz"), help = card.querySelector(".help");
  sta.value = e.in || ""; if (e.in) sd.classList.add("show");
  const keep = [runB.innerHTML, chkB.innerHTML, stB.innerHTML];
  const busy = (on, b, label) => { runB.disabled = chkB.disabled = stB.disabled = on; if (on) b.innerHTML = spin(label); else { runB.innerHTML = keep[0]; chkB.innerHTML = keep[1]; stB.innerHTML = keep[2]; } };
  const pre = () => { if (/\binput\s*\(/.test(ed.get()) && !sta.value) sd.classList.add("show"); if (!Runtime.ready) { out.classList.add("show"); out.innerHTML = '<span class="m">' + t("waiting") + "</span>"; } };
  const doRun = async () => { pre(); busy(true, runB, t("running")); res.classList.remove("show"); const r = await Runtime.run({mode:"run", code:ed.get(), stdin:sta.value}); busy(false); showOutput(out, r); if (r.err) ed.markLine(errLine(r.err)); };
  const doStep = async () => { pre(); busy(true, stB, t("tracing")); const r = await Runtime.run({mode:"trace", code:ed.get(), stdin:sta.value}); busy(false); showViz(vz, ed, r); showOutput(out, r); vz.focus({preventScroll:true}); };
  const doCheck = async () => {
    busy(true, chkB, t("checking"));
    const r = await Runtime.run({mode:"grade", code:ed.get(), tests:e.x, stdin:sta.value});
    busy(false);
    res.classList.add("show");
    const n = r.results.filter(x => x.ok).length;
    res.innerHTML = '<div class="sum ' + (r.passed ? "ok" : "bad") + '">' + (r.passed ? t("all_passed", n) : t("some_passed", n, r.results.length)) + "</div><ul>" + resultItems(r.results) + "</ul>";
    if (r.out || r.err) showOutput(out, r); else out.classList.remove("show");
    if (r.err) ed.markLine(errLine(r.err));
    if (r.passed) {
      card.classList.remove("win"); void card.offsetWidth; card.classList.add("win");
      if (!store.done[k]) { store.done[k] = true; save(); card.classList.add("done"); toast(t("solved_toast", e.t)); renderSide(m.id); burstFrom(chkB); }
    } else { store.tries[k] = (store.tries[k] || 0) + 1; save(); if (level >= 3) drawHelp(); }
  };
  let level = 0;
  const drawHelp = () => {
    let h = "";
    if (level >= 1) h += '<div class="tier"><b>' + t("hint1") + "</b>" + esc(e.hint || t("no_hint")) + "</div>";
    if (level >= 2) h += '<div class="tier"><b>' + t("hint2") + "</b>" + (e.ing && e.ing.length ? '<span class="ings">' + e.ing.map(x => "<code>" + esc(x) + "</code>").join("") + "</span>" : esc(t("no_hint"))) + "</div>";
    if (level >= 3) {
      const unlocked = store.done[k] || (store.tries[k] || 0) >= 2 || card.dataset.force;
      h += '<div class="tier"><b>' + t("hint3") + "</b>" + (unlocked ? '<pre class="static py"><code>' + esc(e.a) + '</code></pre><button class="btn ld" type="button">' + t("copy_editor") + "</button>"
        : '<p class="lock">' + t("sol_locked", Math.max(0, 2 - (store.tries[k] || 0))) + ' <button class="btn force" type="button">' + t("show_anyway") + "</button></p>") + "</div>";
    }
    help.innerHTML = h; help.classList.toggle("show", level > 0);
    hB.querySelector(".tx").textContent = level === 0 ? t("hint") : level < 3 ? t("more_help") : t("hide_help");
    const ld = help.querySelector(".ld"); if (ld) ld.onclick = () => ed.set(e.a);
    const fo = help.querySelector(".force"); if (fo) fo.onclick = () => { card.dataset.force = 1; drawHelp(); };
    highlightStatic(help);
  };
  const saved = store.code[k];
  const ed = makeCodeEditor(card.querySelector(".ed"), saved != null && isFiles(saved) === isFiles(e.s) ? saved : e.s, doRun, v => { store.code[k] = v; save(); }, t("a_editor_ex", e.t));
  const cont = card.querySelector(".contbtn");
  if (cont) cont.onclick = () => { const prev = store.code[exKey(m, i - 1)]; if (prev != null) { ed.set(mergeStub(prev, e.stub)); toast(t("continued")); } };
  runB.onclick = doRun; chkB.onclick = doCheck; stB.onclick = doStep;
  hB.onclick = () => { level = level >= 3 ? 0 : level + 1; drawHelp(); };
  inB.onclick = () => sd.classList.toggle("show");
  rsB.onclick = () => { ed.set(e.s); delete store.code[k]; save(); out.classList.remove("show"); res.classList.remove("show"); vz.classList.remove("show"); ed.clearViz(); };
}

/* ---------- multiple-choice questions ---------- */
function mcqHTML(qq, n, order){
  return '<div class="qcard" id="q' + n + '"><div class="qh"><b>Q' + (n + 1) + '</b><div id="qt' + n + '">' + qq.q + "</div></div>" + (qq.c ? '<pre class="static py"><code>' + esc(qq.c) + "</code></pre>" : "") +
    '<div class="opts" role="radiogroup" aria-labelledby="qt' + n + '">' + order.map((oi, j) => '<button type="button" class="opt" role="radio" aria-checked="false" data-o="' + oi + '"><span class="k" aria-hidden="true">' + "ABCD"[j] + '</span><span class="v">' + esc(qq.o[oi]) + "</span></button>").join("") + '</div><div class="why" aria-live="polite"></div></div>';
}
function wireMCQ(card, onPick){
  const opts = [...card.querySelectorAll(".opt")];
  opts.forEach((b, i) => {
    b.onclick = () => {
      if (card.querySelector(".opts").classList.contains("locked")) return;
      opts.forEach(x => { x.classList.toggle("sel", x === b); x.setAttribute("aria-checked", x === b ? "true" : "false"); });
      onPick(+b.dataset.o);
    };
    b.onkeydown = e => { const d = {ArrowDown:1, ArrowRight:1, ArrowUp:-1, ArrowLeft:-1}[e.key]; if (d) { e.preventDefault(); opts[(i + d + opts.length) % opts.length].focus(); } };
  });
}
function markMCQ(card, qq, picked){
  card.querySelector(".opts").classList.add("locked");
  card.querySelectorAll(".opt").forEach(b => { const o = +b.dataset.o; b.classList.remove("sel"); b.setAttribute("aria-disabled", "true"); if (o === qq.a) b.classList.add("right"); else if (o === picked) b.classList.add("wrong"); });
  const w = card.querySelector(".why");
  w.innerHTML = (picked === qq.a ? '<b style="color:var(--ok)">' + t("correct") + "</b> " : picked == null ? "<b>" + t("not_answered") + "</b> " : '<b style="color:var(--bad)">' + t("not_quite") + "</b> ") + t("answer") + " <b>" + esc(qq.o[qq.a]) + "</b>. " + esc(qq.w || "");
  w.classList.add("show");
}
function scoreHTML(pct, title, sub){
  return '<div class="score"><div class="ring" style="--c:' + (pct >= 70 ? "var(--ok)" : "var(--bad)") + '" data-v="' + pct + '" role="img" aria-label="' + pct + '%"><span>' + pct + "%</span></div><div><h3>" + title + "</h3><p>" + sub + "</p></div></div>";
}
function animateRing(root){
  root.querySelectorAll(".ring[data-v]").forEach(r => { const end = +r.dataset.v; if (REDUCED) { r.style.setProperty("--v", end); return; }
    const t0 = performance.now(); const st = now => { const k = Math.min(1, (now - t0) / 1000); r.style.setProperty("--v", (end * (1 - Math.pow(1 - k, 3))).toFixed(1)); if (k < 1) requestAnimationFrame(st); }; requestAnimationFrame(st); });
}
function moduleQuiz(m, host){
  const picks = {};
  const orders = m.Q.map(qq => shuffle(qq.o.map((_, i) => i)));
  host.innerHTML = '<div class="qwrap">' + m.Q.map((qq, n) => mcqHTML(qq, n, orders[n])).join("") + '</div><div class="qbar"><button class="cta" id="qsub" type="button">' + t("submit_answers") + '</button><span class="warnline" id="qwarn" role="alert"></span></div>';
  host.querySelectorAll(".qcard").forEach((c, n) => { c.classList.add("rv"); wireMCQ(c, o => { picks[n] = o; }); });
  let armed = false;
  host.querySelector("#qsub").onclick = () => {
    const missing = m.Q.length - Object.keys(picks).length;
    const warn = host.querySelector("#qwarn");
    if (missing && !armed) { armed = true; warn.textContent = t("unanswered", missing); warn.classList.add("show"); return; }
    const right = m.Q.filter((qq, n) => picks[n] === qq.a).length, pct = Math.round(right / m.Q.length * 100);
    host.querySelectorAll(".qcard").forEach((c, n) => markMCQ(c, m.Q[n], picks[n]));
    store.quiz[m.id] = Math.max(store.quiz[m.id] || 0, pct); save();
    const box = document.createElement("div");
    box.innerHTML = scoreHTML(pct, t("n_correct", right, m.Q.length), pct >= 70 ? t("quiz_pass") : t("quiz_fail"));
    host.prepend(box.firstChild);
    animateRing(host);
    host.querySelector(".qbar").innerHTML = '<button class="cta ghost" id="qre" type="button">↺ ' + t("retake") + "</button>";
    host.querySelector("#qre").onclick = () => { moduleQuiz(m, host); reveal(host); host.scrollIntoView({behavior:smooth()}); };
    host.scrollIntoView({behavior:smooth()});
    if (pct >= 70) setTimeout(() => burstFrom(host.querySelector(".score")), 350);
  };
  highlightStatic(host);
}

/* ---------- exam centre & timed exams ---------- */
const EXAMS = LEVELS.map(L => ({id:L.slug, lv:L.name, nq:12, nc:2, min:L.min, pool:mods.filter(m => m.lv === L.name), tasks:COURSE.exam[L.name] || []}))
  .concat([{id:"exam-final", lv:"All", nq:24, nc:3, min:75, pool:mods, tasks:[].concat(COURSE.exam.Intermediate || [], COURSE.exam.Advanced || [], COURSE.exam.Professional || [])}]);
const examTitle = x => x.id === "exam-final" ? t("final_exam") : t("exam_of", LV(x.lv));
let examState = null;
function stopTimer(){ if (examState && examState.timer) clearInterval(examState.timer); }
function sline(best){ return '<div class="sline"><div class="sbar"><i class="' + (best >= 70 ? "pass" : "") + '" style="width:' + (best || 0) + '%"></i><u title="' + esc(t("pass_mark")) + '"></u></div><span>' + (best != null ? best + "%" : "–") + "</span></div>"; }
function examsHub(){
  const fin = EXAMS[EXAMS.length - 1], fr = store.exams[fin.id];
  let h = '<section class="band mhead"><div class="inner"><div class="mgrid"><div><div class="crumb">' + t("exam_centre") + "</div><h1>" + t("prove_h") + "</h1><p>" + t("prove_p") + '</p></div><svg viewBox="0 0 240 180" aria-hidden="true">' + ILL_EXAM() + "</svg></div></div></section>";
  h += '<section class="band"><div class="inner">';
  h += '<a class="xfinal rv" href="#' + fin.id + '"><div><span class="over">' + t("whole_course") + "</span><h2>" + t("final_exam") + "</h2><p>" + t("final_p", fin.nq, fin.nc, mods.length) + "</p></div>" +
    '<div><div class="kv"><div><b>' + fin.nq + "</b><small>" + t("questions") + "</small></div><div><b>" + fin.nc + "</b><small>" + t("coding_tasks") + "</small></div><div><b>" + fin.min + "</b><small>" + t("minutes") + "</small></div><div><b>" + (fr ? fr.best + "%" : "–") + "</b><small>" + t("your_best") + '</small></div></div><div style="margin-top:16px;text-align:right"><span class="cta">' + (fr ? t("retake_final") : t("start_final")) + " →</span></div></div></a>";
  h += '<h2 class="hsec">' + t("level_exams") + '</h2><div class="xlist"><div class="xrow hd" aria-hidden="true"><span>' + t("exam") + "</span><span>" + t("questions") + "</span><span>" + t("coding") + "</span><span>" + t("time") + "</span><span>" + t("best_mark") + "</span><span></span></div>" +
    EXAMS.slice(0, -1).map(x => { const r = store.exams[x.id];
      return '<a class="xrow" href="#' + x.id + '"><span class="nm"><b>' + examTitle(x) + "</b><small>" + t("n_modules", x.pool.length) + " · " + (r ? (r.passed ? "✓ " + t("passed_s") : t("n_attempts", r.tries)) : t("not_taken")) + '</small></span><span class="num">' + x.nq + '</span><span class="num">' + x.nc + '</span><span class="num">' + x.min + " min</span>" + sline(r ? r.best : null) + '<span class="go' + (r ? " ghost" : "") + '">' + (r ? t("retake_s") : t("start_s")) + " →</span></a>"; }).join("") + "</div>";
  h += '<h2 class="hsec">' + t("module_exams") + '</h2><p class="secsub">' + t("module_exams_p") + '</p><div class="xlist">';
  LEVELS.forEach(L => {
    h += '<div class="grp">' + LV(L.name) + "</div>";
    mods.forEach((m, i) => { if (m.lv !== L.name) return; const b = store.quiz[m.id];
      h += '<a class="xrow mrow" href="#' + m.id + '" data-qz="1"><span class="ix">' + String(i + 1).padStart(2, "0") + '</span><span class="nm"><b>' + esc(m.t) + '</b></span><span class="nm lv"><small>' + t("n_questions", m.Q.length) + "</small></span>" + sline(b) + '<span class="go ghost">' + t("open") + "</span></a>"; });
  });
  h += '</div><p class="secsub" style="margin-top:8px">' + t("selftest_tip") + "</p></div></section>";
  $("#main").innerHTML = h;
  $("#main").querySelectorAll("a[data-qz]").forEach(a => a.addEventListener("click", () => { pendingAnchor = "QZ"; }));
  reveal($("#main"));
}
function examIntro(x){
  const r = store.exams[x.id];
  $("#main").innerHTML = '<section class="band mhead"><div class="inner"><div class="mgrid"><div><div class="crumb"><a href="#exams" style="color:var(--mute)">← ' + t("exam_centre") + '</a><span class="lvl">' + (x.id === "exam-final" ? t("whole_course") : LV(x.lv)) + "</span></div><h1>" + examTitle(x) + "</h1><p>" + t("intro_p") + "</p></div>" +
    '<svg viewBox="0 0 240 180" aria-hidden="true">' + ILL_EXAM() + "</svg></div></div></section>" +
    '<section class="band"><div class="read"><div class="rules"><div><b>' + x.nq + "</b><small>" + t("rule_mc") + "</small></div><div><b>" + x.nc + "</b><small>" + t("rule_code") + "</small></div><div><b>" + x.min + " min</b><small>" + t("rule_time") + "</small></div><div><b>70%</b><small>" + t("pass_mark") + "</small></div></div>" +
    '<div class="call note"><b>' + t("how_code_h") + "</b><div>" + t("how_code_p") + "</div></div>" +
    (r ? '<p class="secsub">' + t("best_so_far", r.best) + (r.passed ? " (" + t("passed_s") + ")" : "") + ".</p>" : "") +
    '<button class="cta" id="xgo" type="button">' + t("start_exam") + " →</button></div></section>";
  $("#xgo").onclick = () => startExam(x);
}
function startExam(x){
  const qs = shuffle(x.pool.flatMap(m => m.Q.map(qq => Object.assign({mod:m.t}, qq)))).slice(0, x.nq);
  let tasks = shuffle(x.tasks).slice(0, x.nc);
  if (x.id === "exam-final") tasks = ["Intermediate", "Advanced", "Professional"].map(l => shuffle(COURSE.exam[l] || [])[0]).filter(Boolean);
  examState = {x, qs, tasks, orders:qs.map(qq => shuffle(qq.o.map((_, i) => i))), picks:{}, eds:[], end:Date.now() + x.min * 60000, done:false, warned:{}};
  const total = qs.length + tasks.length;
  let h = '<div class="xhead"><h1>' + examTitle(x) + '</h1><span class="timer" id="tm" role="timer" aria-label="' + esc(t("time_left")) + '">⏱ --:--</span><button class="btn chk" id="xsub" type="button">' + t("submit_exam") + '</button></div><section class="band"><div class="read"><nav class="nav" id="xnav" aria-label="' + esc(t("questions")) + '">' +
    Array.from({length:total}, (_, i) => '<a href="#' + x.id + '" data-j="' + i + '" class="' + (i >= qs.length ? "code" : "") + '" aria-label="' + esc(t("question_n", i + 1)) + '">' + (i + 1) + "</a>").join("") + "</nav>";
  h += qs.map((qq, n) => mcqHTML(qq, n, examState.orders[n])).join("");
  h += tasks.map((tk, j) => '<div class="ex" id="q' + (qs.length + j) + '"><header><span class="num">Q' + (qs.length + j + 1) + "</span><h3>" + esc(tk.t) + '</h3><span class="diff d' + tk.lv + '">' + t("coding_pts") + '</span></header><div class="task">' + tk.q + '</div><div class="xed"></div><div class="xres"></div></div>').join("");
  h += '<div class="qbar"><button class="cta" id="xsub2" type="button">' + t("submit_exam") + '</button><span class="warnline" id="xwarn" role="alert"></span></div></div></section>';
  $("#main").innerHTML = h;
  const nav = $("#xnav");
  qs.forEach((qq, n) => wireMCQ(document.getElementById("q" + n), o => { examState.picks[n] = o; nav.children[n].classList.add("ans"); }));
  tasks.forEach((tk, j) => { const ed = runBox(document.querySelector("#q" + (qs.length + j) + " .xed"), tk.s, "", "answer.py", v => { if (v.trim() !== tk.s.trim()) nav.children[qs.length + j].classList.add("ans"); }); examState.eds.push(ed); });
  nav.querySelectorAll("a").forEach(a => a.addEventListener("click", ev => { ev.preventDefault(); const tg = document.getElementById("q" + a.dataset.j); tg.scrollIntoView({behavior:smooth()}); const f = tg.querySelector(".opt,textarea,.CodeMirror textarea"); if (f) f.focus({preventScroll:true}); }));
  let armed = false;
  const submit = () => {
    const missing = qs.length - Object.keys(examState.picks).length;
    if (missing && !armed) { armed = true; const w = $("#xwarn"); w.textContent = t("unanswered_mc", missing); w.classList.add("show"); w.scrollIntoView({behavior:smooth(), block:"center"}); return; }
    finishExam();
  };
  $("#xsub").onclick = submit; $("#xsub2").onclick = submit;
  const tm = $("#tm");
  const upd = () => { const left = Math.max(0, examState.end - Date.now()); const s = Math.ceil(left / 1000);
    tm.textContent = "⏱ " + String(Math.floor(s / 60)).padStart(2, "0") + ":" + String(s % 60).padStart(2, "0"); tm.classList.toggle("low", s <= 60);
    [300, 60].forEach(w => { if (s <= w && !examState.warned[w]) { examState.warned[w] = 1; if (s > 0) toast(t("mins_left", Math.ceil(s / 60))); } });
    if (left <= 0 && !examState.done) { toast(t("time_up")); finishExam(); } };
  upd(); examState.timer = setInterval(upd, 1000);
  highlightStatic($("#main"));
  window.scrollTo(0, 0);
}
async function finishExam(){
  const st = examState; if (!st || st.done) return; st.done = true; stopTimer();
  document.querySelectorAll("#xsub,#xsub2").forEach(b => { b.disabled = true; b.innerHTML = spin(t("grading")); });
  const {x, qs, tasks} = st;
  const mcRight = qs.filter((qq, n) => st.picks[n] === qq.a).length;
  const codeRes = [];
  for (let j = 0; j < tasks.length; j++) {
    const r = await Runtime.run({mode:"grade", code:st.eds[j].get(), tests:tasks[j].x, stdin:st.eds[j].stdin()});
    const ok = r.results.filter(z => z.ok).length, frac = r.results.length ? ok / r.results.length : 0;
    codeRes.push({r, pts:r.passed ? 3 : Math.round(frac * 3 * 10) / 10});
  }
  const pts = mcRight + codeRes.reduce((a, c) => a + c.pts, 0), max = qs.length + tasks.length * 3, pct = Math.round(pts / max * 100), pass = pct >= 70;
  const prev = store.exams[x.id] || {best:0, passed:false, tries:0};
  store.exams[x.id] = {best:Math.max(prev.best, pct), passed:prev.passed || pass, last:pct, tries:(prev.tries || 0) + 1, date:prev.passed ? prev.date : (pass ? new Date().toLocaleDateString("en-CA") : prev.date), score:pass && !prev.passed ? pct : prev.score};
  if (pass && x.id === "exam-final") store.exams[x.id].score = Math.max(store.exams[x.id].score || 0, pct);
  save();
  qs.forEach((qq, n) => markMCQ(document.getElementById("q" + n), qq, st.picks[n]));
  tasks.forEach((tk, j) => {
    const c = codeRes[j], el = document.querySelector("#q" + (qs.length + j) + " .xres");
    el.innerHTML = '<div class="res show"><div class="sum ' + (c.r.passed ? "ok" : "bad") + '">' + t("pts_of", c.pts) + "</div><ul>" + resultItems(c.r.results) + (c.r.err ? '<li class="n"><b>✗</b><span>' + esc(c.r.err.trim().split("\n").pop()) + "</span></li>" : "") + "</ul></div>" +
      '<div class="help show" style="margin-top:12px"><div class="tier"><b>' + t("hint3") + '</b><pre class="static py"><code>' + esc(tk.a) + "</code></pre></div></div>";
  });
  const head = document.createElement("section"); head.className = "band"; head.style.paddingBottom = "0";
  head.innerHTML = '<div class="read"><div class="resgrid"><div>' + scoreHTML(pct, pass ? t("passed_title", examTitle(x)) : t("not_yet"), t("res_line", mcRight, qs.length, codeRes.reduce((a, c) => a + c.pts, 0), tasks.length * 3, store.exams[x.id].best)) +
    '<div class="ctas">' + (pass && x.id === "exam-final" ? '<a class="cta" href="#certificate">★ ' + t("get_cert") + "</a>" : "") + '<a class="cta' + (pass && x.id === "exam-final" ? " ghost" : "") + '" href="#' + x.id + '" id="xagain">↺ ' + t("new_attempt") + '</a><a class="cta ghost" href="#exams">' + t("exam_centre") + '</a></div></div><svg viewBox="0 0 240 180" aria-hidden="true">' + (pass ? ILL_PASS() : ILL_RETRY()) + '</svg></div><p class="secsub" style="margin-top:18px">' + t("review") + "</p></div>";
  $(".xhead").replaceWith(head);
  $("#xnav").remove(); const qb = $(".qbar"); if (qb) qb.remove();
  $("#xagain").onclick = ev => { ev.preventDefault(); examIntro(x); window.scrollTo(0, 0); };
  animateRing(head); highlightStatic($("#main"));
  window.scrollTo({top:0, behavior:smooth()});
  $("#main").focus({preventScroll:true});
  if (pass) setTimeout(() => confetti(innerWidth / 2, innerHeight / 3, 160), 400);
  renderSide(x.id);
}

/* ---------- saving files: the Claude preview's download feature when present, a normal download otherwise ---------- */
let dlNS;
const dlReady = (window.claude && typeof window.claude.use === "function") ? Promise.resolve(window.claude.use("downloads")).then(n => { dlNS = n; }, () => { dlNS = null; }) : Promise.resolve(dlNS = null);
async function saveFile(filename, blob){
  if (dlNS === undefined) await dlReady;
  if (dlNS) {
    try { await dlNS.save({filename, data:blob}); return true; }
    catch (e) { if (e && (e.code === "declined" || e.code === "rate_limited")) return false; }
  }
  const url = URL.createObjectURL(blob), a = document.createElement("a");
  a.href = url; a.download = filename; document.body.appendChild(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 4000);
  return true;
}

/* ---------- certificate ---------- */
async function drawCert(cv, name, score, date, id){
  try { if (document.fonts && document.fonts.ready) await document.fonts.ready; } catch (e) {}
  const W = 1600, H = 1130, c = cv.getContext("2d");
  cv.width = W; cv.height = H;
  c.fillStyle = "#fbfaf6"; c.fillRect(0, 0, W, H);
  c.strokeStyle = "#1f4e79"; c.lineWidth = 6; c.strokeRect(40, 40, W - 80, H - 80);
  c.strokeStyle = "#ffd43b"; c.lineWidth = 2; c.strokeRect(62, 62, W - 124, H - 124);
  const grd = c.createLinearGradient(110, 110, 190, 190); grd.addColorStop(.5, "#4b8bbe"); grd.addColorStop(.5, "#ffd43b");
  c.fillStyle = grd; c.beginPath(); c.roundRect ? c.roundRect(110, 110, 84, 84, 20) : c.rect(110, 110, 84, 84); c.fill();
  c.fillStyle = "#0b1018"; c.font = "800 34px 'JetBrains Mono', monospace"; c.textAlign = "center"; c.fillText("py", 152, 164);
  c.textAlign = "left"; c.font = "800 44px Sora, sans-serif"; c.fillStyle = "#1f4e79"; c.fillText("Py", 216, 168); const pw = c.measureText("Py").width; c.fillStyle = "#c79a00"; c.fillText("Zero", 216 + pw, 168);
  c.textAlign = "center";
  c.fillStyle = "#5a6478"; c.font = "600 28px Inter, sans-serif"; c.fillText(t("cert_kicker").toUpperCase(), W / 2, 330);
  c.fillStyle = "#0b1018"; c.font = "800 64px Sora, sans-serif"; c.fillText(t("cert_title"), W / 2, 410);
  c.fillStyle = "#5a6478"; c.font = "400 30px Inter, sans-serif"; c.fillText(t("cert_awarded"), W / 2, 500);
  let size = 92; c.font = "700 " + size + "px Sora, sans-serif"; while (c.measureText(name).width > W - 360 && size > 40) { size -= 4; c.font = "700 " + size + "px Sora, sans-serif"; }
  c.fillStyle = "#1f4e79"; c.fillText(name, W / 2, 610);
  c.strokeStyle = "#ffd43b"; c.lineWidth = 4; c.beginPath(); c.moveTo(W / 2 - 320, 645); c.lineTo(W / 2 + 320, 645); c.stroke();
  c.fillStyle = "#2a3344"; c.font = "400 30px Inter, sans-serif";
  c.fillText(t("cert_body1", score), W / 2, 720); c.fillText(t("cert_body2", mods.length, totalEx), W / 2, 765);
  c.font = "600 26px Inter, sans-serif"; c.fillStyle = "#5a6478";
  c.textAlign = "left"; c.fillText(t("cert_date"), 180, 930); c.fillStyle = "#0b1018"; c.font = "700 30px Inter, sans-serif"; c.fillText(date, 180, 972);
  c.textAlign = "right"; c.fillStyle = "#5a6478"; c.font = "600 26px Inter, sans-serif"; c.fillText(t("cert_id"), W - 180, 930); c.fillStyle = "#0b1018"; c.font = "700 30px 'JetBrains Mono', monospace"; c.fillText(id, W - 180, 972);
  c.textAlign = "center"; c.fillStyle = "#8a93a6"; c.font = "400 22px Inter, sans-serif"; c.fillText("merswil.github.io/python-zero-to-pro", W / 2, 1040);
  c.beginPath(); c.arc(W / 2, 930, 62, 0, Math.PI * 2); c.fillStyle = "#ffd43b"; c.fill(); c.lineWidth = 6; c.strokeStyle = "#e0b11f"; c.stroke();
  c.fillStyle = "#0b1018"; c.font = "800 46px Sora, sans-serif"; c.fillText("★", W / 2, 948);
}
function certId(name, date){ let h = 2166136261; for (const ch of name + "|" + date) { h ^= ch.charCodeAt(0); h = Math.imul(h, 16777619) >>> 0; } return "PZ-" + h.toString(36).toUpperCase().padStart(7, "0"); }
function certificate(){
  const fin = store.exams["exam-final"];
  if (!fin || !fin.passed) {
    $("#main").innerHTML = '<section class="band mhead"><div class="inner"><div class="mgrid"><div><div class="crumb">' + t("nav_cert") + "</div><h1>" + t("cert_locked_h") + "</h1><p>" + t("cert_locked_p") + '</p><div class="ctas" style="margin-top:18px"><a class="cta" href="#exam-final">' + t("start_final") + ' →</a></div></div><svg viewBox="0 0 240 180" aria-hidden="true">' + ILL_EXAM() + "</svg></div></div></section>";
    return;
  }
  const date = fin.date || new Date().toLocaleDateString("en-CA"), score = fin.score || fin.best;
  $("#main").innerHTML = '<section class="band mhead"><div class="inner"><div class="mgrid"><div><div class="crumb">' + t("nav_cert") + "</div><h1>" + t("cert_h") + "</h1><p>" + t("cert_p") + '</p></div><svg viewBox="0 0 240 180" aria-hidden="true">' + ILL_PASS() + "</svg></div></div></section>" +
    '<section class="band"><div class="read"><form class="certform" id="cf"><label>' + t("cert_name") + '<input id="cname" maxlength="60" autocomplete="name" value="' + esc(store.certName || "") + '" required></label><button class="cta" type="submit">' + t("cert_make") + '</button></form><div class="certwrap"><canvas id="cv" role="img" aria-label="' + esc(t("nav_cert")) + '"></canvas></div><div class="ctas" style="margin-top:16px"><button class="cta" id="cdl" type="button">⇩ ' + t("cert_dl") + '</button></div><p class="secsub" style="margin-top:12px">' + t("cert_note") + "</p></div></section>";
  const cv = $("#cv");
  const render = async () => { const name = ($("#cname").value || "").trim() || t("cert_yourname"); store.certName = $("#cname").value.trim(); save(); await drawCert(cv, name, score, date, certId(name, date)); };
  $("#cdl").onclick = () => cv.toBlob(b => { if (b) saveFile("pyzero-certificate.png", b).then(ok => { if (ok) toast(t("cert_saved")); }); }, "image/png");
  $("#cf").onsubmit = e => { e.preventDefault(); render(); };
  render();
}

/* ---------- progress backup ---------- */
function progressPage(){
  const nQuiz = Object.keys(store.quiz).length, nExam = Object.values(store.exams).filter(x => x.passed).length;
  $("#main").innerHTML = '<section class="band mhead"><div class="inner"><div class="mgrid"><div><div class="crumb">' + t("nav_tools") + "</div><h1>" + t("nav_progress") + "</h1><p>" + t("prog_p") + '</p></div><div aria-hidden="true">' + ill("files", "") + "</div></div></div></section>" +
    '<section class="band"><div class="read"><div class="kv" style="margin-bottom:24px"><div><b>' + allDone() + "</b><small>" + t("st_solved") + "</small></div><div><b>" + nQuiz + "</b><small>" + t("prog_quizzes") + "</small></div><div><b>" + nExam + "</b><small>" + t("prog_exams") + "</small></div><div><b>" + Object.keys(store.code).length + "</b><small>" + t("prog_drafts") + "</small></div></div>" +
    '<div class="pcard"><h3>' + t("exp_h") + "</h3><p>" + t("exp_p") + '</p><div class="ctas"><button class="cta" id="pdl" type="button">⇩ ' + t("exp_dl") + '</button><button class="cta ghost" id="pcp" type="button">' + t("exp_copy") + '</button></div><textarea id="ptext" readonly rows="4" aria-label="' + esc(t("exp_h")) + '"></textarea></div>' +
    '<div class="pcard"><h3>' + t("imp_h") + "</h3><p>" + t("imp_p") + '</p><label class="filebtn">' + t("imp_file") + '<input type="file" id="pfile" accept=".json,application/json"></label><textarea id="pin" rows="4" placeholder="' + esc(t("imp_paste")) + '" aria-label="' + esc(t("imp_paste")) + '"></textarea>' +
    '<fieldset class="radios"><legend>' + t("imp_mode") + '</legend><label><input type="radio" name="pm" value="merge" checked> ' + t("imp_merge") + '</label><label><input type="radio" name="pm" value="replace"> ' + t("imp_replace") + '</label></fieldset><button class="cta" id="pgo" type="button">' + t("imp_go") + '</button><p class="warnline" id="pmsg" role="status"></p></div>' +
    '<div class="pcard danger"><h3>' + t("reset_h") + "</h3><p>" + t("reset_p") + '</p><button class="cta ghost" id="preset" type="button">' + t("reset_go") + "</button></div></div></section>";
  const payload = () => JSON.stringify({app:"pyzero", version:1, exported:new Date().toISOString(), data:Object.assign({}, store)});
  $("#ptext").value = payload();
  $("#pdl").onclick = async () => { if (await saveFile("pyzero-progress-" + new Date().toLocaleDateString("en-CA") + ".json", new Blob([payload()], {type:"application/json"}))) toast(t("exp_done")); };
  $("#pcp").onclick = async () => { try { await navigator.clipboard.writeText(payload()); toast(t("copied")); } catch (e) { $("#ptext").select(); toast(t("copy_manual")); } };
  $("#pfile").onchange = async e => { const f = e.target.files[0]; if (f) $("#pin").value = await f.text(); };
  const msg = (s, bad) => { const p = $("#pmsg"); p.textContent = s; p.style.color = bad ? "var(--bad)" : "var(--ok)"; p.classList.add("show"); };
  $("#pgo").onclick = () => {
    let obj; try { obj = JSON.parse($("#pin").value); } catch (e) { return msg(t("imp_bad"), true); }
    const d = obj && obj.app === "pyzero" ? obj.data : obj;
    if (!d || typeof d !== "object" || !("done" in d)) return msg(t("imp_bad"), true);
    const mode = document.querySelector("input[name=pm]:checked").value;
    if (mode === "replace") { store = Object.assign({done:{}, code:{}, quiz:{}, exams:{}, tries:{}}, d); }
    else {
      Object.assign(store.done, d.done || {});
      for (const [k, v] of Object.entries(d.quiz || {})) store.quiz[k] = Math.max(store.quiz[k] || 0, v);
      for (const [k, v] of Object.entries(d.exams || {})) { const c = store.exams[k]; store.exams[k] = !c ? v : Object.assign({}, c, {best:Math.max(c.best, v.best), passed:c.passed || v.passed, tries:(c.tries || 0) + (v.tries || 0), date:c.date || v.date, score:Math.max(c.score || 0, v.score || 0) || undefined}); }
      for (const [k, v] of Object.entries(d.code || {})) if (store.code[k] == null) store.code[k] = v;
      if (!store.certName && d.certName) store.certName = d.certName;
    }
    ["done", "code", "quiz", "exams", "tries"].forEach(k => { if (!store[k] || typeof store[k] !== "object") store[k] = {}; });
    save(); renderSide("progress"); msg(t("imp_ok", allDone()));
  };
  let armed = false;
  $("#preset").onclick = () => {
    if (!armed) { armed = true; $("#preset").textContent = t("reset_confirm"); setTimeout(() => { armed = false; const b = $("#preset"); if (b) b.textContent = t("reset_go"); }, 5000); return; }
    const lang = store.lang; store = {done:{}, code:{}, quiz:{}, exams:{}, tries:{}, lang}; save(); renderSide("progress"); progressPage(); toast(t("reset_done"));
  };
}

/* ---------- self-test: runs every example, model solution, starter and quiz snippet in THIS browser ---------- */
const EXPECTED_ERR = ["NameError: name 'undefined_name' is not defined"];
function selfTest(){
  const jobs = [];
  mods.forEach(m => {
    m.L.forEach(L => L.codes.forEach(ci => jobs.push({k:t("j_example"), w:m.t + " / " + L.t, mode:"run", code:COURSE.codes[ci].c, stdin:COURSE.codes[ci].in, expect:"noerr"})));
    const first = m.L.find(L => L.codes.length);
    if (first) jobs.push({k:t("j_trace"), w:m.t, mode:"trace", code:COURSE.codes[first.codes[0]].c, stdin:COURSE.codes[first.codes[0]].in, expect:"steps"});
    m.E.forEach(e => { jobs.push({k:t("j_solution"), w:m.t + " / " + e.t, mode:"grade", code:e.a, tests:e.x, stdin:e.in, expect:"pass"}); jobs.push({k:t("j_starter"), w:m.t + " / " + e.t, mode:"grade", code:e.s, tests:e.x, stdin:e.in, expect:"fail"}); });
    m.Q.forEach(qq => { if (qq.c && qq.out) jobs.push({k:t("j_question"), w:m.t, mode:"run", code:qq.c, stdin:"", expect:"out", out:qq.o[qq.a]}); });
  });
  Object.entries(COURSE.exam).forEach(([lv, ts]) => ts.forEach(tk => { jobs.push({k:t("j_task"), w:lv + " / " + tk.t, mode:"grade", code:tk.a, tests:tk.x, stdin:"", expect:"pass"}); jobs.push({k:t("j_tstarter"), w:lv + " / " + tk.t, mode:"grade", code:tk.s, tests:tk.x, stdin:"", expect:"fail"}); }));
  jobs.push({k:t("j_turtle"), w:"turtle", mode:"run", code:"import turtle\nturtle.forward(50)\nturtle.left(90)\nturtle.forward(50)", stdin:"", expect:"svg"});
  $("#main").innerHTML = '<section class="band mhead"><div class="inner"><div class="mgrid"><div><div class="crumb">' + t("nav_tools") + "</div><h1>" + t("nav_selftest") + "</h1><p>" + t("st_p", jobs.length) + '</p></div><div aria-hidden="true">' + ill("professional", "") + "</div></div></div></section>" +
    '<section class="band"><div class="read"><div class="kv" style="margin-bottom:16px"><div><b id="stDone">0</b><small>' + t("st_of", jobs.length) + '</small></div><div><b id="stOk" style="color:var(--ok)">0</b><small>' + t("st_ok") + '</small></div><div><b id="stBad">0</b><small>' + t("st_bad") + '</small></div><div><b id="stT">–</b><small>' + t("st_secs") + "</small></div></div>" +
    '<div class="bar" style="height:10px;margin-bottom:20px"><i id="stBar"></i></div><button class="cta" id="stGo" type="button">' + t("st_go") + '</button><div id="stOut" style="margin-top:20px" aria-live="polite"></div></div></section>';
  $("#stGo").onclick = async () => {
    const go = $("#stGo"); go.disabled = true; go.innerHTML = spin(t("running"));
    const t0 = performance.now(); let ok = 0, bad = 0; const fails = [];
    for (let i = 0; i < jobs.length; i++) {
      const j = jobs[i];
      const r = await Runtime.run({mode:j.mode, code:j.code, tests:j.tests || "", stdin:j.stdin || ""});
      const last = r.err ? r.err.trim().split("\n").pop() : "";
      let good;
      if (j.expect === "noerr") good = !r.err || EXPECTED_ERR.includes(last);
      else if (j.expect === "pass") good = r.passed;
      else if (j.expect === "fail") good = !r.passed && r.results.length > 0;
      else if (j.expect === "steps") good = r.steps && r.steps.length > 0 && (!r.err || EXPECTED_ERR.includes(last));
      else if (j.expect === "svg") good = !r.err && /^<svg/.test(r.svg || "");
      else good = !r.err && r.out.trim() === j.out;
      if (good) ok++; else { bad++; fails.push({j, r}); }
      if (i % 5 === 0 || i === jobs.length - 1) {
        $("#stDone").textContent = i + 1; $("#stOk").textContent = ok; $("#stBad").textContent = bad; $("#stBad").style.color = bad ? "var(--bad)" : "";
        $("#stBar").style.width = ((i + 1) / jobs.length * 100).toFixed(1) + "%"; $("#stT").textContent = ((performance.now() - t0) / 1000).toFixed(0);
      }
    }
    go.disabled = false; go.innerHTML = t("st_again");
    $("#stOut").innerHTML = bad ? '<div class="res show"><div class="sum bad">' + t("st_found", bad) + "</div><ul>" + fails.map(f => '<li class="n"><b>✗</b><span><b style="width:auto">' + esc(f.j.k) + "</b> · " + esc(f.j.w) + "<br><code>" + esc((f.r.err || "").trim().split("\n").pop() || (f.r.results || []).filter(x => !x.ok).map(x => x.msg).join("; ") || ("got " + (f.r.out || "").trim())) + "</code></span></li>").join("") + "</ul></div>"
      : '<div class="score"><div class="ring" data-v="100"><span>✓</span></div><div><h3>' + t("st_allok", jobs.length) + "</h3><p>" + t("st_allok_p") + "</p></div></div>";
    animateRing($("#stOut"));
    if (!bad) burstFrom($("#stOut"));
  };
}

/* ---------- playground ---------- */
const PLAY = {
  student:`"""Playground: write any Python here and press Run (Ctrl+Enter)."""
from dataclasses import dataclass


@dataclass
class Student:
    name: str
    grades: list[int]

    @property
    def average(self) -> float:
        return sum(self.grades) / len(self.grades)


students = [Student("Ann", [5, 4, 5]), Student("Bo", [3, 4, 2])]
for s in sorted(students, key=lambda s: s.average, reverse=True):
    print(f"{s.name:<5}{s.average:>5.2f}")
`,
  turtle:`import turtle

t = turtle.Turtle()
t.color("#1f4e79", "#ffd43b")
t.begin_fill()
for _ in range(5):          # a five-pointed star
    t.forward(200)
    t.right(144)
t.end_fill()
t.hideturtle()
turtle.done()
`,
  chart:`import matplotlib.pyplot as plt   # downloaded on first use (a few MB)

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
solved = [12, 25, 31, 48, 60, 77]

plt.plot(months, solved, marker="o", color="#4b8bbe")
plt.title("Exercises solved")
plt.ylabel("total")
plt.grid(alpha=0.3)
plt.show()
`,
  input:`name = input("What is your name? ")
age = int(input("How old are you? "))
print(f"Hi {name}! In 10 years you will be {age + 10}.")
`,
  trace:`def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

nums = [3, 1, 2]
copy = nums          # same list: watch the #number
copy.append(4)
print(factorial(4), nums)
`};
function playground(){
  const cur = store.playEx && PLAY[store.playEx] ? store.playEx : "student";
  $("#main").innerHTML = '<section class="band mhead"><div class="inner"><div class="mgrid"><div><div class="crumb">' + t("free_space") + "</div><h1>" + t("nav_play") + "</h1><p>" + t("play_p") + '</p><label class="exsel">' + t("load_example") + ' <select id="pex">' +
    ["student", "turtle", "chart", "input", "trace"].map(k => '<option value="' + k + '"' + (k === cur ? " selected" : "") + ">" + t("ex_" + k) + "</option>").join("") + '</select></label></div><div aria-hidden="true">' + ill("getting-started", "") + '</div></div></div></section><section class="band"><div class="inner"><div id="pg"></div></div></section>';
  const host = $("#pg");
  const ed = runBox(host, store.play || PLAY[cur], cur === "input" ? "Ada\n30" : "", "playground.py", v => { store.play = v; save(); });
  host.querySelector(".rs").onclick = () => { ed.set(PLAY[$("#pex").value]); delete store.play; save(); };
  $("#pex").onchange = e => { store.playEx = e.target.value; delete store.play; save(); playground(); };
}

/* ---------- header, language, router ---------- */
function applyChrome(){
  document.documentElement.lang = LANG;
  q.placeholder = t("search_ph"); q.setAttribute("aria-label", t("search_label"));
  $("#tExams").textContent = t("nav_exams"); $("#tPlay").textContent = t("nav_play");
  $("#menuBtn").setAttribute("aria-label", t("a_menu"));
  $("#skip").textContent = t("skip");
  const lb = $("#langBtn"); lb.textContent = LANG === "en" ? "FR" : "EN"; lb.setAttribute("aria-label", t("a_lang")); lb.title = t("a_lang");
  $("#side").setAttribute("aria-label", t("a_modules"));
  Runtime.setStatus();
  buildIndex();
}
$("#langBtn").onclick = () => { LANG = LANG === "en" ? "fr" : "en"; store.lang = LANG; save(); applyChrome(); route(true); };
$("#skip").onclick = e => { e.preventDefault(); $("#main").focus(); };
let firstRoute = true;
function route(keepScroll){
  stopTimer(); examState = null;
  const id = location.hash.slice(1) || "home";
  const mi = mods.findIndex(m => m.id === id);
  const x = EXAMS.find(e => e.id === id);
  const pages = {playground, exams:examsHub, selftest:selfTest, progress:progressPage, certificate};
  if (mi >= 0) moduleView(mi);
  else if (pages[id]) pages[id]();
  else if (x) examIntro(x);
  else home();
  renderSide(mi >= 0 || x || pages[id] ? id : "home");
  const main = $("#main"); main.classList.remove("enter"); void main.offsetWidth; main.classList.add("enter");
  const sec = main.querySelector("h1"); document.title = (sec ? sec.textContent + " · " : "") + "PyZero";
  const target = pendingAnchor && document.getElementById(pendingAnchor);
  pendingAnchor = null;
  if (target) { target.classList.add("in"); setTimeout(() => target.scrollIntoView({behavior:smooth()}), 40); }
  else if (keepScroll !== true) { window.scrollTo(0, 0); if (!firstRoute) main.focus({preventScroll:true}); }
  firstRoute = false;
  $("#side").classList.remove("open");
}
window.addEventListener("hashchange", () => route());
window.addEventListener("resize", () => { if (fxRun) { fx.width = innerWidth * devicePixelRatio; fx.height = innerHeight * devicePixelRatio; } });
applyChrome();
route();
Runtime.start();

/* ---------- offline support (only on a real website such as GitHub Pages) ---------- */
if ("serviceWorker" in navigator && location.protocol === "https:" && !/claude\.ai|claudeusercontent/.test(location.hostname)) {
  try {
    const had = !!navigator.serviceWorker.controller;
    navigator.serviceWorker.register("sw.js").then(reg => {
      reg.addEventListener("updatefound", () => { const w = reg.installing; if (w) w.addEventListener("statechange", () => { if (w.state === "activated" && !had) toast(t("offline_ready")); }); });
    }).catch(() => {});
  } catch (e) {}
}
