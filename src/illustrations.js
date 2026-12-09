/* Hand-drawn SVG illustrations. Each module gets its own scene (viewBox 0 0 240 180). */
const C = {b:"#4b8bbe", b2:"#2f6fa5", b3:"#9cc7ea", y:"#ffd43b", y2:"#e0b11f", g:"#9cc7ea", p:"#dfe8f3", o:"#e0b11f", v:"#6fa8d6",
  ink:"#e6edf6", mute:"#93a3bb", card:"#1b2638", card2:"#22304a", deep:"#0e1522", line:"#33425e"};
const MONO = 'font-family="JetBrains Mono,monospace"';
const shadow = (rx = 92) => `<ellipse cx="120" cy="168" rx="${rx}" ry="7" fill="#000" opacity=".35"/>`;
const win = (x, y, w, h) => `<rect x="${x}" y="${y + 4}" width="${w}" height="${h}" rx="12" fill="#000" opacity=".3"/><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="12" fill="${C.card}" stroke="${C.line}"/><path d="M${x} ${y + 12}a12 12 0 0 1 12-12h${w - 24}a12 12 0 0 1 12 12v8h-${w}z" fill="${C.card2}"/><circle cx="${x + 14}" cy="${y + 11}" r="3.5" fill="${C.p}"/><circle cx="${x + 26}" cy="${y + 11}" r="3.5" fill="${C.y}"/><circle cx="${x + 38}" cy="${y + 11}" r="3.5" fill="${C.g}"/>`;
const box = (x, y, w, h, fill, r = 8) => `<rect x="${x}" y="${y + 4}" width="${w}" height="${h}" rx="${r}" fill="#000" opacity=".28"/><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${fill}"/><rect x="${x + 3}" y="${y + 2}" width="${w - 6}" height="3" rx="1.5" fill="#fff" opacity=".22"/>`;
const tx = (x, y, s, fill = C.ink, size = 12, extra = "") => `<text x="${x}" y="${y}" ${MONO} font-size="${size}" fill="${fill}" ${extra}>${s}</text>`;
const tc = (x, y, s, fill = C.ink, size = 12, w = 600) => `<text x="${x}" y="${y}" ${MONO} font-size="${size}" font-weight="${w}" fill="${fill}" text-anchor="middle">${s}</text>`;
const arrow = (x1, y1, x2, y2, col = C.mute) => `<path d="M${x1} ${y1}L${x2} ${y2}" stroke="${col}" stroke-width="2.5" stroke-linecap="round" marker-end="url(#ah)"/>`;
const defs = `<defs><marker id="ah" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="${C.mute}"/></marker></defs>`;

const ILL = {
"getting-started": () => shadow() + win(30, 26, 180, 128) + tx(44, 70, "&gt;&gt;&gt; print(\"hi\")", C.y, 13) + tx(44, 94, "hi", C.g, 13) + tx(44, 118, "&gt;&gt;&gt;", C.y, 13) + `<rect class="blink" x="76" y="106" width="9" height="15" fill="${C.y}"/>`,
"variables-types": () => shadow() + [[22, "age", "25", C.b], [92, "name", "\"Ada\"", C.g], [162, "ok", "True", C.v]].map(([x, n, v, c], i) =>
  `<g class="bob" style="animation-delay:${i * .3}s">${box(x, 70, 58, 62, c)}${tc(x + 29, 108, v, "#0b1018", v.length > 3 ? 11 : 15, 700)}<rect x="${x + 6}" y="34" width="46" height="20" rx="10" fill="${C.card2}" stroke="${C.line}"/>${tc(x + 29, 48, n, C.y, 11)}<path d="M${x + 29} 54v12" stroke="${C.mute}" stroke-width="2"/></g>`).join(""),
"numbers-operators": () => shadow() + [["+", 50, 52, C.b], ["−", 190, 52, C.g], ["×", 50, 128, C.p], ["÷", 190, 128, C.v]].map(([s, x, y, c], i) =>
  `<g class="bob" style="animation-delay:${i * .25}s"><circle cx="${x}" cy="${y + 3}" r="22" fill="#000" opacity=".3"/><circle cx="${x}" cy="${y}" r="22" fill="${c}"/><circle cx="${x - 6}" cy="${y - 8}" r="6" fill="#fff" opacity=".25"/>${tc(x, y + 7, s, "#0b1018", 22, 800)}</g>`).join("") +
  `${box(82, 62, 76, 56, C.y, 14)}${tc(120, 99, "42", "#0b1018", 26, 800)}`,
"strings": () => shadow() + `<path d="M14 92 C 60 60, 180 60, 226 92" stroke="${C.mute}" stroke-width="2" fill="none"/>` + "Python".split("").map((ch, i) => {
  const x = 34 + i * 34.5, y = 92 - Math.sin((i + .5) / 6 * Math.PI) * 22;
  return `<g class="bob" style="animation-delay:${i * .12}s"><circle cx="${x}" cy="${y + 3}" r="15" fill="#000" opacity=".3"/><circle cx="${x}" cy="${y}" r="15" fill="${[C.b, C.y][i % 2]}"/><circle cx="${x - 5}" cy="${y - 6}" r="4" fill="#fff" opacity=".3"/>${tc(x, y + 5, ch, "#0b1018", 14, 800)}${tc(x, y + 38, i, C.mute, 10, 500)}${tc(x, y + 52, i - 6, C.p, 9, 500)}</g>`; }).join(""),
"io-formatting": () => shadow() + box(14, 98, 92, 46, C.card2, 8) + Array.from({length: 12}, (_, i) => `<rect x="${22 + (i % 6) * 13.5}" y="${106 + Math.floor(i / 6) * 15}" width="10" height="10" rx="2.5" fill="${i === 3 ? C.y : C.line}"/>`).join("") +
  `<path class="flow" d="M108 118 C 130 118, 128 76, 148 76" stroke="${C.y}" stroke-width="3" fill="none" stroke-dasharray="6 6"/>` + win(140, 34, 88, 84) + tx(150, 72, "f\"{x:.2f}\"", C.g, 9) + tx(150, 90, "3.14", C.y, 13) + tx(150, 106, "Hi Ada!", C.ink, 9),
"conditions": () => shadow() + defs + `<path d="M120 24 L162 62 L120 100 L78 62Z" fill="#000" opacity=".3" transform="translate(0 4)"/><path d="M120 24 L162 62 L120 100 L78 62Z" fill="${C.y}"/>` + tc(120, 67, "x &gt; 0?", "#0b1018", 12, 800) +
  `<path d="M90 86 Q 60 110 50 128" stroke="${C.g}" stroke-width="3" fill="none"/><path d="M150 86 Q 180 110 190 128" stroke="${C.p}" stroke-width="3" fill="none"/>` + box(14, 128, 72, 28, C.g) + tc(50, 147, "True", "#0b1018", 12, 800) + box(154, 128, 72, 28, C.p) + tc(190, 147, "False", "#0b1018", 12, 800),
"loops": () => shadow() + `<g class="spin" style="transform-origin:120px 88px"><circle cx="120" cy="88" r="56" fill="none" stroke="${C.b}" stroke-width="10" stroke-dasharray="300 52" stroke-linecap="round"/><path d="M168 54 L184 70 L160 74Z" fill="${C.b}"/></g>` +
  [0, 1, 2, 3].map(i => `<circle cx="${120 + 56 * Math.cos(i * Math.PI / 2 + .6)}" cy="${88 + 56 * Math.sin(i * Math.PI / 2 + .6)}" r="7" fill="${C.y}"/>`).join("") + box(92, 70, 56, 36, C.card2, 10) + tc(120, 93, "for", C.y, 15, 800),
"lists-tuples": () => shadow() + [3, 1, 4, 1, 5].map((v, i) => box(20 + i * 36, 66, 32, 40, i % 2 ? C.b2 : C.b, 6) + tc(36 + i * 36, 92, v, "#fff", 15, 700) + tc(36 + i * 36, 124, i, C.mute, 10, 500)).join("") +
  `<g class="slide">${box(200, 66, 32, 40, C.y, 6)}${tc(216, 92, "9", "#0b1018", 15, 800)}</g>` + tx(20, 48, ".append(9)", C.y, 12) + tc(216, 124, "5", C.mute, 10, 500),
"dicts-sets": () => shadow() + defs + [["\"tea\"", "2.5", 34], ["\"cake\"", "4.0", 82], ["\"juice\"", "3.2", 130]].map(([k, v, y], i) =>
  `<g class="bob" style="animation-delay:${i * .2}s"><path d="M26 ${y} h66 l12 10 l-12 10 h-66z" fill="${C.y}"/><circle cx="36" cy="${y + 10}" r="4" fill="${C.card}"/>${tc(66, y + 14, k, "#0b1018", 11, 800)}</g>${arrow(112, y + 10, 140, y + 10)}${box(148, y - 2, 64, 24, C.g, 6)}${tc(180, y + 15, v, "#0b1018", 12, 800)}`).join(""),
"functions": () => shadow() + defs + box(70, 40, 100, 92, C.b, 14) + tc(120, 62, "def f(x)", "#fff", 11, 700) +
  `<g class="spin" style="transform-origin:104px 100px"><circle cx="104" cy="100" r="16" fill="none" stroke="${C.y}" stroke-width="7" stroke-dasharray="7 5"/></g><g class="spin rev" style="transform-origin:138px 102px"><circle cx="138" cy="102" r="11" fill="none" stroke="${C.b3}" stroke-width="6" stroke-dasharray="5 4"/></g>` +
  tc(28, 92, "x", C.y, 16, 800) + arrow(40, 88, 64, 88, C.y) + arrow(176, 88, 200, 88, C.g) + tc(214, 92, "y", C.g, 16, 800),
"comprehensions": () => shadow() + `<path d="M50 40 H190 L136 98 V136 H104 V98Z" fill="#000" opacity=".3" transform="translate(0 4)"/><path d="M50 40 H190 L136 98 V136 H104 V98Z" fill="${C.card2}" stroke="${C.line}"/>` +
  [C.b, C.p, C.y, C.g, C.v, C.y, C.o].map((c, i) => `<circle class="drop" style="animation-delay:${i * .35}s" cx="${70 + i * 17}" cy="28" r="6" fill="${c}"/>`).join("") +
  [0, 1, 2].map(i => `<circle cx="${104 + i * 16}" cy="156" r="6" fill="${C.y}"/>`).join("") + tc(120, 78, "if x", C.y, 11, 700),
"exceptions": () => shadow() + `<g class="bob"><path d="M120 24 L162 98 H78Z" fill="#000" opacity=".3" transform="translate(0 4)"/><path d="M120 24 L162 98 H78Z" fill="${C.o}" stroke="#ffd0b0" stroke-width="2" stroke-linejoin="round"/>${tc(120, 88, "!", "#0b1018", 34, 800)}</g>` +
  `<path d="M40 112 Q120 170 200 112" stroke="${C.g}" stroke-width="4" fill="none"/>` + [0, 1, 2, 3, 4, 5].map(i => `<path d="M${52 + i * 27} ${118 + Math.sin(i / 5 * Math.PI) * 22} L${66 + i * 27} ${108}" stroke="${C.g}" stroke-width="2" opacity=".7"/>`).join("") + tc(120, 160, "except", C.g, 12, 700),
"stdlib": () => shadow() + `<rect x="24" y="138" width="192" height="10" rx="3" fill="${C.card2}"/>` + [["math", C.b, 70], ["json", C.y, 86], ["re", C.p, 60], ["os", C.g, 78], ["csv", C.v, 66], ["time", C.o, 82]].map(([n, c, h], i) =>
  box(30 + i * 31, 138 - h, 27, h, c, 4) + `<text x="${44 + i * 31}" y="${132}" ${MONO} font-size="11" font-weight="800" fill="#0b1018" transform="rotate(-90 ${44 + i * 31} 132)">${n}</text>`).join(""),
"files": () => shadow() + `<path d="M30 58 h56 l12 12 h112 v80 h-180z" fill="#000" opacity=".3" transform="translate(0 4)"/>` +
  `<g class="bob">${box(70, 26, 80, 96, "#e9eef6", 6)}${tc(110, 62, "{ }", C.b2, 18, 800)}${[0, 1, 2].map(i => `<rect x="82" y="${76 + i * 12}" width="${56 - i * 12}" height="5" rx="2.5" fill="#b9c6da"/>`).join("")}</g>` +
  `<path d="M30 58 h56 l12 12 h112 v80 h-180z" fill="${C.y}"/><path d="M30 80 h180 v70 h-180z" fill="${C.y2}"/>` + tc(120, 126, "data.json", "#0b1018", 12, 800),
"oop-basics": () => shadow() + defs + `<rect x="18" y="38" width="80" height="100" rx="8" fill="#1d4f7a"/><path d="M18 38h80v100h-80z" fill="url(#grid)" opacity=".35"/>` +
  `<defs><pattern id="grid" width="10" height="10" patternUnits="userSpaceOnUse"><path d="M10 0H0V10" fill="none" stroke="#9cc7ea" stroke-width=".6"/></pattern></defs>` + tx(26, 58, "class", C.b3, 10) + tx(26, 74, "Car", "#fff", 14, 'font-weight="800"') +
  arrow(104, 88, 128, 56) + arrow(104, 88, 128, 88) + arrow(104, 88, 128, 120) + [C.p, C.y, C.g].map((c, i) => `<g class="pop" style="animation-delay:${i * .2}s">${box(136, 40 + i * 32, 82, 26, c, 6)}${tc(177, 57 + i * 32, ["car1", "car2", "car3"][i], "#0b1018", 11, 800)}</g>`).join(""),
"oop-advanced": () => shadow() + `<path d="M120 56 V76 M64 76 H176 M64 76 V96 M176 76 V96" stroke="${C.mute}" stroke-width="3" fill="none"/>` + box(80, 26, 80, 30, C.y, 8) + tc(120, 46, "Animal", "#0b1018", 12, 800) +
  box(26, 96, 76, 30, C.b, 8) + tc(64, 116, "Dog", "#fff", 12, 800) + box(138, 96, 76, 30, C.p, 8) + tc(176, 116, "Cat", "#0b1018", 12, 800) + tx(26, 150, "super()", C.mute, 10) + tx(150, 150, "speak()", C.mute, 10),
"iterators-generators": () => shadow() + `<rect x="18" y="104" width="204" height="22" rx="11" fill="${C.card2}" stroke="${C.line}"/>` + [0, 1, 2, 3, 4, 5].map(i => `<circle cx="${30 + i * 36}" cy="115" r="7" fill="${C.line}"/>`).join("") +
  `<clipPath id="beltclip"><rect x="18" y="60" width="204" height="50"/></clipPath><g clip-path="url(#beltclip)"><g class="belt">${[-1, 0, 1, 2, 3, 4].map(i => box(28 + i * 48, 74, 28, 28, [C.v, C.b, C.y, C.g, C.p, C.v][i + 1], 6)).join("")}</g></g>` + box(84, 24, 72, 30, C.card2, 8) + tc(120, 44, "yield", C.y, 13, 800),
"decorators-closures": () => shadow() + box(56, 62, 128, 86, C.p, 10) + `<rect x="112" y="62" width="16" height="86" fill="${C.y}"/><rect x="56" y="96" width="128" height="14" fill="${C.y}"/>` +
  `<g class="bob"><path d="M120 62 C 96 30, 76 44, 104 62 Z M120 62 C 144 30, 164 44, 136 62Z" fill="${C.y}" stroke="${C.y2}" stroke-width="2"/></g>` + `<rect x="150" y="30" width="56" height="26" rx="13" fill="${C.card2}" stroke="${C.line}"/>` + tc(178, 48, "@wrap", C.g, 11, 800),
"modern-python": () => shadow() + [["int", C.b, 26, 40], ["str | None", C.g, 96, 34], ["Enum", C.y, 40, 96], [":=", C.p, 128, 92], ["Protocol", C.v, 70, 134]].map(([s, c, x, y], i) =>
  `<g class="bob" style="animation-delay:${i * .25}s">${box(x, y, s.length * 9 + 22, 28, c, 14)}${tx(x + 11, y + 18, s, "#0b1018", 12, 'font-weight="800"')}</g>`).join(""),
"professional": () => shadow() + box(52, 24, 136, 136, "#e9eef6", 10) + `<rect x="94" y="16" width="52" height="16" rx="5" fill="${C.mute}"/>` +
  [0, 1, 2].map(i => `<g class="pop" style="animation-delay:${i * .3}s"><circle cx="76" cy="${58 + i * 32}" r="10" fill="${C.g}"/><path d="M71 ${58 + i * 32} l4 4 l7 -8" stroke="#fff" stroke-width="2.5" fill="none" stroke-linecap="round"/></g><rect x="94" y="${54 + i * 32}" width="${70 - i * 10}" height="8" rx="4" fill="#b9c6da"/>`).join("") +
  `<g transform="translate(176 128)"><ellipse rx="14" ry="10" fill="${C.p}"/><path d="M-10 -10 L-16 -16 M10 -10 L16 -16 M-14 0 H-22 M14 0 H22" stroke="${C.p}" stroke-width="2.5"/><path d="M-18 -16 L18 16" stroke="${C.bad || "#ff6b6b"}" stroke-width="4"/></g>`,
"algorithms": () => shadow() + [22, 38, 54, 70, 86, 102].map((h, i) => `<rect class="grow" style="animation-delay:${i * .12}s;transform-origin:${30 + i * 22}px 150px" x="${20 + i * 22}" y="${150 - h}" width="16" height="${h}" rx="3" fill="${[C.b, C.b, C.y, C.y, C.g, C.g][i]}"/>`).join("") +
  `<path d="M168 52 L206 40 L214 92 L176 104 Z" stroke="${C.mute}" stroke-width="2" fill="none"/><path d="M168 52 L214 92" stroke="${C.y}" stroke-width="3"/>` + [[168, 52], [206, 40], [214, 92], [176, 104]].map(([x, y], i) => `<circle cx="${x}" cy="${y}" r="8" fill="${i % 2 ? C.b : C.y}"/>`).join(""),
"capstone": () => shadow(60) + `<g class="rocket"><path d="M120 18 C 146 40, 150 84, 140 116 H100 C 90 84, 94 40, 120 18Z" fill="#e9eef6"/><path d="M120 18 C 133 30, 138 44, 140 56 H100 C 102 44, 107 30, 120 18Z" fill="${C.p}"/>` +
  `<circle cx="120" cy="76" r="12" fill="${C.b}" stroke="#fff" stroke-width="3"/><path d="M100 96 L80 124 L102 116Z M140 96 L160 124 L138 116Z" fill="${C.y}"/><path class="flame" d="M106 118 Q120 158 134 118Z" fill="${C.o}"/></g>` +
  [[40, 40], [200, 30], [190, 120], [36, 118], [70, 80]].map(([x, y], i) => `<circle class="twinkle" style="animation-delay:${i * .4}s" cx="${x}" cy="${y}" r="2.5" fill="${C.y}"/>`).join(""),
"build-calculator": () => shadow(70) + box(70, 18, 100, 140, C.card2, 14) + `<rect x="80" y="30" width="80" height="30" rx="6" fill="${C.deep}"/>` + tx(150, 52, "42", C.y, 16, 'text-anchor="end" font-weight="800"') +
  [["7", "8", "+"], ["4", "5", "−"], ["1", "2", "×"], ["0", "=", "÷"]].map((row, r) => row.map((k, c) => `<g class="pop" style="animation-delay:${(r * 3 + c) * .05}s"><rect x="${80 + c * 28}" y="${70 + r * 21}" width="24" height="17" rx="4" fill="${c === 2 ? C.y : k === "=" ? C.b : C.line}"/>${tc(92 + c * 28, 82 + r * 21, k, c === 2 ? "#0b1018" : C.ink, 10, 800)}</g>`).join("")).join(""),
"build-text-toolkit": () => shadow(80) + box(40, 24, 110, 136, "#e9eef6", 8) + [0, 1, 2, 3, 4, 5, 6].map(i => `<rect x="54" y="${42 + i * 15}" width="${[80, 64, 76, 50, 72, 60, 40][i]}" height="6" rx="3" fill="${i === 2 ? C.y : "#b9c6da"}"/>`).join("") +
  `<g class="bob"><circle cx="160" cy="96" r="30" fill="${C.b}" opacity=".25" stroke="${C.b}" stroke-width="7"/><path d="M181 118 L206 143" stroke="${C.b}" stroke-width="11" stroke-linecap="round"/>${tc(160, 101, "Aa", C.ink, 15, 800)}</g>`,
"build-bank": () => shadow(86) + `<path d="M40 64 L120 26 L200 64Z" fill="${C.y}"/><rect x="40" y="64" width="160" height="10" fill="${C.y2}"/>` + [0, 1, 2, 3].map(i => `<rect x="${54 + i * 38}" y="80" width="18" height="58" rx="3" fill="${C.p}"/>`).join("") +
  `<rect x="34" y="138" width="172" height="14" rx="3" fill="${C.y2}"/>` + tc(120, 56, "€", "#0b1018", 18, 800) +
  `<g class="bob"><circle cx="198" cy="40" r="16" fill="${C.y}" stroke="${C.y2}" stroke-width="3"/>${tc(198, 45, "€", "#0b1018", 13, 800)}</g>`,
"modules-imports": () => shadow() + defs + [["main.py", 20, 30, C.y], ["mathlib.py", 140, 22, C.b], ["shapes/", 140, 102, C.g]].map(([n, x, y, c], i) =>
  `<g class="bob" style="animation-delay:${i * .3}s">${box(x, y, 82, 58, C.card2, 8)}<rect x="${x}" y="${y}" width="82" height="14" rx="7" fill="${c}"/>${tc(x + 41, y + 11, n, "#0b1018", 9, 800)}${[0, 1, 2].map(k => `<rect x="${x + 10}" y="${y + 24 + k * 10}" width="${60 - k * 14}" height="5" rx="2.5" fill="${C.line}"/>`).join("")}</g>`).join("") +
  arrow(104, 56, 134, 50, C.y) + arrow(104, 70, 134, 120, C.y) + tx(26, 116, "import", C.y, 13, 'font-weight="800"'),
"build-gradebook": () => shadow(86) + `<path d="M26 54 h60 l12 12 h116 v86 h-188z" fill="${C.b2}"/>` +
  [["models", 0], ["stats", 1], ["report", 2]].map(([n, i]) => `<g class="pop" style="animation-delay:${i * .2}s">${box(46 + i * 52, 34 + i * 6, 46, 58, "#e9eef6", 6)}${tc(69 + i * 52, 52 + i * 6, n, C.b2, 8, 800)}${[0, 1].map(k => `<rect x="${54 + i * 52}" y="${60 + i * 6 + k * 10}" width="30" height="4" rx="2" fill="#b9c6da"/>`).join("")}</g>`).join("") +
  `<path d="M26 92 h188 v60 h-188z" fill="${C.b}"/>` + tc(120, 128, "gradebook/", "#fff", 13, 800) +
  `<g class="bob"><rect x="168" y="20" width="44" height="26" rx="13" fill="${C.y}"/>${tc(190, 37, "A+", "#0b1018", 12, 800)}</g>`
};

const ILL_EXAM = () => shadow(80) + box(64, 20, 112, 140, "#e9eef6", 10) + `<rect x="98" y="12" width="44" height="16" rx="5" fill="${C.mute}"/>` +
  tc(120, 82, "A+", C.b2, 34, 800) + [0, 1].map(i => `<rect x="84" y="${102 + i * 14}" width="${72 - i * 20}" height="7" rx="3.5" fill="#b9c6da"/>`).join("") +
  `<g class="bob"><path d="M150 132 l28 -10 l10 28 l-14 -4 l-8 12z" fill="${C.y}"/><circle cx="170" cy="120" r="16" fill="${C.y}" stroke="${C.y2}" stroke-width="3"/>${tc(170, 125, "★", "#0b1018", 14, 800)}</g>`;
const ILL_PASS = () => shadow(70) + `<g class="bob"><path d="M84 32 H156 V62 C156 92 136 108 120 108 C104 108 84 92 84 62Z" fill="${C.y}"/><path d="M84 42 H64 C64 70 80 78 90 78 M156 42 H176 C176 70 160 78 150 78" stroke="${C.y}" stroke-width="7" fill="none"/>` +
  `<rect x="110" y="106" width="20" height="22" fill="${C.y2}"/>${box(88, 128, 64, 22, C.y2, 5)}<path d="M100 44 V70" stroke="#fff" stroke-width="5" opacity=".35" stroke-linecap="round"/></g>` +
  [[40, 40], [200, 46], [52, 120], [192, 112]].map(([x, y], i) => `<path class="twinkle" style="animation-delay:${i * .3}s" d="M${x} ${y - 8} L${x + 2.5} ${y - 2.5} L${x + 8} ${y} L${x + 2.5} ${y + 2.5} L${x} ${y + 8} L${x - 2.5} ${y + 2.5} L${x - 8} ${y} L${x - 2.5} ${y - 2.5}Z" fill="${C.g}"/>`).join("");
const ILL_RETRY = () => shadow(60) + `<path d="M84 150 H156 L148 118 H92Z" fill="${C.o}"/><rect x="86" y="112" width="68" height="10" rx="3" fill="#ffb98a"/>` +
  `<g class="grow" style="transform-origin:120px 112px"><path d="M120 112 V60" stroke="${C.g}" stroke-width="5"/><path d="M120 80 C 96 80 88 62 92 52 C 108 52 120 62 120 80Z M120 70 C 144 70 152 52 148 42 C 132 42 120 52 120 70Z" fill="${C.g}"/></g>` + tc(120, 30, "keep going", C.mute, 11, 600);

/* Hero: an editor window whose code types itself, riding on the course route. */
const HERO = () => {
  const lines = [[["def", C.p], [" learn", C.b3], ["(you):", C.ink]], [["    for", C.p], [" topic", C.ink], [" in", C.p], [" course:", C.ink]], [["        practice", C.y], ["(topic)", C.ink]],
    [["        check", C.g], ["(topic)", C.ink]], [["    return", C.p], [" \"pro\"", C.g]]];
  let code = "";
  lines.forEach((parts, i) => { let x = 74; parts.forEach(([s, c]) => { code += `<text class="type" style="animation-delay:${.4 + i * .45}s" x="${x}" y="${150 + i * 30}" ${MONO} font-size="17" fill="${c}" xml:space="preserve">${s}</text>`; x += s.length * 10.2; }); });
  return `<svg viewBox="0 0 520 420" role="img" aria-label="A code editor writing a learning loop, on top of the course route map">` +
  `<path class="route" d="M10 390 C 120 330, 90 250, 200 250 S 330 340, 420 300 S 500 160, 510 120" stroke="${C.b}" stroke-width="14" fill="none" stroke-linecap="round" opacity=".55"/>` +
  `<path class="route2" d="M10 390 C 120 330, 90 250, 200 250 S 330 340, 420 300 S 500 160, 510 120" stroke="${C.y}" stroke-width="4" fill="none" stroke-dasharray="2 18" stroke-linecap="round"/>` +
  `<rect x="40" y="76" width="420" height="250" rx="18" fill="#000" opacity=".35" transform="translate(8 12)"/><rect x="40" y="76" width="420" height="250" rx="18" fill="${C.card}" stroke="${C.line}" stroke-width="1.5"/>` +
  `<path d="M40 94a18 18 0 0 1 18-18h384a18 18 0 0 1 18 18v14h-420z" fill="${C.card2}"/><circle cx="62" cy="93" r="6" fill="${C.p}"/><circle cx="82" cy="93" r="6" fill="${C.y}"/><circle cx="102" cy="93" r="6" fill="${C.g}"/>` +
  `<text x="250" y="98" ${MONO} font-size="13" fill="${C.mute}" text-anchor="middle">journey.py</text>` +
  [0, 1, 2, 3, 4].map(i => `<text x="56" y="${150 + i * 30}" ${MONO} font-size="13" fill="#4d5d78">${i + 1}</text>`).join("") + code +
  `<rect class="blink" x="250" y="${150 + 4 * 30 - 15}" width="10" height="19" fill="${C.y}"/>` +
  `<g class="bob"><rect x="378" y="36" width="104" height="40" rx="20" fill="${C.g}"/><text x="430" y="62" ${MONO} font-size="15" font-weight="800" fill="#0b1018" text-anchor="middle">✓ passed</text></g>` +
  `<g class="bob" style="animation-delay:.6s"><rect x="12" y="300" width="92" height="40" rx="20" fill="${C.y}"/><text x="58" y="326" ${MONO} font-size="17" font-weight="800" fill="#0b1018" text-anchor="middle">&gt;&gt;&gt;</text></g>` +
  `<g class="bob" style="animation-delay:1.1s"><rect x="406" y="318" width="82" height="40" rx="20" fill="${C.p}"/><text x="447" y="344" ${MONO} font-size="17" font-weight="800" fill="#0b1018" text-anchor="middle">{ }</text></g>` +
  `<g class="bob" style="animation-delay:1.6s"><circle cx="28" cy="120" r="22" fill="${C.b}"/><text x="28" y="127" ${MONO} font-size="20" font-weight="800" fill="#fff" text-anchor="middle">@</text></g></svg>`;
};
let ILLN = 0;
/* Each drawing gets its own id suffix so several illustrations on one page never share an id. */
const ill = (id, label) => { const n = ++ILLN;
  const body = (ILL[id] || ILL["getting-started"])().replace(/id="([\w-]+)"/g, `id="$1-${n}"`).replace(/url\(#([\w-]+)\)/g, `url(#$1-${n})`);
  return label ? `<svg viewBox="0 0 240 180" role="img" aria-label="${label}">${body}</svg>` : `<svg viewBox="0 0 240 180" aria-hidden="true" focusable="false">${body}</svg>`; };
