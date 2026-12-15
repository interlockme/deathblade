#!/usr/bin/env python3
"""Pins the Multi-Crit and Blunt Thorn maths against hand-worked values.

Usage: python3 scripts/regression/test_multicrit.py --site site_out
Copies the built site to a temp dir and exposes the calculator internals there
(never the repo). Prints PASS or FAIL lines; exit 1 on any FAIL. A negative
control (a crit factor that ignores the 100% branch) must fail.
"""
import argparse, functools, http.server, pathlib, shutil, socketserver, sys, tempfile, threading
from playwright.sync_api import sync_playwright

EXPORT = "multiCritFactor, blendMultiCritFactor, blendBluntThornScore, bluntThornEvo, readInputs, bestComboFor,"

class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

def run(site, patch=None):
    tmp = pathlib.Path(tempfile.mkdtemp()) / "site"
    shutil.copytree(site, tmp)
    js = tmp / "javascripts" / "ark-passive-calculator.js"
    s = js.read_text(encoding="utf8")
    s = s.replace("window.__arkPassiveCalc = {", "window.__arkPassiveCalc = {\n    " + EXPORT, 1)
    if patch: s = patch(s)
    js.write_text(s, encoding="utf8")
    socketserver.TCPServer.allow_reuse_address = True
    srv = socketserver.ThreadingTCPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(tmp)))
    srv.daemon_threads = True
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    fails = []
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        pg.route("**/*", lambda r: r.continue_() if r.request.url.startswith("http://127.0.0.1") else r.abort())
        pg.goto("http://127.0.0.1:%d/resources/" % srv.server_address[1])
        pg.wait_for_selector(".ap-calc .ap-summary-value"); pg.wait_for_timeout(800)
        res = pg.evaluate(CASES)
        b.close()
    srv.shutdown()
    for name, got, want in res:
        if abs(got - want) > 1e-9: fails.append("FAIL %s: got %.9f want %.9f" % (name, got, want))
    return fails, len(res)

CASES = """()=>{
  const c = window.__arkPassiveCalc, f = c.multiCritFactor, o = [];
  const t = (n, g, w) => o.push([n, g, w]);
  // Crit factor of one hit: [crit rate, Crit Dmg, on-crit bonus, expected]. 120% / 250% is the patch notes' own example.
  [[0.8,2.5,0,2.2],[1,2.5,0,2.5],[1.2,2.5,0,2.8],[2,2.5,0,4],[2.5,2.5,0,4.75],[3,2.5,0,5.5],
   [0.8,2.5,0.12,2.44],[1,2.5,0.12,2.8],[1.2,2.5,0.12,3.136],[2,2.5,0.12,4.48]].forEach(a => t("critFactor " + a.slice(0,3), f(a[0],a[1],a[2]), a[3]));
  // Blunt Thorn Lv 2 conversion: 19% + 140% of the raw rate past 80%, no cap.
  [[0.6,0.19],[0.8,0.19],[1,0.47],[1.2,0.75],[1.4,1.03],[2,1.87]].forEach(a => t("btEvo " + a[0], c.bluntThornEvo(a[0]), a[1]));
  t("two-state blend", c.blendMultiCritFactor(0.8, [{bonus:0.4,p:0.5}], 2.5, 0.12), 2.788);
  t("BT 120/250 worked", 100 * c.blendBluntThornScore(1.2, [], 2.5, 0, 0.5), 495.0);
  t("SS2 120/250 worked", 100 * f(1.2, 2.5, 0) * (1 + 0.5 + 0.21), 478.8);
  t("BT 95/250 worked", 100 * c.blendBluntThornScore(0.95, [], 2.5, 0, 0.5), 418.0);
  t("BT 105/300 worked", 100 * c.blendBluntThornScore(1.05, [], 3, 0, 0.5), 530.4);
  const root = document.querySelector(".ap-calc"), base = c.readInputs(root);
  const ss = c.bestComboFor(Object.assign({}, base, {bluntThorn:false})).mult;
  const bt = c.bestComboFor(Object.assign({}, base, {bluntThorn:true})).mult;
  t("blunt thorn flag changes the score", bt === ss ? 1 : 0, 0);
  return o;}"""


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--site", default="site_out"); a = ap.parse_args()
    fails, n = run(a.site)
    print("\n".join(fails) or "PASS %d cases" % n)
    neg, _ = run(a.site, lambda s: s.replace("return Math.max(0, 1 - C) + Math.min(1, C) * O + C * (K - 1) * O;", "return 1 - C + C * K * O;", 1))
    print("negative control " + ("detected (%d failures)" % len(neg) if neg else "NOT DETECTED"))
    sys.exit(1 if fails or not neg else 0)
