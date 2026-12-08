"""PyZero runtime harness. Runs inside Pyodide (browser) and inside CPython for the build checks.
Entry points called from JavaScript: run_program, grade, trace_program."""
import ast, base64, io, json, math, os, re, sys, traceback, types, warnings

os.environ.setdefault("MPLBACKEND", "Agg")          # draw charts to images, never to a window
warnings.filterwarnings("ignore", message=".*non-interactive.*")
warnings.filterwarnings("ignore", message=".*FigureCanvasAgg.*")

_FILE = "<your code>"
_MAX_OUT = 200_000      # characters of output kept, so a huge print loop cannot freeze the page
_MAX_STEPS = 400        # steps recorded by the visualiser


class _Capped(io.StringIO):
    def write(self, s):
        if self.tell() < _MAX_OUT:
            return super().write(s)
        return len(s)


def _fmt_error(e):
    if isinstance(e, SyntaxError):
        lines = traceback.format_exception_only(type(e), e)
        return "".join(lines).replace('File "<your code>", ', "")
    frames = [f for f in traceback.extract_tb(e.__traceback__) if f.filename == _FILE]
    out = "Traceback (most recent call last):\n"
    for f in frames:
        out += "  line %d, in %s\n" % (f.lineno, f.name)
        if f.line:
            out += "    " + f.line.strip() + "\n"
    out += "".join(traceback.format_exception_only(type(e), e))
    return out


# ---------------------------------------------------------------- turtle (drawn as SVG)
def _rgb(c):
    if isinstance(c, (tuple, list)) and len(c) == 3:
        k = 255 if all(isinstance(v, (int, float)) and v <= 1 for v in c) else 1
        return "#%02x%02x%02x" % tuple(int(max(0, min(255, v * k))) for v in c)
    c = str(c)
    return c if re.fullmatch(r"[#A-Za-z0-9(),. %]{1,40}", c) else "#1f4e79"


def _make_turtle_module():
    m = types.ModuleType("turtle")
    st = {"lines": [], "fills": [], "dots": [], "texts": [], "turtles": [], "bg": "#ffffff"}

    class Turtle:
        def __init__(self, *a, **k):
            self.x = self.y = 0.0
            self.h = 0.0
            self.down = True
            self.pen = "#1f4e79"
            self.fillc = "#ffd43b"
            self.w = 2
            self.vis = True
            self.poly = None
            st["turtles"].append(self)

        def _move(self, nx, ny):
            if self.down:
                st["lines"].append((self.x, self.y, nx, ny, self.pen, self.w))
            if self.poly is not None:
                self.poly.append((nx, ny))
            self.x, self.y = nx, ny

        def forward(self, d):
            r = math.radians(self.h)
            self._move(self.x + d * math.cos(r), self.y + d * math.sin(r))
        fd = forward

        def backward(self, d): self.forward(-d)
        bk = back = backward

        def left(self, a): self.h = (self.h + a) % 360
        lt = left

        def right(self, a): self.h = (self.h - a) % 360
        rt = right

        def goto(self, x, y=None):
            if y is None:
                x, y = x
            self._move(float(x), float(y))
        setpos = setposition = goto

        def setx(self, x): self.goto(x, self.y)
        def sety(self, y): self.goto(self.x, y)
        def setheading(self, a): self.h = a % 360
        seth = setheading
        def home(self): self.goto(0, 0); self.h = 0.0
        def penup(self): self.down = False
        pu = up = penup
        def pendown(self): self.down = True
        pd = down = pendown
        def isdown(self): return self.down
        def pensize(self, w=None):
            if w is None:
                return self.w
            self.w = w
        width = pensize

        def color(self, *a):
            if len(a) == 1:
                self.pen = self.fillc = _rgb(a[0])
            elif len(a) == 2:
                self.pen, self.fillc = _rgb(a[0]), _rgb(a[1])
            elif len(a) == 3:
                self.pen = self.fillc = _rgb(a)
            return self.pen, self.fillc

        def pencolor(self, *a):
            if a:
                self.pen = _rgb(a[0] if len(a) == 1 else a)
            return self.pen

        def fillcolor(self, *a):
            if a:
                self.fillc = _rgb(a[0] if len(a) == 1 else a)
            return self.fillc

        def begin_fill(self): self.poly = [(self.x, self.y)]

        def end_fill(self):
            if self.poly and len(self.poly) > 2:
                st["fills"].append((list(self.poly), self.fillc))
            self.poly = None

        def circle(self, radius, extent=360, steps=None):
            n = steps or max(12, int(abs(extent) / 6))
            step = extent / n
            length = 2 * math.pi * abs(radius) * abs(extent) / 360 / n
            sgn = 1 if radius >= 0 else -1
            for _ in range(n):
                self.left(sgn * step / 2)
                self.forward(length)
                self.left(sgn * step / 2)

        def dot(self, size=None, *color):
            st["dots"].append((self.x, self.y, size or max(self.w + 4, 2 * self.w), _rgb(color[0] if len(color) == 1 else color) if color else self.pen))

        def write(self, text, move=False, align="left", font=None):
            st["texts"].append((self.x, self.y, str(text), self.pen, align))

        def position(self): return (round(self.x, 6), round(self.y, 6))
        pos = position
        def xcor(self): return self.x
        def ycor(self): return self.y
        def heading(self): return self.h
        def distance(self, x, y=None):
            if y is None:
                x, y = x
            return math.hypot(x - self.x, y - self.y)
        def hideturtle(self): self.vis = False
        ht = hideturtle
        def showturtle(self): self.vis = True
        st_ = showturtle
        def speed(self, *a): return 0
        def shape(self, *a): return "classic"
        def clear(self): pass
        def reset(self): self.__init__()

    class Screen:
        def bgcolor(self, *a):
            if a:
                st["bg"] = _rgb(a[0] if len(a) == 1 else a)
            return st["bg"]
        def __getattr__(self, name):
            return lambda *a, **k: None

    default = []

    def _t():
        if not default:
            default.append(Turtle())
        return default[0]

    m.Turtle = m.RawTurtle = m.Pen = Turtle
    m.Screen = Screen
    names = ["forward", "fd", "backward", "bk", "back", "left", "lt", "right", "rt", "goto", "setpos", "setposition",
             "setx", "sety", "setheading", "seth", "home", "penup", "pu", "up", "pendown", "pd", "down", "pensize", "width",
             "color", "pencolor", "fillcolor", "begin_fill", "end_fill", "circle", "dot", "write", "position", "pos",
             "xcor", "ycor", "heading", "distance", "hideturtle", "ht", "showturtle", "speed", "shape", "isdown"]
    for n in names:
        setattr(m, n, (lambda name: lambda *a, **k: getattr(_t(), name)(*a, **k))(n))
    m.st = lambda: _t().showturtle()
    m.bgcolor = lambda *a: Screen().bgcolor(*a)
    for n in ("done", "mainloop", "exitonclick", "bye", "tracer", "update", "setup", "title", "delay", "colormode", "clearscreen", "resetscreen"):
        setattr(m, n, lambda *a, **k: None)
    m._state = st
    return m


def _turtle_svg(m):
    st = m._state
    if not (st["lines"] or st["fills"] or st["dots"] or st["texts"]):
        return None
    pts = [(0.0, 0.0)]
    for x1, y1, x2, y2, *_ in st["lines"]:
        pts += [(x1, y1), (x2, y2)]
    for poly, _ in st["fills"]:
        pts += poly
    pts += [(x, y) for x, y, *_ in st["dots"]] + [(x, y) for x, y, *_ in st["texts"]]
    minx, maxx = min(p[0] for p in pts) - 20, max(p[0] for p in pts) + 20
    miny, maxy = min(p[1] for p in pts) - 20, max(p[1] for p in pts) + 20
    w, h = max(maxx - minx, 60), max(maxy - miny, 60)
    f = lambda v: "%.1f" % v
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="%s %s %s %s" role="img" aria-label="Turtle drawing"><rect x="%s" y="%s" width="%s" height="%s" fill="%s"/><g transform="scale(1,-1)">'
           % (f(minx), f(-maxy), f(w), f(h), f(minx), f(-maxy), f(w), f(h), st["bg"])]
    for poly, col in st["fills"]:
        out.append('<polygon points="%s" fill="%s"/>' % (" ".join("%s,%s" % (f(x), f(y)) for x, y in poly), col))
    for x1, y1, x2, y2, col, wd in st["lines"]:
        out.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s" stroke-linecap="round"/>' % (f(x1), f(y1), f(x2), f(y2), col, wd))
    for x, y, size, col in st["dots"]:
        out.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (f(x), f(y), f(size / 2), col))
    for t in st["turtles"]:
        if t.vis:
            out.append('<polygon points="10,0 -6,6 -3,0 -6,-6" fill="%s" transform="translate(%s %s) rotate(%s)"/>' % (t.pen, f(t.x), f(t.y), f(t.h)))
    out.append("</g>")
    for x, y, text, col, align in st["texts"]:
        anchor = {"center": "middle", "right": "end"}.get(align, "start")
        out.append('<text x="%s" y="%s" fill="%s" font-family="sans-serif" font-size="14" text-anchor="%s">%s</text>'
                   % (f(x), f(-y), col, anchor, text.replace("&", "&amp;").replace("<", "&lt;")))
    out.append("</svg>")
    return "".join(out)


def _figures():
    plt = sys.modules.get("matplotlib.pyplot")
    if plt is None:
        return []
    imgs = []
    try:
        for num in plt.get_fignums():
            buf = io.BytesIO()
            plt.figure(num).savefig(buf, format="png", dpi=100, bbox_inches="tight")
            imgs.append("data:image/png;base64," + base64.b64encode(buf.getvalue()).decode())
    finally:
        plt.close("all")
    return imgs


# ---------------------------------------------------------------- running user code
def _exec_user(code, stdin_text="", echo=True, tracer=None):
    out = _Capped()
    feed = iter(stdin_text.splitlines())

    def fake_input(prompt=""):
        out.write(str(prompt))
        try:
            value = next(feed)
        except StopIteration:
            raise EOFError("input() needs a value: type it in the Input box (one line per input() call)")
        if echo:
            out.write(value + "\n")
        return value

    # A real module object named __main__, so doctest, dataclasses, pickle, typing and
    # unittest find the user's definitions exactly as they would in a normal script.
    mod = types.ModuleType("__main__")
    mod.__dict__["input"] = fake_input
    tmod = _make_turtle_module()
    saved = {k: sys.modules.get(k) for k in ("__main__", "turtle")}
    old_out, old_err = sys.stdout, sys.stderr
    old_limit = sys.getrecursionlimit()
    sys.modules["__main__"] = mod
    sys.modules["turtle"] = tmod
    sys.stdout = out
    sys.stderr = out
    err = None
    try:
        compiled = compile(code, _FILE, "exec")
        if tracer:
            sys.settrace(tracer)
        exec(compiled, mod.__dict__)
    except SystemExit:
        pass
    except _StopTrace:
        err = "_STOP_"
    except BaseException as e:  # noqa
        err = _fmt_error(e)
    finally:
        sys.settrace(None)
        sys.stdout, sys.stderr = old_out, old_err
        for k, v in saved.items():
            if v is None:
                sys.modules.pop(k, None)
            else:
                sys.modules[k] = v
        sys.setrecursionlimit(old_limit)
    text = out.getvalue()
    if len(text) >= _MAX_OUT:
        text += "\n... (output truncated)\n"
    return mod, text, err, tmod


def run_program(code, stdin_text=""):
    _, output, err, tmod = _exec_user(code, stdin_text, echo=True)
    try:
        images = _figures()
    except Exception as e:  # noqa
        images = []
        err = (err or "") + "Could not draw the chart: %s\n" % e
    return json.dumps({"out": output, "err": err, "images": images, "svg": _turtle_svg(tmod)})


# ---------------------------------------------------------------- grading with expected / got details
class _CheckRewriter(ast.NodeTransformer):
    """check(a == b, msg) -> _check_cmp(a, b, msg, "a", "==") so failures can show expected and actual values."""
    def visit_Call(self, node):
        self.generic_visit(node)
        if isinstance(node.func, ast.Name) and node.func.id == "check" and len(node.args) == 2 and not node.keywords:
            c = node.args[0]
            if isinstance(c, ast.Compare) and len(c.ops) == 1 and isinstance(c.ops[0], (ast.Eq, ast.Is)):
                op = "==" if isinstance(c.ops[0], ast.Eq) else "is"
                return ast.copy_location(ast.Call(func=ast.Name("_check_cmp", ast.Load()),
                    args=[c.left, c.comparators[0], node.args[1], ast.Constant(ast.unparse(c.left)), ast.Constant(op)], keywords=[]), node)
        return node


def _short(v, n=300):
    try:
        s = repr(v)
    except Exception:  # noqa
        s = "<unprintable>"
    return s if len(s) <= n else s[:n] + "…"


def grade(code, tests, stdin_text=""):
    mod, output, err, _ = _exec_user(code, stdin_text, echo=False)
    g = mod.__dict__
    results = []

    def check(cond, msg):
        results.append({"ok": bool(cond), "msg": str(msg)})

    def _check_cmp(got, exp, msg, expr, op):
        ok = (got is exp) if op == "is" else bool(got == exp)
        r = {"ok": ok, "msg": str(msg)}
        if not ok:
            r.update(expr=expr, got=_short(got), exp=_short(exp))
        results.append(r)

    def run_with(stdin=""):
        _, o, e, _t = _exec_user(code, stdin, echo=False)
        if e:
            raise RuntimeError("your program crashed with input %r:\n%s" % (stdin, e))
        return o

    def approx(a, b, tol=1e-6):
        try:
            return math.isclose(a, b, rel_tol=tol, abs_tol=tol)
        except TypeError:
            return False

    def capture(fn, *args, **kw):
        buf = io.StringIO()
        old = sys.stdout
        sys.stdout = buf
        try:
            value = fn(*args, **kw)
        finally:
            sys.stdout = old
        return value, buf.getvalue()

    def raises(exc, fn, *args, **kw):
        try:
            fn(*args, **kw)
        except exc:
            return True
        except Exception:
            return False
        return False

    if err:
        results.append({"ok": False, "msg": "Your code crashed before the tests could run (see the error below)."})
    else:
        ns = dict(g)
        ns.update(check=check, _check_cmp=_check_cmp, OUTPUT=output, LINES=output.strip().splitlines(),
                  run_with=run_with, approx=approx, capture=capture, raises=raises, SOURCE=code)
        old_out, old_err = sys.stdout, sys.stderr
        old_main = sys.modules.get("__main__")
        sys.modules["__main__"] = mod
        sys.stdout = sys.stderr = io.StringIO()  # tests stay silent
        try:
            tree = ast.fix_missing_locations(_CheckRewriter().visit(ast.parse(tests)))
            exec(compile(tree, "<tests>", "exec"), ns)
        except Exception as e:  # noqa
            results.append({"ok": False, "msg": "A test could not run: %s: %s" % (type(e).__name__, e)})
        finally:
            sys.stdout, sys.stderr = old_out, old_err
            if old_main is not None:
                sys.modules["__main__"] = old_main
    passed = bool(results) and all(r["ok"] for r in results)
    return json.dumps({"out": output, "err": err, "results": results, "passed": passed})


# ---------------------------------------------------------------- step-by-step visualiser
class _StopTrace(BaseException):
    pass


_PRIM = (int, float, complex, str, bool, type(None), bytes)


def trace_program(code, stdin_text=""):
    steps = []
    ids = {}
    keep = []
    out_ref = {}

    def rid(o):
        k = id(o)
        if k not in ids:
            ids[k] = len(ids) + 1
            keep.append(o)
        return ids[k]

    def enc(v, heap, depth=0):
        if isinstance(v, _PRIM):
            s = repr(v)
            return {"p": s if len(s) <= 80 else s[:80] + "…", "t": type(v).__name__}
        if isinstance(v, (types.FunctionType, types.BuiltinFunctionType, types.MethodType)):
            return {"f": getattr(v, "__name__", "function")}
        if isinstance(v, type):
            return {"c": v.__name__}
        if isinstance(v, types.ModuleType):
            return {"m": v.__name__}
        n = rid(v)
        if n in heap or len(heap) > 40 or depth > 4:
            return {"r": n}
        heap[n] = None  # reserve, avoids infinite recursion on cycles
        if isinstance(v, (list, tuple, set, frozenset)):
            items = list(v)
            if isinstance(v, (set, frozenset)):
                try:
                    items = sorted(items)
                except TypeError:
                    pass
            heap[n] = {"k": type(v).__name__, "items": [enc(x, heap, depth + 1) for x in items[:15]], "more": max(0, len(items) - 15)}
        elif isinstance(v, dict):
            kv = list(v.items())
            heap[n] = {"k": "dict", "kv": [[enc(a, heap, depth + 1), enc(b, heap, depth + 1)] for a, b in kv[:15]], "more": max(0, len(kv) - 15)}
        elif hasattr(v, "__dict__") and not isinstance(v, types.GeneratorType):
            attrs = [(a, b) for a, b in vars(v).items() if not a.startswith("__")]
            heap[n] = {"k": type(v).__name__, "obj": True, "kv": [[{"p": a, "t": "attr"}, enc(b, heap, depth + 1)] for a, b in attrs[:15]], "more": max(0, len(attrs) - 15)}
        else:
            s = _short(v, 80)
            heap[n] = {"k": type(v).__name__, "text": s}
        return {"r": n}

    def snapshot(frame, event, arg):
        heap = {}
        frames = []
        f = frame
        while f is not None:
            if f.f_code.co_filename == _FILE:
                name = f.f_code.co_name
                is_mod = name == "<module>"
                vs = []
                for k, v in list(f.f_locals.items()):
                    if k.startswith("__") or (is_mod and k == "input") or isinstance(v, types.ModuleType):
                        continue
                    vs.append([k, enc(v, heap)])
                frames.append({"name": "Global frame" if is_mod else name + "()", "vars": vs})
            f = f.f_back
        frames.reverse()
        step = {"line": frame.f_lineno, "ev": event, "frames": frames, "heap": heap, "o": len(out_ref["o"].getvalue())}
        if event == "return":
            step["ret"] = enc(arg, heap)
        if event == "exception":
            step["exc"] = "%s: %s" % (arg[0].__name__, arg[1])
        return step

    def tracer(frame, event, arg):
        if frame.f_code.co_filename != _FILE:
            return None
        if event in ("line", "return", "exception"):
            if len(steps) >= _MAX_STEPS:
                raise _StopTrace()
            steps.append(snapshot(frame, event, arg))
        return tracer

    # find the output buffer the program writes to: wrap _Capped creation via sys.stdout lookup
    class _Spy:
        def __init__(self):
            self.inner = None

        def getvalue(self):
            return sys.stdout.getvalue() if hasattr(sys.stdout, "getvalue") else ""
    out_ref["o"] = _Spy()
    _, output, err, tmod = _exec_user(code, stdin_text, echo=True, tracer=tracer)
    note = None
    if err == "_STOP_":
        err = None
        note = "The visualiser shows the first %d steps only." % _MAX_STEPS
    return json.dumps({"out": output, "err": err, "steps": steps, "note": note, "svg": _turtle_svg(tmod)})
