#!/usr/bin/env python3
"""Serve splat_viewer.html + a synthetic .ply, load headless at 1440px and 390px, fail on console errors,
splat not loaded or horizontal scroll. usage: check_splat_viewer.py [scene.ply|.spz]"""
import functools, http.server, os, shutil, subprocess, sys, tempfile, threading
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
tmp = tempfile.mkdtemp()
shutil.copy(os.path.join(HERE, "splat_viewer.html"), tmp)
src = sys.argv[1] if len(sys.argv) > 1 else None
name = "scene" + (os.path.splitext(src)[1] if src else ".ply")
if src:
    shutil.copy(src, os.path.join(tmp, name))
else:
    subprocess.check_call([sys.executable, os.path.join(HERE, "make_fixture_ply.py"), os.path.join(tmp, name)])
H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=tmp)
H.log_message = lambda *a, **k: None
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)
threading.Thread(target=srv.serve_forever, daemon=True).start()
url = "http://127.0.0.1:%d/splat_viewer.html?src=%s" % (srv.server_port, name)
os.makedirs("out", exist_ok=True)
errors = []
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
    for w, h in ((1440, 900), (390, 844)):
        pg = b.new_page(viewport={"width": w, "height": h})
        pg.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        pg.on("pageerror", lambda e: errors.append(str(e)))
        pg.goto(url)
        pg.wait_for_function("window.__viewerReady !== undefined", timeout=60000)
        pg.wait_for_timeout(800)
        if not pg.evaluate("window.__viewerReady === true"):
            errors.append("splat not loaded at %dpx" % w)
        if pg.evaluate("document.documentElement.scrollWidth > window.innerWidth"):
            errors.append("horizontal scroll at %dpx" % w)
        pg.screenshot(path="out/splat-%d.png" % w)
    b.close()
srv.shutdown()
if errors:
    print("FAIL:", errors[:5]); sys.exit(1)
print("splat viewer ok")
