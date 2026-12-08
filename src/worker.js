/* PyZero Python worker. build.py prepends `self.HARNESS_SRC = "...";` and fills in __PYODIDE__.
   Running Python in a worker keeps the page responsive, and lets the page stop runaway code by terminating the worker. */
importScripts("__PYODIDE__pyodide.js");
let py;
const FN = {run: "run_program", grade: "grade", trace: "trace_program"};
const ready = (async () => {
  py = await loadPyodide({indexURL: "__PYODIDE__"});
  py.runPython(self.HARNESS_SRC);
  postMessage({type: "ready", version: py.runPython("import sys; sys.version.split()[0]")});
})().catch(e => postMessage({type: "fatal", err: String(e)}));

onmessage = async (e) => {
  await ready;
  const d = e.data;
  try {
    try { await py.loadPackagesFromImports(d.code); } catch (_) {}
    const fn = py.globals.get(FN[d.mode]);
    const res = d.mode === "grade" ? fn(d.code, d.tests, d.stdin) : fn(d.code, d.stdin);
    fn.destroy();
    postMessage({type: "result", id: d.id, res});
  } catch (err) {
    postMessage({type: "result", id: d.id, res: JSON.stringify({out: "", err: String(err), results: [], passed: false, steps: []})});
  }
};
