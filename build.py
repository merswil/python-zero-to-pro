"""Builds the PyZero website into dist/.

    python build.py            verify all course content, then build dist/
    python build.py --fast     build without running the verification

Steps: load content/ -> turn the lesson markup into HTML -> run every example, model solution, starter
and exam question in Python (src/verify.py) -> write dist/index.html plus worker.js, sw.js, manifest and images."""
import ast, glob, hashlib, html, importlib.util, json, os, re, shutil, subprocess, sys, tempfile, urllib.parse

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC, CONTENT, STATIC, DIST = (os.path.join(ROOT, d) for d in ("src", "content", "static", "dist"))
SITE = os.environ.get("PYZERO_SITE", "https://merswil.github.io/python-zero-to-pro/")
PYODIDE = "https://cdn.jsdelivr.net/pyodide/v0.27.2/full/"
PAYLOAD = "#PYZERO-FILES\n"   # must match src/harness.py and src/app.js


def pack(value, entry="main.py"):
    """A multi-file program (dict of filename -> code) travels as one string: PAYLOAD + JSON."""
    if isinstance(value, dict):
        return PAYLOAD + json.dumps({"files": value, "entry": entry if entry in value else sorted(value)[0]}, ensure_ascii=False)
    return value


def plain(code):
    """All source text of a program (multi-file programs joined), for analysis."""
    if code.startswith(PAYLOAD):
        return "\n".join(json.loads(code[len(PAYLOAD):])["files"].values())
    return code


CALLOUTS = {"tip": "Tip", "warn": "Watch out", "pro": "Professional standard", "def": "Definition", "note": "Note"}


# ------------------------------------------------------------------ lesson markup -> HTML
def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*([^*\n]+?)\*(?![\w*])", r"<em>\1</em>", t)
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2" target="_blank" rel="noopener">\1</a>', t)
    return t


def md(text, codes):
    out, para = [], []
    lines = text.strip("\n").split("\n")
    i = 0

    def flush():
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            para.clear()

    while i < len(lines):
        s = lines[i].strip()
        if s.startswith("```"):
            flush()
            kind = s[3:].strip() or "text"
            body = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                body.append(lines[i])
                i += 1
            i += 1
            code = "\n".join(body)
            if kind.startswith("run") or kind.startswith("files"):
                stdin = kind.split(":", 1)[1].replace("|", "\n") if ":" in kind else ""
                if kind.startswith("files"):
                    files, name = {}, None
                    for ln in body:
                        mm = re.match(r"# --- (\S+) ---\s*$", ln)
                        if mm:
                            name = mm.group(1); files[name] = []
                        elif name:
                            files[name].append(ln)
                    code = pack({k: "\n".join(v).strip("\n") + "\n" for k, v in files.items()})
                codes.append({"c": code, "in": stdin})
                out.append('<div class="runbox" data-i="%d"></div>' % (len(codes) - 1))
            else:
                out.append('<pre class="static %s"><code>%s</code></pre>' % ("py" if kind == "py" else "plain", html.escape(code)))
            continue
        if not s:
            flush(); i += 1; continue
        if s.startswith("### "):
            flush(); out.append("<h4>" + inline(s[4:]) + "</h4>"); i += 1; continue
        m = re.match(r"> (\w+): (.*)", s)
        if m and m.group(1) in CALLOUTS:
            flush()
            out.append('<div class="call %s"><b>%s</b><div>%s</div></div>' % (m.group(1), CALLOUTS[m.group(1)], inline(m.group(2))))
            i += 1; continue
        if s.startswith("|"):
            flush()
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]); i += 1
            head = "<tr>" + "".join('<th scope="col">%s</th>' % inline(c) for c in rows[0]) + "</tr>"
            body = "".join("<tr>" + "".join("<td>%s</td>" % inline(c) for c in r) + "</tr>" for r in rows[1:])
            out.append('<div class="tbl"><table><thead>%s</thead><tbody>%s</tbody></table></div>' % (head, body))
            continue
        if re.match(r"(- |\d+\. )", s):
            flush()
            tag = "ol" if s[0].isdigit() else "ul"
            items = []
            while i < len(lines) and re.match(r"(- |\d+\. )", lines[i].strip()):
                items.append(re.sub(r"^(- |\d+\. )", "", lines[i].strip())); i += 1
            out.append("<%s>%s</%s>" % (tag, "".join("<li>%s</li>" % inline(x) for x in items), tag))
            continue
        para.append(s); i += 1
    flush()
    return "\n".join(out)


# ------------------------------------------------------------------ hint level 2: "ingredients" of a solution
BUILTINS = {"len", "sum", "min", "max", "sorted", "range", "enumerate", "zip", "isinstance", "int", "float", "str", "list",
            "dict", "set", "tuple", "abs", "round", "any", "all", "map", "filter", "reversed", "iter", "next", "print", "open", "super", "divmod", "ord", "chr", "repr", "vars", "hash"}


def ingredients(solution, starter):
    solution, starter = plain(solution), plain(starter)
    try:
        tree = ast.parse(solution)
    except SyntaxError:
        return []
    feats = []

    def add(x):
        if x not in feats:
            feats.append(x)

    for n in ast.walk(tree):
        if isinstance(n, (ast.Import, ast.ImportFrom)) and ("import" not in starter):
            add("import " + (n.module if isinstance(n, ast.ImportFrom) else n.names[0].name))
    for n in ast.walk(tree):
        kind = type(n)
        if kind is ast.ClassDef and "class " not in starter:
            add("class")
        elif kind in (ast.FunctionDef,) and n.decorator_list:
            for d in n.decorator_list:
                name = ast.unparse(d).split("(")[0]
                add("@" + name)
        elif kind is ast.For:
            add("for … in …")
        elif kind is ast.While:
            add("while")
        elif kind is ast.If:
            add("if")
        elif kind in (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp):
            add({ast.ListComp: "[… for … in …]", ast.SetComp: "{… for … in …}", ast.DictComp: "{k: v for …}", ast.GeneratorExp: "(… for … in …)"}[kind])
        elif kind is ast.Try:
            add("try / except")
        elif kind is ast.Raise:
            add("raise")
        elif kind is ast.With:
            add("with")
        elif kind in (ast.Yield, ast.YieldFrom):
            add("yield from" if kind is ast.YieldFrom else "yield")
        elif kind is ast.Lambda:
            add("lambda")
        elif kind is ast.Match:
            add("match / case")
        elif kind is ast.Nonlocal:
            add("nonlocal")
        elif kind is ast.JoinedStr:
            add('f"…"')
        elif kind is ast.IfExp:
            add("… if … else …")
        elif kind is ast.Slice:
            add("[a:b] slicing")
        elif kind is ast.Subscript and not isinstance(n.slice, ast.Slice):
            add("[i] indexing")
        elif kind is ast.Compare and any(isinstance(o, (ast.In, ast.NotIn)) for o in n.ops):
            add("in")
        elif kind is ast.BoolOp:
            add("and / or")
        elif kind is ast.BinOp and type(n.op) in (ast.Mod, ast.FloorDiv, ast.Pow):
            add({ast.Mod: "%", ast.FloorDiv: "//", ast.Pow: "**"}[type(n.op)])
        elif kind is ast.Call:
            f = n.func
            if isinstance(f, ast.Name) and f.id in BUILTINS:
                add(f.id + "()")
            elif isinstance(f, ast.Attribute):
                base = ast.unparse(f.value)
                if f.attr.startswith("__"):
                    continue
                add((base + "." if base in ("math", "json", "csv", "random", "itertools", "heapq", "bisect", "re", "datetime", "functools", "logging", "secrets", "string", "unittest", "argparse") else ".") + f.attr + "()")
    if not feats and any(isinstance(n, ast.Return) for n in ast.walk(tree)):
        feats.append("return")
    return feats[:9]


# ------------------------------------------------------------------ load content
def load_py(path):
    spec = importlib.util.spec_from_file_location(os.path.basename(path)[:-3], path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def load():
    mods = []
    for f in sorted(glob.glob(os.path.join(CONTENT, "m*.py"))):
        mods.extend(load_py(f).MODULES)
    byid = {m["id"]: m for m in mods}
    for f in sorted(glob.glob(os.path.join(CONTENT, "x*.py"))):
        for mid, exs in load_py(f).EXTRA.items():
            byid[mid]["exercises"].extend(exs)
    return mods


def main():
    fast = "--fast" in sys.argv
    mods = load()
    codes, data, ids = [], [], set()
    for m in mods:
        assert m["id"] not in ids, "duplicate module id " + m["id"]
        ids.add(m["id"])
        lessons = []
        for L in m["lessons"]:
            start = len(codes)
            body = md(L["body"], codes)
            lessons.append({"t": L["title"], "h": body, "codes": list(range(start, len(codes)))})
        exs = []
        for e in m["exercises"]:
            entry = e.get("entry", "main.py")
            s_, a_ = pack(e["starter"], entry), pack(e["solution"], entry)
            x = {"t": e["title"], "lv": e["level"], "q": md(e["task"], []), "s": s_, "x": e["tests"], "a": a_,
                 "hint": e.get("hint", ""), "in": e.get("stdin", ""), "ing": ingredients(a_, s_)}
            for k in ("stub", "step"):
                if e.get(k) is not None:
                    x[k] = e[k]
            exs.append(x)
        data.append({"id": m["id"], "t": m["title"], "lv": m["level"], "b": m["blurb"], "L": lessons, "E": exs})
    qz = load_py(os.path.join(CONTENT, "quiz.py"))
    for m in data:
        qs = qz.QUIZ.get(m["id"])
        assert qs and len(qs) >= 5, "missing quiz for " + m["id"]
        for q in qs:
            assert 0 <= q["a"] < len(q["o"]) and len(set(q["o"])) == len(q["o"]), q
        m["Q"] = [{"q": md(q["q"], []), "c": q["code"], "o": q["o"], "a": q["a"], "w": q["why"], "out": q["out"]} for q in qs]
    exam = {lv: [{"t": e["title"], "lv": e["level"], "q": md(e["task"], []), "s": pack(e["starter"], e.get("entry", "main.py")), "x": e["tests"], "a": pack(e["solution"], e.get("entry", "main.py"))}
                 for e in tasks] for lv, tasks in qz.EXAM_TASKS.items()}
    items = {"mods": data, "codes": codes, "exam": exam}
    n_ex = sum(len(m["E"]) for m in data)
    print("modules=%d lessons=%d exercises=%d examples=%d quiz=%d examtasks=%d" % (
        len(data), sum(len(m["L"]) for m in data), n_ex, len(codes), sum(len(m["Q"]) for m in data), sum(len(v) for v in exam.values())))

    rc = 0
    if not fast:
        tmp = os.path.join(tempfile.mkdtemp(), "items.json")
        json.dump(items, open(tmp, "w"))
        py = os.environ.get("PYZERO_PYTHON") or ("/usr/bin/python3.12" if os.path.exists("/usr/bin/python3.12") else sys.executable)
        rc = subprocess.run([py, "-I", os.path.join(SRC, "verify.py"), tmp, os.path.join(SRC, "harness.py")]).returncode
        if rc:
            print("Verification failed: dist/ was NOT updated.")
            sys.exit(1)

    read = lambda name: open(os.path.join(SRC, name), encoding="utf-8").read()
    harness_src = read("harness.py")
    worker_src = "self.HARNESS_SRC = " + json.dumps(harness_src) + ";\n" + read("worker.js").replace("__PYODIDE__", PYODIDE)
    favicon = open(os.path.join(STATIC, "favicon.svg"), encoding="utf-8").read()
    safe = lambda s: s.replace("</", "<\\/")
    page = read("template.html")
    page = page.replace("/*__ILL__*/", read("illustrations.js")).replace("/*__I18N__*/", read("i18n.js")).replace("/*__APP__*/", read("app.js"))
    page = page.replace("/*__DATA__*/null", safe(json.dumps(items, ensure_ascii=False)))
    page = page.replace("__HARNESS__", safe(json.dumps(harness_src))).replace("__WORKER__", safe(json.dumps(worker_src)))
    page = page.replace("__FAVICON__", "data:image/svg+xml," + urllib.parse.quote(favicon))
    page = page.replace("__SITE__", SITE).replace("__NMOD__", str(len(data))).replace("__NEX__", str(n_ex))

    if os.path.exists(DIST):
        shutil.rmtree(DIST)
    os.makedirs(DIST)
    write = lambda name, text: open(os.path.join(DIST, name), "w", encoding="utf-8").write(text)
    write("index.html", page)
    write("worker.js", worker_src)
    write("sw.js", read("sw.js").replace("__VERSION__", hashlib.sha256((page + worker_src).encode()).hexdigest()[:12]))
    write("manifest.webmanifest", read("manifest.webmanifest"))
    write(".nojekyll", "")
    for f in os.listdir(STATIC):
        shutil.copy(os.path.join(STATIC, f), os.path.join(DIST, f))
    print("Built dist/ (%d KB index.html)" % (len(page.encode()) // 1024))


if __name__ == "__main__":
    main()
