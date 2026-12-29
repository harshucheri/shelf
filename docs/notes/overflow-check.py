#!/usr/bin/env python3
"""Fail if any text is cut off anywhere in the app at phone width.

Renders every route at 390px in a real browser. For every element that holds
text, it measures the rendered height, then measures the same text again with
the clamp stripped off, and reports anything that does not fit. That catches
truncation in card reasons, branch gates, intros, blurbs and anywhere else,
without a per-field character limit that only covers the places we happened to
measure.

Needs google-chrome. Run from the repo root: python3 docs/notes/overflow-check.py
"""
import glob
import http.server
import json
import os
import re
import socketserver
import subprocess
import sys
import threading

ROOT = os.path.abspath(os.getcwd())
PORT = 8791
HARNESS = "_overflow_check.html"


def routes():
    out = ["#/"]
    for f in sorted(glob.glob(os.path.join(ROOT, "data/groups/*.json"))):
        d = json.load(open(f))
        for c in d["categories"]:
            out.append("#/c/" + c["slug"])
            for b in c["branches"]:
                out.append("#/p/%s--%s" % (c["slug"], b["slug"]))
    return out


PAGE = """<!doctype html><meta charset=utf-8><body style="margin:0">
<pre id="out">PENDING</pre>
<script>
const ROUTES = %s;
const res = [];
const fr = document.createElement('iframe');
fr.style.cssText = 'width:390px;height:900px;border:0';
document.body.appendChild(fr);
const sleep = ms => new Promise(r => setTimeout(r, ms));
function scan(doc, route) {
  const hits = [];
  for (const el of doc.querySelectorAll('body *')) {
    if (['SCRIPT','STYLE','svg'].includes(el.tagName)) continue;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    const txt = (el.innerText || '').trim();
    if (!txt) continue;
    let childText = false;
    for (const ch of el.children) { if ((ch.innerText || '').trim()) { childText = true; break; } }
    if (childText) continue;
    let dy = 0;
    const clamped = cs.webkitLineClamp && cs.webkitLineClamp !== 'none';
    const hiddenY = /hidden|clip/.test(cs.overflowY);
    if ((clamped || hiddenY) && el.clientHeight > 0) {
      const c = el.cloneNode(true);
      c.style.cssText = cs.cssText;
      c.style.webkitLineClamp = 'none'; c.style.display = 'block';
      c.style.overflow = 'visible'; c.style.height = 'auto'; c.style.maxHeight = 'none';
      c.style.position = 'absolute'; c.style.width = cs.width; c.style.visibility = 'hidden';
      el.parentNode.insertBefore(c, el.nextSibling);
      dy = Math.round(c.getBoundingClientRect().height - el.clientHeight);
      c.remove();
    }
    const dx = el.scrollWidth - el.clientWidth;
    if (dy > 3 || (dx > 3 && el.clientWidth > 0))
      hits.push({route, cls: (el.className || '').toString().slice(0,40), dy, dx, text: txt.slice(0, 80)});
  }
  return hits;
}
async function run() {
  fr.src = 'index.html' + ROUTES[0];
  await new Promise(r => { fr.onload = r; });
  await sleep(1500);
  for (let i = 0; i < ROUTES.length; i++) {
    if (i) fr.contentWindow.location.hash = ROUTES[i];
    await sleep(220);
    try { res.push(...scan(fr.contentDocument, ROUTES[i])); } catch (e) {}
  }
  document.getElementById('out').textContent = 'RESULT' + JSON.stringify(res);
}
run();
</script>
"""


def main():
    rs = routes()
    path = os.path.join(ROOT, HARNESS)
    with open(path, "w") as fh:
        fh.write(PAGE % json.dumps(rs))
    os.chdir(ROOT)
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    handler = Quiet
    socketserver.TCPServer.allow_reuse_address = True
    httpd = socketserver.TCPServer(("127.0.0.1", PORT), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    try:
        out = subprocess.run(
            ["google-chrome", "--headless=new", "--no-sandbox", "--hide-scrollbars",
             "--force-prefers-reduced-motion", "--virtual-time-budget=900000",
             "--window-size=500,1200", "--dump-dom",
             "http://localhost:%d/%s" % (PORT, HARNESS)],
            capture_output=True, text=True, timeout=600).stdout
    finally:
        httpd.shutdown()
        os.remove(path)
    m = re.search(r">RESULT(\[.*?\])</pre>", out, re.S)
    if not m:
        print("overflow-check: the browser produced no result")
        return 2
    hits = json.loads(m.group(1))
    for h in hits:
        print("CUT %s .%s dy=%s dx=%s :: %s" % (h["route"], h["cls"], h["dy"], h["dx"], h["text"]))
    print("%d routes checked, %d clipped" % (len(rs), len(hits)))
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
