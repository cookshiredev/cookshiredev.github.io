#!/usr/bin/env python3
"""Build the DEVELOPMENT copy of Cookshire.

Takes the app exactly as it is on the `dev` branch and makes a marked copy for the
development site. The app's own code is not changed; this script only adds labels:

  * "DEV · " in the tab title, an orange browser bar (theme-color) and an orange "DEV" tab icon
  * an orange frame around the screen and a "DEV" tab on the right edge that opens build details
    (version in this build, version live in production, commit, build time, changes not yet released)
  * <meta name="robots" content="noindex"> so search engines leave the dev site out
  * a red warning if this dev copy is ever opened on the production address
  * .nojekyll, build-info.json and the fictional test data (dev-data/sample-backup.json)

Production never runs this script. GitHub Pages publishes index.html from `main` untouched.

Run it yourself to preview the dev copy on your computer:
    python3 tools/build-dev.py --src . --out _dev_site
    python3 -m http.server 8001 --directory _dev_site     (then open http://localhost:8001)
"""
import argparse, datetime, html, json, os, re, shutil, sys

PROD_URL = "https://ash-hata.github.io/weekly-grocery-planner/"
SKIP = {".git", ".github", "_dev_site", "node_modules", "__pycache__"}


def die(msg):
    print("build-dev: " + msg, file=sys.stderr)
    sys.exit(1)


def app_version(text):
    m = re.search(r"const APP_VERSION='([^']+)'", text or "")
    return m.group(1) if m else None


def replace_once(text, old, new, label):
    n = text.count(old)
    if n != 1:
        die(f"expected exactly one {label} in index.html, found {n}. The dev build was not made "
            "(so an unmarked copy can never be published by mistake). Update tools/build-dev.py.")
    return text.replace(old, new, 1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default=".")
    ap.add_argument("--out", default="_dev_site")
    ap.add_argument("--sha", default=os.environ.get("GITHUB_SHA", "local"))
    ap.add_argument("--branch", default="dev")
    ap.add_argument("--prod-index", help="index.html as it is on main (to show the live version)")
    ap.add_argument("--changes", help="text file: one 'hash|date|subject' line per commit not on main")
    ap.add_argument("--dev-url", default="")
    ap.add_argument("--prod-url", default=PROD_URL)
    a = ap.parse_args()

    src, out = os.path.abspath(a.src), os.path.abspath(a.out)
    if out == src:
        die("--out must be a different folder from --src")
    idx_path = os.path.join(src, "index.html")
    if not os.path.isfile(idx_path):
        die("no index.html in " + src)

    # fresh output folder: copy everything the site serves
    if os.path.exists(out):
        shutil.rmtree(out)
    def ignore(d, names):
        return [n for n in names if n in SKIP or os.path.join(d, n) == out]
    shutil.copytree(src, out, ignore=ignore)

    with open(idx_path, encoding="utf-8") as f:
        page = f.read()

    dev_version = app_version(page) or "?"
    prod_version = None
    if a.prod_index and os.path.isfile(a.prod_index):
        with open(a.prod_index, encoding="utf-8") as f:
            prod_version = app_version(f.read())

    changes = []
    if a.changes and os.path.isfile(a.changes):
        with open(a.changes, encoding="utf-8") as f:
            for line in f:
                parts = line.rstrip("\n").split("|", 2)
                if len(parts) == 3 and parts[0]:
                    changes.append({"commit": parts[0], "date": parts[1], "subject": parts[2]})

    info = {
        "environment": "development",
        "appVersion": dev_version,
        "productionVersion": prod_version,
        "branch": a.branch,
        "commit": (a.sha or "local")[:7],
        "builtAt": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "devUrl": a.dev_url,
        "productionUrl": a.prod_url,
        "productionHost": re.sub(r"^https?://([^/]+).*$", r"\1", a.prod_url),
        "changesNotInProduction": changes,
    }

    # ---- head: labels, noindex, dev icon, orange browser bar
    page = replace_once(page, "<title>Cookshire</title>", "<title>DEV · Cookshire</title>", "<title>")
    page = replace_once(page, '<meta name="theme-color" content="#2E6B3A">',
                        '<meta name="theme-color" content="#D9480F">', "theme-color meta")
    page = replace_once(page, '<meta property="og:title" content="Cookshire">',
                        '<meta property="og:title" content="Cookshire (development copy)">', "og:title")
    page = replace_once(page, f'<meta property="og:url" content="{a.prod_url}">',
                        f'<meta property="og:url" content="{html.escape(a.dev_url or a.prod_url)}">', "og:url")
    dev_icon = ("data:image/svg+xml,"
                "%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
                "%3Crect width='64' height='64' rx='14' fill='%23D9480F'/%3E"
                "%3Ctext x='32' y='41' font-family='Arial,sans-serif' font-size='22' font-weight='700' "
                "text-anchor='middle' fill='white'%3EDEV%3C/text%3E%3C/svg%3E")
    page = re.sub(r'<link rel="icon"[^>]*>\n?', "", page)
    head_add = (
        '<meta name="robots" content="noindex,nofollow">\n'
        f'<link rel="icon" href="{dev_icon}" type="image/svg+xml">\n'
        '<script>window.COOKSHIRE_ENV=' + json.dumps(info).replace("</", "<\\/") + ';</script>\n'
    )
    page = replace_once(page, "</head>", head_add + "</head>", "</head>")

    # ---- body: frame, DEV tab and details panel (own names, nothing in the app is touched)
    page = replace_once(page, "</body>", DEV_UI + "\n</body>", "</body>")

    with open(os.path.join(out, "index.html"), "w", encoding="utf-8") as f:
        f.write(page)
    with open(os.path.join(out, "build-info.json"), "w", encoding="utf-8") as f:
        json.dump(info, f, indent=2)
    open(os.path.join(out, ".nojekyll"), "w").close()
    sample = os.path.join(src, "tools", "dev-data", "sample-backup.json")
    if os.path.isfile(sample):
        os.makedirs(os.path.join(out, "dev-data"), exist_ok=True)
        shutil.copy2(sample, os.path.join(out, "dev-data", "sample-backup.json"))

    print(f"build-dev: dev copy of v{dev_version} (production v{prod_version or '?'}), "
          f"commit {info['commit']}, {len(changes)} change(s) not in production -> {out}")


DEV_UI = r"""<!-- ===== development copy only: added by tools/build-dev.py, never in production ===== -->
<style>
#csdev-frame{position:fixed;inset:0;border:4px solid #D9480F;pointer-events:none;z-index:2147482000}
#csdev-tab{position:fixed;right:0;top:50%;transform:translateY(-50%);z-index:2147482001;background:#D9480F;color:#fff;
  border:0;border-radius:10px 0 0 10px;padding:12px 6px;font:700 13px/1 Inter,system-ui,sans-serif;letter-spacing:.08em;
  writing-mode:vertical-rl;cursor:pointer;box-shadow:-2px 2px 10px rgba(0,0,0,.25)}
#csdev-tab:focus-visible{outline:3px solid #FFD8A8;outline-offset:2px}
#csdev-panel{position:fixed;right:12px;top:50%;transform:translateY(-50%);z-index:2147482002;width:min(420px,calc(100vw - 24px));
  max-height:calc(100vh - 40px);overflow:auto;background:#FFF8F2;color:#2B1A10;border:2px solid #D9480F;border-radius:16px;
  padding:16px 18px;font:14px/1.45 Inter,system-ui,sans-serif;box-shadow:0 14px 40px rgba(0,0,0,.3)}
#csdev-panel h2{font:600 18px/1.2 Fredoka,Inter,system-ui,sans-serif;margin:0 28px 8px 0;color:#B13A08}
#csdev-panel dl{display:grid;grid-template-columns:auto 1fr;gap:4px 12px;margin:8px 0}
#csdev-panel dt{color:#7A4A2E}#csdev-panel dd{margin:0;font-weight:600;word-break:break-word}
#csdev-panel ul{margin:6px 0 10px;padding-left:18px}#csdev-panel li{margin:2px 0}
#csdev-panel a{color:#B13A08}#csdev-panel code{font-size:12px}
#csdev-x{position:absolute;top:8px;right:8px;border:0;background:transparent;font-size:22px;line-height:1;cursor:pointer;color:#7A4A2E;padding:4px 8px}
#csdev-wrong{position:fixed;left:0;right:0;top:0;z-index:2147482003;background:#B00020;color:#fff;padding:14px 16px;
  font:600 15px/1.4 Inter,system-ui,sans-serif;text-align:center}
</style>
<div id="csdev-frame" aria-hidden="true"></div>
<button id="csdev-tab" type="button" aria-haspopup="dialog" aria-controls="csdev-panel" title="Development copy: build details">DEV</button>
<div id="csdev-panel" role="dialog" aria-label="Development build details" hidden></div>
<script>
(function(){
  var E=window.COOKSHIRE_ENV||{};
  var esc=function(v){return String(v==null?'':v).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})};
  if(E.productionHost&&location.hostname===E.productionHost){
    var w=document.createElement('div');w.id='csdev-wrong';
    w.textContent='This is a DEVELOPMENT build, but it is open on the production address. Do not use it here: it would share saved data with real users. Remove it from production.';
    document.body.appendChild(w);
  }
  /* the app renames the tab for each section; keep "DEV · " in front */
  var fixTitle=function(){if(document.title.indexOf('DEV · ')!==0)document.title='DEV · '+document.title};
  fixTitle();try{new MutationObserver(fixTitle).observe(document.querySelector('title'),{childList:true,characterData:true,subtree:true})}catch(e){}
  var p=document.getElementById('csdev-panel'),t=document.getElementById('csdev-tab');
  var ch=E.changesNotInProduction||[];
  var list=ch.length?'<ul>'+ch.slice(0,40).map(function(c){return '<li><code>'+esc(c.commit)+'</code> '+esc(c.date)+' · '+esc(c.subject)+'</li>'}).join('')+(ch.length>40?'<li>…and '+(ch.length-40)+' more</li>':'')+'</ul>':'<p>None. This build matches production.</p>';
  p.innerHTML='<button id="csdev-x" type="button" aria-label="Close">×</button>'+
    '<h2>Development copy</h2>'+
    '<p>Changes here are not live. This copy saves to <b>'+esc(location.host)+'</b>, its own browser storage, separate from the live app at <b>'+esc(E.productionHost||'')+'</b>.</p>'+
    '<dl><dt>Version in this build</dt><dd>'+esc(E.appVersion)+'</dd>'+
    '<dt>Live in production</dt><dd>'+esc(E.productionVersion||'unknown')+'</dd>'+
    '<dt>Branch · commit</dt><dd>'+esc(E.branch)+' · '+esc(E.commit)+'</dd>'+
    '<dt>Built</dt><dd>'+esc(E.builtAt)+'</dd></dl>'+
    '<b>Changes not in production yet ('+ch.length+')</b>'+list+
    '<p><b>Test data:</b> <a href="dev-data/sample-backup.json" download>download the sample backup</a>, then Settings → Your data → Import backup. It is made-up data only.</p>'+
    '<p><a href="'+esc(E.productionUrl)+'" target="_blank" rel="noopener">Open the live app</a> · <a href="build-info.json" target="_blank" rel="noopener">build-info.json</a></p>';
  function open(v){p.hidden=!v;t.setAttribute('aria-expanded',v?'true':'false');if(v)document.getElementById('csdev-x').focus();else t.focus()}
  t.addEventListener('click',function(){open(p.hidden)});
  p.addEventListener('click',function(e){if(e.target.id==='csdev-x')open(false)});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!p.hidden){e.stopPropagation();open(false)}},true);
})();
</script>"""

if __name__ == "__main__":
    main()
