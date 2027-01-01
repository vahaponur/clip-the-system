#!/usr/bin/env python3
"""Builds Clip the System into site/. One JSON file in plugins/ is one plugin. No dependencies.

   python3 build.py              write the pages
   python3 build.py --refresh    first ask GitHub for each plugin's newest full release and save it
   python3 build.py --base URL   public address, used for link previews
"""
import hashlib, html, json, pathlib, re, shutil, struct, sys, urllib.request

HERE = pathlib.Path(__file__).resolve().parent
OUT, IMG = HERE / "site", HERE / "site/assets/img"
BASE = (sys.argv[sys.argv.index("--base") + 1] if "--base" in sys.argv else "https://clipthesystem.com").rstrip("/")
HOME_MAX = 9      # the front page shows this many, then links to the full catalog
SEARCH_FROM = 9   # a search field appears once the catalog has this many plugins
KINDS = {"instrument": "Instruments", "effect": "Effects", "midi": "MIDI tools"}
OS = {"mac": "macOS", "win": "Windows", "linux": "Linux"}
EASY = re.compile(r"\.(pkg|exe|msi)$", re.I)   # an installer: double-click it, and it copies the plugin by itself
MATCH = {"mac": r"mac|osx|darwin", "win": r"win", "linux": r"linux"}
e = lambda s: html.escape(str(s), quote=True)
mb = lambda n: f"{n / 1048576:.1f} MB"

# ------------------------------------------------------------------ data
def newest(repo):
    req = urllib.request.Request(f"https://api.github.com/repos/{repo}/releases?per_page=10", headers={"User-Agent": "site-build"})
    with urllib.request.urlopen(req, timeout=20) as r:
        rel = next((x for x in json.load(r) if not x["draft"] and not x["prerelease"]), None)
    files = {}
    for a in sorted(rel["assets"], key=lambda a: not EASY.search(a["name"])) if rel else []:
        if re.search(r"\.(zip|dmg|pkg|exe|msi|tar\.gz|tgz)$", a["name"], re.I):
            k = next((k for k, m in MATCH.items() if re.search(m, a["name"], re.I)), None)
            if k and k not in files:
                files[k] = {"url": a["browser_download_url"], "bytes": a["size"], "sha256": (a.get("digest") or "").replace("sha256:", "")}
    return {"version": rel["tag_name"].lstrip("v"), "files": files} if files else None

def size(f):
    b = f.read_bytes()[:40]
    if b[:8] == b"\x89PNG\r\n\x1a\n":
        return struct.unpack(">II", b[16:24])
    if b[8:12] == b"WEBP":
        if b[12:16] == b"VP8 ":
            return tuple(x & 0x3FFF for x in struct.unpack("<HH", b[26:30]))
        if b[12:16] == b"VP8L":
            n = struct.unpack("<I", b[21:25])[0]
            return (n & 0x3FFF) + 1, (n >> 14 & 0x3FFF) + 1
        return int.from_bytes(b[24:27], "little") + 1, int.from_bytes(b[27:30], "little") + 1
    sys.exit(f"{f.name}: use a PNG or WebP picture")

def load():
    out = []
    for f in sorted((HERE / "plugins").glob("*.json")):
        if f.name.startswith("_"):
            continue
        p = json.loads(f.read_text(encoding="utf-8"))
        p["slug"] = f.stem
        bad = [k for k in ("name", "kind", "type", "maker", "repo", "summary", "intro", "features", "license", "systems") if not p.get(k)]
        if bad: sys.exit(f"{f.name}: missing {', '.join(bad)}")
        if p["kind"] not in KINDS: sys.exit(f"{f.name}: kind must be one of {', '.join(KINDS)}")
        if not re.fullmatch(r"[a-z0-9-]+", f.stem): sys.exit(f"{f.name}: the file name becomes the address, use a-z, 0-9 and -")
        for i in p.get("images", []):
            for k in ("file", "small"):
                if k in i and not (IMG / i[k]).is_file(): sys.exit(f"{f.name}: {i[k]} is not in site/assets/img")
        if "--refresh" in sys.argv:
            new = newest(p["repo"])
            if new and new != p.get("release"):
                p["release"] = new
                f.write_text(json.dumps({k: v for k, v in p.items() if k != "slug"}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            print(f"{p['name']}: {'version ' + new['version'] if new else 'no full release'}")
        for k in (p.get("release") or {}).get("files", {}):
            if k not in p["systems"]: sys.exit(f"{f.name}: the release has a {OS[k]} file, describe it under systems")
        out.append(p)
    return sorted(out, key=lambda p: (not p.get("release"), p["name"].lower()))   # ready ones first

def stamp(name):   # changes with the file, so browsers never show an old copy
    return f"{name}?v={hashlib.sha256((OUT / 'assets' / name).read_bytes()).hexdigest()[:8]}"

# ------------------------------------------------------------------ shared pieces; "@/" becomes the path to the root
def page(path, title, desc, body, here=""):
    r = BASE + "/" if path == "404.html" else "../" * path.count("/") or "./"
    url = f"{BASE}/{path.replace('index.html', '')}"
    nav = "".join(f'<a href="@/{h}"{" aria-current=page" if h == here else ""}>{t}</a>' for h, t in (("plugins/", "Plugins"), ("#demo", "Demo"), ("install/", "Install")))
    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website"><meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/assets/img/share.png"><meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#ff3a1d">
<link rel="icon" href="@/assets/icon.svg" type="image/svg+xml">
<link rel="preload" href="@/assets/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="@/assets/{stamp("style.css")}">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="red"><nav aria-label="Main"><a class="home" href="@/">Clip the System</a><div>{nav}</div></nav></header>
<main id="main">
{body}
</main>
<footer class="band black"><div class="in">
<div><p>Clip the System is a free, open collection of music plugins. Each plugin keeps its own license, named on its page, and comes with no warranty.</p>
<p>Product and game names that appear in plugins belong to their owners, who have no connection to this site.</p></div>
<ul><li><a href="@/plugins/">All plugins</a></li><li><a href="@/install/">Install guide</a></li><li><a href="@/#questions">Questions</a></li></ul>
</div></footer>
<script src="@/assets/{stamp("app.js")}"></script>{f'<script src="@/assets/{stamp("title.js")}"></script>' if path == "index.html" else ""}
</body>
</html>
""".replace("@/", r)
    f = OUT / path
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(doc, encoding="utf-8")

def shot(i, sizes, lazy=True):
    w, h = size(IMG / i["file"])
    small = f' srcset="@/assets/img/{i["small"]} {size(IMG / i["small"])[0]}w, @/assets/img/{i["file"]} {w}w" sizes="{sizes}"' if "small" in i else ""
    return f'<img src="@/assets/img/{i.get("small", i["file"])}"{small} width="{w}" height="{h}" alt="{e(i["alt"])}"{" loading=lazy" if lazy else ""}>'

def picture(p, sizes):
    return shot(p["images"][0], sizes) if p.get("images") else f'<span class="poster" aria-hidden="true">{e(p["name"])}</span>'

files = lambda p: (p.get("release") or {}).get("files", {})
def standing(p):   # a system with a "warning" is called experimental, never ready
    sure = [OS[k] for k in OS if k in files(p) and not p["systems"][k].get("warning")]
    shaky = [OS[k] for k in OS if k in files(p) and p["systems"][k].get("warning")]
    both = lambda x: ", ".join(x[:-1]) + " and " + x[-1] if len(x) > 1 else x[0]
    return " ".join(([f"Ready for {both(sure)}."] if sure else []) + ([f"Experimental on {both(shaky)}."] if shaky else []))

def card(p):
    ready = bool(files(p))
    state = standing(p) if ready else "Not released yet"
    links = "".join(f' data-{k}="{e(v["url"])}"' for k, v in files(p).items())
    go = f'<a class="btn" data-go href="@/plugins/{p["slug"]}/#download">Get {e(p["name"])}</a>' if ready else ""
    return f"""<article class="card" data-card="{p['slug']}" data-repo="{e(p['repo'])}" data-kind="{p['kind']}" data-ready="{int(ready)}" data-shaky="{' '.join(k for k in OS if p['systems'].get(k, {}).get('warning'))}"{links}>
<a class="pic" href="@/plugins/{p['slug']}/" tabindex="-1" aria-hidden="true">{picture(p, '(max-width:700px) 92vw, (max-width:1100px) 46vw, 400px')}</a>
<div><h3><a href="@/plugins/{p['slug']}/">{e(p['name'])}</a></h3><p class="kind">{e(p['type'])}</p><p>{e(p['summary'])}</p>
<div class="do"><p class="state{'' if ready else ' soon'}" data-state>{state}</p>{go}</div></div></article>"""

def catalog(ps, limit=None):
    shown = ps[:limit]
    kinds = [k for k in KINDS if any(p["kind"] == k for p in shown)]
    chips = '<button type="button" data-kindis="" aria-pressed="true">All</button>' + "".join(f'<button type="button" data-kindis="{k}" aria-pressed="false">{KINDS[k]}</button>' for k in kinds)
    search = '<label class="find"><span>Search</span><input id="find" type="search" data-find autocomplete="off"></label>' if len(shown) >= SEARCH_FROM else ""
    more = f'<p style="margin-top:28px"><a class="btn" href="@/plugins/">See all {len(ps)} plugins</a></p>' if len(ps) > len(shown) else ""
    return f"""<div class="filters" role="group" aria-label="Filter the plugins" hidden>{chips}<button type="button" data-readyonly aria-pressed="false">Ready to download</button>{search}</div>
<p class="none" role="status" data-none></p>
<div class="cards">{''.join(map(card, shown))}
<aside class="card more"><div><h3>More on the way</h3><p>New plugins land here as they are finished, on the same terms: free, with no account and no email.</p></div></aside></div>{more}"""

def downloads(p):
    if not files(p):
        return (f'<div data-soon="{p["slug"]}"><p class="soon">Not released yet</p>'
                '<p class="meta">There is nothing to download today. The button will appear here when it is ready.</p></div>')
    rows = "".join(f'<li data-os="{k}"><a href="{e(files(p)[k]["url"])}">Download for {OS[k]}</a><span><span data-size>{mb(files(p)[k]["bytes"])}</span>, {e(p["systems"][k]["note"])}</span></li>'
                   for k in OS if k in files(p))
    return f'<p class="meta" data-version>Version {e(p["release"]["version"])}</p><ul class="os" data-files="{p["slug"]}">{rows}</ul>'

# ------------------------------------------------------------------ install steps, for one plugin or for any
def cmd(c):
    cmd.n += 1
    return f'<div class="cmd"><code id="c{cmd.n}" tabindex="0">{e(c)}</code><button type="button" data-copy>Copy</button></div>'
cmd.n = 0
code = lambda s: f'<code class="p">{e(s)}</code>'
step = lambda t, b: f"<li><h3>{t}</h3>{b}</li>"
PLUG = "~/Library/Audio/Plug-Ins"
V3, AU = PLUG + "/VST3", PLUG + "/Components"

def easy(k, p=None):
    return any(k in files(q) and EASY.search(files(q)[k]["url"]) for q in ([p] if p else PLUGINS) if files(q))

def guide(k, p=None):
    return installer(k, p) if easy(k, p) else by_hand(k, p)

def check(k, p):
    f = files(p)[k] if p else None
    if not f or not f["sha256"]: return ""
    tool = {"mac": "shasum -a 256 {}", "win": "certutil -hashfile {} SHA256", "linux": "sha256sum {}"}[k]
    return f"""<p>This step is optional. It proves that your download is the one that was published. Run this in the folder you downloaded to:</p>{cmd(tool.format(f['url'].split('/')[-1]))}
<p data-hash="{k}">For version {e(p['release']['version'])} the result must be {code(f['sha256'])}</p>"""

def installer(k, p=None):
    name = e(p["name"]) if p else "the plugin"
    get = (f'<p data-files="{p["slug"]}"><span data-os="{k}"><a class="btn" href="{e(files(p)[k]["url"])}">Download for {OS[k]}</a> <span class="meta">&nbsp;<span data-size>{mb(files(p)[k]["bytes"])}</span></span></span></p>'
           if p else f'<p>Pick a plugin from the <a href="@/plugins/">catalog</a> and download the {OS[k]} file.</p>')
    only = "Only do this with files you got from this site."
    if k == "mac":
        out = [step("Download it", get),
            step("Open the file", "<p>Double-click it in your Downloads folder. Your Mac says that it was not opened. That is normal here. Click <strong>Done</strong>, not the blue <strong>Move to Trash</strong>.</p>"),
            step("Allow it, once", "<p>Open <strong>System Settings</strong> and choose <strong>Privacy &amp; Security</strong>. Scroll down until you see the name of the file, and click <strong>Open Anyway</strong>. Enter your Mac password.</p>"
                f'<p class="meta">Your Mac asks because the maker of a free plugin has not paid Apple for its yearly certificate. {only}</p>'),
            step("Install it", "<p>Click <strong>Continue</strong>, then <strong>Install</strong>. Everything goes to the right place by itself.</p>")]
        alone = "press Command-Space, type {} and press Return"
    else:
        out = [step("Download it", get + "<p>If your browser warns you about the file, choose <strong>Keep</strong>.</p>"),
            step("Open the file", "<p>Double-click it in your Downloads folder. If you see “Windows protected your PC”, click <strong>More info</strong>, then <strong>Run anyway</strong>. Click <strong>Yes</strong> when Windows asks for permission.</p>"
                f'<p class="meta">Windows asks because the maker of a free plugin has not paid for a certificate. {only}</p>'),
            step("Install it", "<p>Click <strong>Install</strong>, then <strong>Finish</strong>. Everything goes to the right place by itself.</p>")]
        alone = "open {} from the Start menu"
    track = {"instrument": "an instrument track", "effect": "a track that already has sound on it", "midi": "a MIDI track"}
    play = (f"<p>Open your music program and load {name} on {track[p['kind']]}.</p>" if p else "<p>Open your music program. Put an instrument on an instrument track, and an effect on a track that already has sound on it.</p>")
    if p and p["kind"] == "instrument" and p["systems"][k].get("app"):
        play += f"<p>No music program? {alone.format(e(p['systems'][k]['app'].rsplit('.', 1)[0]))[0].upper() + alone.format(e(p['systems'][k]['app'].rsplit('.', 1)[0]))[1:]}.</p>"
    out.append(step("Play", play))
    more = (f"<details><summary>Check the file first, if you want to be sure</summary>{check(k, p)}</details>" if p and files(p)[k]["sha256"] else
            "" if p else f"<details><summary>You got a .zip file?</summary><p>Some makers have no installer. Then you copy the plugin by hand.</p>{by_hand(k)}</details>")
    return f'<ol class="how num">{"".join(out)}</ol>{more}'

def by_hand(k, p=None):
    s = p["systems"][k] if p else {"vst3": ".vst3", "au": ".component", "app": ".app"}
    f = files(p)[k] if p else None
    warn = f'<div class="warn"><p>{e(s["warning"])}</p></div>' if s.get("warning") else ""
    unpack = {"mac": "Double-click the file if your browser has not unpacked it already.", "win": "Right-click the file and choose Extract All.", "linux": "Unpack the file wherever you like."}[k]
    get = (f'<p data-files="{p["slug"]}"><span data-os="{k}"><a class="btn" href="{e(f["url"])}">Download for {OS[k]}</a> <span class="meta">&nbsp;<span data-size>{mb(f["bytes"])}</span></span></span></p>'
           if p else f'<p>Pick one from the <a href="@/plugins/">catalog</a> and download the {OS[k]} file.</p>')
    out = [step("Download and unpack", f"{get}<p>{unpack}</p>")]
    alone = f"<p>No music program? Open {code(s['app'])} instead. It runs from any folder.</p>" if p and s.get("app") else ""
    if k == "mac":
        li = [f"<li><strong>Logic Pro or GarageBand:</strong> the {code(s['au'])} file</li>"] if s.get("au") else []
        li += [f"<li><strong>Ableton Live, FL Studio, REAPER, Cubase and most others:</strong> the {code(s['vst3'])} file</li>"] if s.get("vst3") else []
        li += [f"<li><strong>No music program:</strong> the {code(s['app'])} file{'' if p else ', if the plugin comes with one'}</li>"] if s.get("app") else []
        out.append(step("Choose the file you need", f"<ul>{''.join(li)}</ul>"))
        into = [f"{code(n)} into the folder {code(d)}" for n, d in ((s.get("vst3"), "VST3"), (s.get("au"), "Components")) if n]
        out.append(step("Put it in the right place", (f"<p>Drag the {code(s['app'])} file into Applications.</p>" if s.get("app") else "") +
            f"<p>For a plugin, click the desktop, then press Shift-Command-G. Paste this line and press Return:</p>{cmd(PLUG)}"
            f"<p>A Finder window opens. Drag {', and '.join(into)}. If a folder is missing, make a new one with exactly that name.</p>"))
        trust = ('<p>macOS warns about downloads that Apple has not checked, because that check costs the maker money every year. Only allow files you got from this site.</p>'
            '<ol><li>Open your music program, or the app. When the warning appears, close it. Do not choose Move to Trash.</li>'
            '<li>Open System Settings, choose Privacy &amp; Security and scroll down to Security.</li>'
            '<li>Click Open Anyway next to the name of the file, and enter your Mac password.</li>'
            '<li>Restart your music program and rescan.</li></ol>')
        if p:
            at = [(s.get("vst3"), V3), (s.get("au"), AU), (s.get("app"), "/Applications")]
            last = "<p>Open the Terminal app, paste the line for the file you copied and press Return.</p>" + "".join(f"<p>For the {code(n)} file:</p>{cmd(f'xattr -dr com.apple.quarantine {d}/{n}')}" for n, d in at if n)
        else:
            last = f"<p>Copy this line into the Terminal app, but do not press Return yet. It ends with a space.</p>{cmd('xattr -dr com.apple.quarantine ')}<p>Now drag the plugin from its Finder window onto the Terminal window. Its location appears after the line. Press Return.</p>"
        trust += f"<details><summary>No Open Anyway button?</summary>{last}</details>"
        out.append(step("If macOS blocks it", trust))
    elif k == "win":
        what = f"the whole {code(s['vst3'])} folder" if p else f"the file or folder that ends in {code('.vst3')}"
        out.append(step("Copy the plugin", f"<p>Copy {what} into this folder. Windows will ask for administrator permission.</p>{cmd(chr(92).join(['C:', 'Program Files', 'Common Files', 'VST3']))}{alone}"))
        out.append(step("If Windows shows a warning", "<p>SmartScreen may stop files that are not signed with a paid certificate. Choose More info, then Run anyway. Only do this with files you got from this site.</p>"))
    else:
        body = f"<p>Open a terminal in the unpacked folder and run:</p>{cmd('mkdir -p ~/.vst3 && cp -r ' + s['vst3'] + ' ~/.vst3/')}" if p else f"<p>Copy the folder that ends in {code('.vst3')} into this one, and create it if it is missing. It is hidden in most file managers.</p>{cmd('~/.vst3')}"
        out.append(step("Copy the plugin", body + alone))
    track = {"instrument": "an instrument track", "effect": "a track that already has sound on it", "midi": "a MIDI track"}
    out.append(step("Rescan and play", "<p>Restart your music program, or use its rescan button. " +
        (f"Then load {e(p['name'])} on {track[p['kind']]}.</p>" if p else "Instruments go on an instrument track. Effects go on a track that already has sound on it.</p>")))
    if p and f["sha256"]:
        out.append(step("Check the file, if you want to be sure", check(k, p)))
    return f'{warn}<ol class="how">{"".join(out)}</ol>'

def install(path, title, lead, p=None):
    cmd.n = 0
    ks = [k for k in OS if not p or k in files(p)]
    tabs = "".join(f'<button type="button" role="tab" id="tab-{k}" aria-controls="{k}">{OS[k]}</button>' for k in ks)
    panels = "".join(f'<section role="tabpanel" id="{k}" aria-labelledby="tab-{k}"><h2 style="margin-top:36px">{OS[k]}</h2>{guide(k, p)}</section>' for k in ks)
    exact = "".join(f'<li><a href="@/plugins/{q["slug"]}/install/">{e(q["name"])}</a></li>' for q in PLUGINS if files(q))
    side = "" if p else f'<h3>Exact steps</h3><p>These plugins have their own guide, with the download right there:</p><ul class="plain">{exact}</ul>'
    simple = easy("mac", p) or easy("win", p)
    lost = ("<h3>It does not show up?</h3><p>Close your music program and open it again. If the plugin is still missing, scan for plugins in the settings of your music program.</p>"
            f"<h3>Remove it</h3><p>On Windows, open Settings, choose Apps and uninstall it there. On a Mac, delete the plugin from the folders VST3 and Components in {code(PLUG)}.</p>" if simple else
            "<h3>It does not show up?</h3><p>Check that you copied the right type of file for your program, and that it sits directly in the plugin folder. Then rescan.</p><h3>Remove it</h3><p>Delete the file you copied.</p>")
    help_ = f'<p><a href="https://github.com/{e(p["repo"])}/issues">Report the problem</a> with your system and music program. This needs a free GitHub account.</p>' if p else "<p>Each plugin's page has a link for reporting a problem to its maker.</p>"
    page(path, f"{title}: Clip the System", lead, f"""
<div class="red head"{f' data-page="{p["slug"]}" data-repo="{e(p["repo"])}"' if p else ''}><h1 class="small">{e(title)}</h1><p class="lead">{e(lead)}</p></div>
<section class="band paper"><div class="in two"><div><div class="tabs" role="tablist" aria-label="Your system" hidden>{tabs}</div>{panels}</div>
<aside class="box">{side}{lost}<h3>Still stuck?</h3>{help_}</aside></div></section>""", "" if p else "install/")

# ------------------------------------------------------------------ pages
PLUGINS = load()
BY = {p["slug"]: p for p in PLUGINS}
shutil.rmtree(OUT / "plugins", ignore_errors=True)

# The example chain on the front page. It needs its own recordings in assets/audio, so it is written by hand.
DEMO = ["cyberpsychosis", "ejder", "terazi"]
def unit(slug, text, control, cls=""):
    return f"""<li class="unit {cls}" data-unit="{slug}"><div><h3><a class="rough-{slug}" href="@/plugins/{slug}/">{e(BY[slug]['name'])}</a></h3><p>{text}</p></div>{control}</li>"""
SW = lambda k: f'<button class="sw" type="button" role="switch" aria-checked="false" data-sw="{k}"><span>{BY[k]["name"]} is <span data-state>off</span></span><i aria-hidden="true"></i></button>'
waiting = [BY[s]["name"] for s in DEMO if not files(BY[s])]
dev = f' <span data-unreleased>{" and ".join(waiting)} {"are" if len(waiting) > 1 else "is"} not released yet; you are hearing development versions.</span>' if waiting else ""

page("index.html", "Clip the System: free music plugins",
     "Free synths and effects for anyone who wants to make electronic music. No account, no email, no paywall.", f"""
<div class="red"><h1 class="title" aria-label="Clip the System"><span aria-hidden="true"><b>CLIP THE</b></span><span aria-hidden="true"><b>SYSTEM</b></span></h1>
<div class="pitch"><p>Free synths and effects for anyone who wants to make electronic music. No account, no email, no paywall.</p>
<div class="get"><a class="btn" href="#plugins">Browse the plugins</a><small class="meta">New to plugins? <a href="#start">Start here</a></small></div></div></div>
<div class="wave"><button class="play" type="button" data-play aria-label="Play the demo"><svg viewBox="0 0 34 34" aria-hidden="true"><path class="a" d="M8 3v28l23-14z"/><path class="b" d="M6 4h8v26H6zM20 4h8v26h-8z"/></svg></button>
<canvas data-wave aria-hidden="true"></canvas></div>

<section class="band paper" id="plugins"><div class="in"><h2>Take what you need</h2>
<p class="lead">Instruments make sound. Effects change it. Everything here is free to download and free to use in your own music.</p>
{catalog(PLUGINS, HOME_MAX)}</div></section>

<section class="band red" id="about"><div class="in gift"><h2>A fountain by the road</h2>
<div><p>In Turkey, people have long built fountains by the road so that anyone passing can drink. A gift like that is called a <em lang="tr">hayrat</em>.</p><p>Clip the System is one for sound. Take a plugin, make something with it, pass the link on. You owe nothing.</p></div></div></section>

<section class="band black" id="demo"><div class="in rig">
<div><h2 class="rough">Hear a chain at work</h2>
<p class="lead">Plugins are made to be combined. Here is one example from the catalog: a synth, then two effects. Press play and switch the effects on and off while it runs.</p>
<p class="note" role="status" data-msg></p>
<p class="note">These are recordings of the real plugins, all set to the same loudness so you compare tone and not volume.{dev}</p></div>
<ol class="chain">
{unit("cyberpsychosis", "Plays the notes: a low, dark bass riff.", '<button class="sw" type="button" data-play><span data-playtext>Play the demo</span></button>')}
{unit("ejder", "Distorts it, so the bass cuts through on small speakers too.", SW("ejder"), "out")}
{unit("terazi", "Cleans up the result: less mud, more air.", SW("terazi"), "out")}
</ol></div></section>

<section class="band paper" id="start"><div class="in">
<h2>From download to first sound</h2>
<ol class="steps">
<li><h3>Pick a plugin</h3><p>Choose one that is ready for your computer. The file downloads directly, and there is nothing to sign up for.</p></li>
{"<li><h3>Open the file</h3><p>The installer puts everything in the right place. Your computer warns you once, and the guide shows what to click.</p></li><li><h3>Play</h3><p>Open your music program and load the plugin on a track.</p></li>" if easy("mac") and easy("win") else "<li><h3>Copy one file</h3><p>Move the plugin into the folder where music programs look for plugins. The guide shows you where that is.</p></li><li><h3>Rescan and play</h3><p>Ask your music program to scan for plugins again, then load it on a track.</p></li>"}
</ol>
<a class="btn" href="@/install/">Open the install guide</a>
</div></section>

<section class="band paper" id="questions" style="padding-top:0"><div class="in faq">
<h2>Questions</h2>
<div>
<details><summary>What is a plugin?</summary><p>An instrument or effect that runs inside a music program. You load an instrument on a track and play it with a MIDI keyboard, or draw the notes with your mouse. An effect changes a sound that is already there.</p></details>
<details><summary>What music program do I need?</summary><p>Any program that loads VST3 or Audio Unit plugins, such as Ableton Live, FL Studio, Logic Pro or REAPER. GarageBand on a Mac is free and loads Audio Units. Some plugins also come as an app that runs on its own; their page says so.</p></details>
<details><summary>Will it work on my computer?</summary><p>Each plugin lists the systems it is ready for. If yours is missing, there is no version for it yet. Nothing here runs on phones or tablets.</p></details>
<details><summary>Why does my computer show a warning?</summary><p>Apple and Microsoft show one for software that is not signed with their paid certificates. The <a href="@/install/">install guide</a> shows what to do, and each plugin's own guide lets you check that your file is the real one.</p></details>
<details><summary>Can I release and sell music I make with these?</summary><p>Yes. Your music is yours. The licenses cover the software, not your sound.</p></details>
<details><summary>Is it really free?</summary><p>Yes. There is no trial, no paid version and no account.</p></details>
</div></div></section>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="rough" x="-5%" y="-10%" width="110%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".035 .09" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="9" xChannelSelector="R" yChannelSelector="G"/></filter></svg>
""")

page("plugins/index.html", "All plugins: Clip the System", "Every free plugin on Clip the System, with what it does and which computers it runs on.",
     f'<div class="red head"><h1 class="small">All plugins</h1></div><section class="band paper" style="padding-top:clamp(28px,4vw,48px)"><div class="in">{catalog(PLUGINS)}</div></section>', "plugins/")

for p in PLUGINS:
    ready, d = bool(files(p)), f"plugins/{p['slug']}/"
    top = f'<a class="btn" data-main href="#download">Get {e(p["name"])}, free</a><small class="meta" data-getnote></small>' if ready else f'<div data-soon="{p["slug"]}"><p class="soon">Not released yet</p></div>'
    feats = "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in p["features"])
    imgs = p.get("images", [])
    first = f'<div class="shot">{shot(imgs[0], "(max-width:1300px) 94vw, 1240px", False)}</div>' if imgs else ""
    rest = "".join(f'<div class="shot">{"<p>" + e(i["caption"]) + "</p>" if i.get("caption") else ""}{shot(i, "(max-width:1300px) 94vw, 1240px")}</div>' for i in imgs[1:])
    how = f'<p><a href="@/{d if ready else ""}install/">How to install</a></p>' if ready else '<p data-howto hidden><a href="@/install/">How to install</a></p>'
    demo = '<section class="band black"><div class="in"><h2>Hear it in a chain</h2><p class="lead">It is part of the example on the front page. Switch it on and off and listen.</p><p style="margin-top:24px"><a class="btn" href="@/#demo">Open the demo</a></p></div></section>' if p["slug"] in DEMO else ""
    others = [q for q in PLUGINS if q is not p][:3]
    also = f'<section class="band paper"><div class="in"><h2>More from the catalog</h2><div class="cards">{"".join(map(card, others))}</div><p style="margin-top:28px"><a class="btn" href="@/plugins/">All plugins</a></p></div></section>' if others else ""
    page(d + "index.html", f"{p['name']}: free {p['type'][0].lower() + p['type'][1:]}", p["intro"], f"""
<div class="red head" data-page="{p['slug']}" data-repo="{e(p['repo'])}"><h1>{e(p['name'])}</h1><div class="pitch" style="padding:clamp(20px,3vw,36px) 0 0"><p>{e(p['intro'])}</p><div class="get">{top}</div></div></div>
{first}<section class="band paper"><div class="in two"><div><h2>What it does</h2><dl class="feat">{feats}</dl></div>
<aside class="box" id="download"><h3>Download</h3>{downloads(p)}{''.join(f'<p>{e(n)}</p>' for n in p.get('notes', []))}{how}
<h3>About</h3><p>Made by {e(p['maker'])}. {e(p['license'])}.</p><ul class="plain"><li><a href="https://github.com/{e(p['repo'])}">Source code</a></li><li><a href="https://github.com/{e(p['repo'])}/issues">Report a problem</a></li></ul>
{f'<p class="meta">{e(p["notice"])}</p>' if p.get('notice') else ''}</aside></div></section>{rest}{demo}{also}""")
    if ready:
        install(d + "install/index.html", f"Install {p['name']}", "Download it, open it, install it. No technical knowledge needed." if easy("mac", p) and easy("win", p) else "It takes a few minutes, and every line you need is here to copy.", p)

install("install/index.html", "Install a plugin", "The steps are the same for every plugin: download it, open it, install it." if easy("mac") and easy("win") else "The steps are the same for every plugin: download it, copy one file, then rescan.")
page("404.html", "Page not found: Clip the System", "This page does not exist.", '<div class="red head"><h1 class="small">Nothing here</h1><p class="lead">This page does not exist.</p><p style="margin-top:24px"><a class="btn" href="@/plugins/">See all plugins</a></p></div>')
print(f"{len(PLUGINS)} plugins, {sum(bool(files(p)) for p in PLUGINS)} ready to download, {len(list(OUT.rglob('*.html')))} pages")
