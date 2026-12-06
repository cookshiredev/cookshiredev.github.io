#!/usr/bin/env python3
"""Release check: will people who already use Cookshire keep their saved data after this update?

It plays a returning visitor in a real browser (Chrome, via Playwright):
  1. opens the CURRENT production app (--old) and gives it saved data from the made-up test backup,
     as if someone had been using it,
  2. swaps in the NEW app (--new) at the same address, as GitHub Pages does on release, and reloads,
  3. checks the saved data is still there and readable, the one-time pre-update copy was made when the
     version changed, and nothing was set aside as unreadable,
  4. opens every section on a computer-sized and a phone-sized screen and fails on any script error.

Nothing here touches the live site or anyone's real data: it uses a temporary local web server and
a throwaway browser profile.

    pip install playwright && python -m playwright install chromium
    python3 tools/release-check.py --old <folder with the production files> --new <folder with the new files>

GitHub runs this automatically on every pull request into main (.github/workflows/release-check.yml).
"""
import argparse, http.server, json, os, shutil, socketserver, sys, tempfile, threading

KEY = "grocery-planner-v1"
SECTIONS = ["#/plan", "#/recipes", "#/shopping", "#/library", "#/import", "#/settings"]


def serve(folder):
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *a, **k):
            super().__init__(*a, directory=folder, **k)
        def log_message(self, *a):
            pass
        def end_headers(self):
            self.send_header("Cache-Control", "no-store")
            super().end_headers()
    srv = socketserver.TCPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def swap_in(src, dst):
    for n in os.listdir(dst):
        p = os.path.join(dst, n)
        shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    for n in os.listdir(src):
        if n in (".git", ".github"):
            continue
        s = os.path.join(src, n)
        (shutil.copytree if os.path.isdir(s) else shutil.copy2)(s, os.path.join(dst, n))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--old", required=True, help="folder with the production version")
    ap.add_argument("--new", required=True, help="folder with the version to release")
    ap.add_argument("--sample", default=os.path.join(os.path.dirname(__file__), "dev-data", "sample-backup.json"))
    ap.add_argument("--chrome", default=os.environ.get("CHROME_PATH"))
    a = ap.parse_args()
    from playwright.sync_api import sync_playwright

    sample = json.load(open(a.sample, encoding="utf-8"))
    site = tempfile.mkdtemp(prefix="cookshire-site-")
    swap_in(a.old, site)
    srv = serve(site)
    url = f"http://127.0.0.1:{srv.server_address[1]}/index.html"
    problems, notes = [], []

    with sync_playwright() as p:
        kw = {"args": ["--no-sandbox"]}
        if a.chrome:
            kw["executable_path"] = a.chrome
        browser = p.chromium.launch(**kw)
        ctx = browser.new_context(viewport={"width": 1280, "height": 900})
        pg = ctx.new_page()
        errors = []
        pg.on("pageerror", lambda e: errors.append(str(e)))

        # 1. a returning visitor on the production version
        pg.goto(url); pg.wait_for_timeout(1500)
        old_v = pg.evaluate("window.PB_APP_VERSION")
        pg.evaluate("""([k,d])=>{localStorage.setItem(k,JSON.stringify(d));
            localStorage.setItem('pantry-buddy-intro-seen','1');
            localStorage.setItem('pantry-buddy-last-version',window.PB_APP_VERSION);
            localStorage.setItem('grocery-planner-theme','dark');}""", [KEY, sample["data"]])
        pg.reload(); pg.wait_for_timeout(1500)
        before = pg.evaluate(f"localStorage.getItem('{KEY}')")
        if errors:
            problems.append("production version had script errors before the update: " + "; ".join(errors[:3]))
        errors.clear()

        # 2. the release goes live at the same address
        swap_in(a.new, site)
        pg.reload(); pg.wait_for_timeout(2000)
        new_v = pg.evaluate("window.PB_APP_VERSION")
        store = pg.evaluate("Object.fromEntries(Object.keys(localStorage).map(k=>[k,localStorage.getItem(k)]))")

        # 3. saved data checks
        after_raw = store.get(KEY)
        if not after_raw:
            problems.append("saved data is GONE after the update")
        else:
            b, af = json.loads(before), json.loads(after_raw)
            if not (isinstance(af.get("days"), list) and len(af["days"]) == 7):
                problems.append("the saved meal plan no longer has 7 days")
            for field in ("stores", "target", "adults", "kids", "zip", "custom", "fav"):
                if b.get(field) != af.get(field):
                    problems.append(f"saved '{field}' changed during the update")
            if [k.get("name") for k in b.get("kitchen", [])] != [k.get("name") for k in af.get("kitchen", [])]:
                problems.append("What I already have changed during the update")
        if KEY + "-unreadable" in store:
            problems.append("the app could not read the saved data and set it aside")
        if store.get("grocery-planner-theme") != "dark":
            problems.append("the light/dark setting was lost")
        if old_v != new_v:
            if KEY + "-before-" + str(new_v) not in store:
                problems.append(f"no pre-update copy ({KEY}-before-{new_v}) was kept")
            else:
                notes.append(f"version {old_v} -> {new_v}: pre-update copy kept")
        else:
            notes.append(f"version unchanged ({new_v}). Raise APP_VERSION before releasing.")

        # 4. every section, computer and phone
        for label, vp in (("computer", {"width": 1280, "height": 900}), ("phone", {"width": 390, "height": 844})):
            pg.set_viewport_size(vp); pg.reload(); pg.wait_for_timeout(1200)
            for s in SECTIONS:
                pg.evaluate(f"location.hash='{s}'"); pg.wait_for_timeout(350)
            wide = pg.evaluate("document.documentElement.scrollWidth>innerWidth+2")
            if wide:
                problems.append(f"{label}: the page is wider than the screen (sideways scrolling)")
        if errors:
            problems.append("script errors in the new version: " + "; ".join(errors[:5]))
        if pg.evaluate(f"localStorage.getItem('{KEY}')") != after_raw:
            notes.append("saved data was re-saved while browsing (normal if the app tidies it)")
        browser.close()
    srv.shutdown()
    shutil.rmtree(site, ignore_errors=True)

    for n in notes:
        print("note:", n)
    if problems:
        print("\nRELEASE CHECK FAILED")
        for pr in problems:
            print(" -", pr)
        sys.exit(1)
    print("\nRELEASE CHECK PASSED: saved data survives the update, and every section opens on computer and phone.")


if __name__ == "__main__":
    main()
