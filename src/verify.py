"""Runs every lesson example, exercise, quiz snippet and exam task in ONE interpreter,
in the same way the browser worker does (shared interpreter, calls through harness.run_program / grade).
Usage: python3.12 -I verify.py items.json harness.py"""
import json, os, sys, tempfile, importlib.util, random

items = json.load(open(sys.argv[1]))
spec = importlib.util.spec_from_file_location("harness", sys.argv[2])
h = importlib.util.module_from_spec(spec); spec.loader.exec_module(h)
os.chdir(tempfile.mkdtemp())
EXPECTED_ERRORS = {"NameError: name 'undefined_name' is not defined"}
problems = []
print("Python", sys.version.split()[0])

def one_pass(tag, order):
    for kind, where, it in order:
        if kind == "example":
            r = json.loads(h.run_program(it["c"], it["in"]))
            if r["err"] and r["err"].strip().splitlines()[-1] not in EXPECTED_ERRORS:
                problems.append("%s example error [%s]: %s" % (tag, where, r["err"].strip().splitlines()[-1]))
        elif kind == "task":
            r = json.loads(h.grade(it["a"], it["x"], it.get("in", "")))
            if not r["passed"]:
                problems.append("%s solution fails [%s]: %s %s" % (tag, where, r["err"], [x["msg"] for x in r["results"] if not x["ok"]]))
            r2 = json.loads(h.grade(it["s"], it["x"], it.get("in", "")))
            if r2["passed"]:
                problems.append("%s starter passes [%s]" % (tag, where))
            # starter must produce a clean report (no crash of the test runner itself)
            if not r2["results"]:
                problems.append("%s starter gives no results [%s]" % (tag, where))
        elif kind == "quiz":
            r = json.loads(h.run_program(it["c"], ""))
            if r["err"] or r["out"].strip() != it["o"][it["a"]]:
                problems.append("%s quiz wrong [%s]: got %r" % (tag, where, r["out"].strip()))

order = []
for m in items["mods"]:
    for L in m["L"]:
        for ci in L["codes"]:
            order.append(("example", m["id"] + "/" + L["t"], items["codes"][ci]))
    for i, e in enumerate(m["E"]):
        order.append(("task", "%s #%d %s" % (m["id"], i + 1, e["t"]), e))
    for q in m["Q"]:
        if q["c"] and q.get("out"):
            order.append(("quiz", m["id"] + ": " + q["c"][:30].replace("\n", " "), q))
for lv, tasks in items["exam"].items():
    for e in tasks:
        order.append(("task", "exam %s %s" % (lv, e["t"]), e))

one_pass("pass1", order)
# the step-by-step visualiser must work on every example and every model solution
traced = 0
for kind, where, it in order:
    code = it.get("c") if kind == "example" else it.get("a") if kind == "task" else None
    if code is None:
        continue
    try:
        r = json.loads(h.trace_program(code, it.get("in", "")))
    except Exception as e:  # noqa
        problems.append("trace crashed [%s]: %r" % (where, e)); continue
    traced += 1
    if kind == "example" and not r["steps"] and not (r["err"] and r["err"].strip().splitlines()[-1] in EXPECTED_ERRORS):
        problems.append("trace has no steps [%s]: %s" % (where, r["err"]))
print("traced:", traced)
random.seed(7)
shuffled = order[:]
random.shuffle(shuffled)
one_pass("pass2-shuffled", shuffled)   # same interpreter, different order: catches leaked state
counts = {k: sum(1 for o in order if o[0] == k) for k in ("example", "task", "quiz")}
print("checked: %(example)d examples, %(task)d graded tasks (solution + starter), %(quiz)d quiz outputs, twice" % counts)
for p in problems:
    print("PROBLEM:", p)
print("problems:", len(problems))
sys.exit(1 if problems else 0)
