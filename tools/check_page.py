"""CV 페이지 점검: 파일 글, 꼴, 탭, 바로가기 표시, 인쇄, Theme 판, 자동 반영 규칙을 한 번에 본다(CV_갱신절차.md 6절).

사용법
  python3 tools/check_page.py                        # 저장소의 index.html, 모든 묶음(live 와 pdf 는 아래 선택을 줄 때만)
  python3 tools/check_page.py --html <파일>           # 다른 파일(원본 페이지에 올릴 파일 등)
  python3 tools/check_page.py --local-fonts          # 글꼴 주소에 닿지 않는 작업 공간에서(먼저 python3 tools/webfonts.py 로 글꼴을 받아 둠)
  python3 tools/check_page.py --only static,theme    # 묶음을 골라서: static, look, tabs, marks, print, theme, sync, live, pdf
  python3 tools/check_page.py --status <경로> --entries <경로>   # 받아 둔 _paper_status.json, _cv_entries.json 사본으로 실시간 목록이 정적 목록과 같은지도 봄(live)
  python3 tools/check_page.py --pdf                  # PDF 도 찍어 쪽수, 글꼴, 꼬리말을 봄(pip install pypdf)
  python3 tools/check_page.py --shots <폴더>          # 화면 그림 몇 장을 남김
  python3 tools/check_page.py -q                     # 틀린 줄과 마지막 줄만 보임

필요한 것: pip install playwright, 컴퓨터의 Chrome(환경 변수 CHROME_PATH 로 다른 실행 파일을 쓸 수 있음)

규칙
  - 기대값은 내용이 아니라 꼴에서 온다: 절, 항목 수, 탭 구성은 페이지에서 읽어 서로 맞는지 본다, CV 내용을 고쳐도 이 점검을 고칠 일이 없게
  - 색은 index.html 의 테마 여섯 줄에서 읽는다, Theme 판으로 색을 바꿔도 점검이 그대로 통한다
  - 꼴을 일부러 바꾸면(글꼴, 굵기, 판의 안내 글 등) 이 파일의 해당 줄을 같이 고친다
  - 비공개 자료(논문 상태 기록, CV 반영 기록)는 저장소에 넣지 않는다, live 묶음은 받아 둔 사본의 경로를 줄 때만 돈다
  - Theme 판과 실시간 목록은 window.claude 를 흉내 낸 것으로 본다, 실제 Claude 화면과 실제 Dropbox 는 건드리지 않는다
"""
import argparse
import datetime as dt
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile

import apply_theme
import build_working_papers
import dropbox_sync
import sync_body
import webfonts

ROOT = pathlib.Path(__file__).resolve().parent.parent
GROUPS = ["static", "look", "tabs", "marks", "print", "theme", "sync", "live", "pdf"]
PHONES = [(360, 780), (375, 667), (390, 844), (412, 915), (430, 932)]
WIDTHS = [560, 700, 881, 900, 1000, 1040, 1100, 1280]
SPARE = 9.5  # 이름 줄, 탭 줄, 바로가기 줄에 남겨 둘 폭(px), 10px 안팎(CV_갱신절차.md 10절)

fails, errors, quiet = [], [], False


def expect(name, cond, detail=""):
    if not cond:
        fails.append(name)
    if not cond or not quiet:
        print(("ok   " if cond else "FAIL ") + name + (f"  {detail}" if detail and not cond else ""))


def note(text):
    if not quiet:
        print("     " + text)


def rgb(colour):
    return "rgb(%d, %d, %d)" % (int(colour[1:3], 16), int(colour[3:5], 16), int(colour[5:7], 16))


# ---------------------------------------------------------------- 화면에서 읽는 것
CS = """(sel) => { const e = document.querySelector(sel); if (!e) return null; const c = getComputedStyle(e);
  return {ff: c.fontFamily, fs: c.fontSize, fw: c.fontWeight, fst: c.fontStyle, caps: c.fontVariantCaps, color: c.color,
          deco: c.textDecorationLine, bg: c.backgroundColor, display: c.display}; }"""
VISIBLE = "() => Array.from(document.querySelectorAll('.main > .section')).filter(s => getComputedStyle(s).display !== 'none').map(s => s.id)"
SUBLINKS = """() => getComputedStyle(document.getElementById('nav')).display === 'none' ? [] :
  Array.from(document.querySelectorAll('#nav a')).filter(a => getComputedStyle(a).display !== 'none').map(a => a.getAttribute('href').slice(1))"""
ACTIVE = "() => Array.from(document.querySelectorAll('#nav a.active')).filter(a => getComputedStyle(a).display !== 'none').map(a => a.getAttribute('href').slice(1))"
FIT = """() => { const t = document.getElementById('tabs'), n = document.getElementById('nav');
  function spare(c) { if (getComputedStyle(c).display === 'none') return null;
    const kids = Array.from(c.children).filter(a => getComputedStyle(a).display !== 'none'); if (!kids.length) return null;
    return Math.round((c.clientWidth - (kids[kids.length - 1].getBoundingClientRect().right - kids[0].getBoundingClientRect().left)) * 10) / 10; }
  const name = document.querySelector('.name'); let nameSpare = null, nameLines = null;
  if (name && name.getClientRects().length) { const r = document.createRange(); r.selectNodeContents(name);
    nameSpare = Math.round((name.getBoundingClientRect().width - r.getBoundingClientRect().width) * 10) / 10;
    nameLines = Math.round(name.getBoundingClientRect().height / parseFloat(getComputedStyle(name).lineHeight)); }
  return {over: document.documentElement.scrollWidth - innerWidth, tabs: t.scrollWidth - t.clientWidth, nav: n.scrollWidth - n.clientWidth,
          tabsSpare: spare(t), navSpare: spare(n), nameSpare: nameSpare, nameLines: nameLines, height: document.documentElement.scrollHeight}; }"""
COLOURS = """() => { const seen = {}; const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (w.nextNode()) { const n = w.currentNode; if (!n.nodeValue.trim()) continue; const e = n.parentElement;
    if (!e || e.closest('script,style') || !e.getClientRects().length) continue; const c = getComputedStyle(e).color; seen[c] = (seen[c] || 0) + 1; }
  return Object.keys(seen); }"""
LIST = """(id) => Array.from(document.querySelectorAll('#' + id + ' .ledger > *')).map(e => e.classList.contains('group') ? 'G:' + e.textContent :
  [e.querySelector('.y').textContent, e.querySelector('.t').textContent, (e.querySelector('.auth') || {}).textContent || '', (e.querySelector('.meta') || {}).textContent || ''].join(' | '))"""
OVERRIDES = "() => ['l-bg','l-ink','l-accent','d-bg','d-ink','d-accent'].map(k => document.documentElement.style.getPropertyValue('--' + k))"
PANEL = """() => { const t = document.getElementById('theme'), keys = ['l-bg','l-ink','l-accent','d-bg','d-ink','d-accent'];
  return {hidden: getComputedStyle(t).display === 'none', open: t.open,
    outs: keys.map(k => document.getElementById('th-' + k + '-out').textContent), inputs: keys.map(k => document.getElementById('th-' + k).value.toUpperCase()),
    save: !document.getElementById('th-save').disabled, revert: !document.getElementById('th-revert').disabled,
    status: document.getElementById('th-status').textContent, lnote: document.getElementById('th-l-note').textContent, dnote: document.getElementById('th-d-note').textContent,
    bg: getComputedStyle(document.body).backgroundColor, ink: getComputedStyle(document.body).color, link: getComputedStyle(document.querySelector('.links a')).color,
    theme: document.documentElement.getAttribute('data-theme'),
    pressed: Array.from(t.querySelectorAll('[data-view]')).filter(b => b.getAttribute('aria-pressed') === 'true').map(b => b.getAttribute('data-view'))}; }"""
PICK = "([k, v]) => { const e = document.getElementById('th-' + k); e.value = v.toLowerCase(); e.dispatchEvent(new Event('input', {bubbles: true})); }"

# window.claude 를 흉내 낸 것: 자료 저장소(db)와 커넥터(mcp), 기록은 window.__sets(저장), window.__calls(커넥터 부름)에 남는다
FAKE = """
window.__sets = []; window.__calls = []; window.__subs = 0; window.__fail = OPTS.fail || null;
(function () {
  var stored = OPTS.stored, listeners = [];
  function clone(x) { return x === undefined ? undefined : JSON.parse(JSON.stringify(x)); }
  function snap() { var d = stored; return { id: 'theme', exists: !!d, data: function () { return d ? clone(d) : undefined; }, metadata: { fromCache: false, hasPendingWrites: false } }; }
  function tell() { listeners.forEach(function (f) { f(snap()); }); }
  var ref = { id: 'theme', path: 'settings/theme',
    get: function () { return Promise.resolve(snap()); },
    set: function (data) { window.__sets.push(clone(data));
      if (OPTS.reject) return Promise.reject({ code: 'invalid_argument', message: 'no' });
      stored = clone(data); setTimeout(tell, 20); return Promise.resolve(); },
    onSnapshot: function (next) { window.__subs++; listeners.push(next); setTimeout(function () { next(snap()); }, 40); return function () {}; } };
  var db = { doc: function (p) { window.__path = p; return ref; }, collection: function () { throw new Error('unused'); } };
  var files = OPTS.files || {};
  function answer(input) { return { content: [], payload: { text: files[input.id] } }; }
  var mcp = {
    callTool: function (server, tool, input) {
      window.__calls.push({ server: server, tool: tool, input: clone(input) });
      if (tool === 'fetch') return files[input.id] ? Promise.resolve(answer(input)) : Promise.reject({ code: 'tool_error', message: 'no such file in this test' });
      if (window.__fail) return Promise.reject(window.__fail);
      return new Promise(function (ok) { setTimeout(function () { ok({ content: [], payload: { file: { name: String(input.path).split('/').pop() } } }); }, 30); });
    },
    watchTool: function (server, tool, input, handler) {
      window.__calls.push({ server: server, tool: tool, input: clone(input), watch: true });
      setTimeout(function () { handler(files[input.id] ? { type: 'data', result: answer(input) } : { type: 'error', error: { code: 'tool_error', message: 'no such file in this test' } }); }, 30);
      return function () {};
    },
    listTools: function () { return Promise.resolve({ servers: [] }); }
  };
  window.claude = { use: function (what) { return Promise.resolve(what === 'db' && OPTS.db ? db : what === 'mcp' && OPTS.mcp ? mcp : null); } };
  window.__remote = function (d) { stored = d; tell(); };
})();
"""


def fake(stored=None, db=True, mcp=True, reject=False, fail=None, files=None):
    opts = {"stored": stored, "db": db, "mcp": mcp, "reject": reject, "fail": fail, "files": files or {}}
    return "var OPTS = " + json.dumps(opts).replace("<", "\\u003c") + ";" + FAKE


class Screen:
    """Chrome 한 벌과 그 안의 화면들."""

    def __init__(self, p, url, local_fonts, shots):
        exe = os.environ.get("CHROME_PATH")
        args = ["--disable-background-networking", "--disable-sync", "--no-first-run", "--no-default-browser-check"]  # Chrome 이 제 볼일로 바깥에 닿지 않게
        args += ["--no-sandbox"] if hasattr(os, "geteuid") and os.geteuid() == 0 else []
        self.browser = p.chromium.launch(executable_path=exe, args=args) if exe else p.chromium.launch(channel="chrome", args=args)
        self.url, self.local_fonts, self.shots = url, local_fonts, shots

    def open(self, w, h, scheme="light", hash_="", init=None, media=None, wait=350):
        ctx = self.browser.new_context(viewport={"width": w, "height": h}, color_scheme=scheme)
        pg = ctx.new_page()
        if init:
            pg.add_init_script(init)
        pg.on("pageerror", lambda e: errors.append(str(e)))
        pg.on("console", lambda m: errors.append("console: " + m.text) if m.type == "error" and "net::" not in m.text and "Failed to load resource" not in m.text else None)
        if self.local_fonts:
            webfonts.route(pg)
        pg.goto(self.url + hash_, wait_until="load")
        if media:
            pg.emulate_media(media=media, color_scheme=scheme)
        pg.evaluate("document.fonts.ready.then(() => true)")
        pg.wait_for_timeout(wait)
        return ctx, pg

    def shot(self, pg, name, full=False):
        if self.shots:
            pathlib.Path(self.shots).mkdir(parents=True, exist_ok=True)
            pg.screenshot(path=str(pathlib.Path(self.shots) / f"{name}.png"), full_page=full)


# ---------------------------------------------------------------- static: 파일 글
def check_static(src, theme):
    expect("static: one doctype at the top", src.lstrip().lower().startswith("<!doctype html>") and src.lower().count("<!doctype") == 1)
    if sync_body.START in src or sync_body.END in src:
        expect("static: body markers once each, in order", src.count(sync_body.START) == 1 and src.count(sync_body.END) == 1 and src.index(sync_body.START) < src.index(sync_body.END))
    else:
        note("본문 표시(CV-BODY)가 없는 파일: 원본 페이지 파일로 보고 표시 점검은 건너뜀")
    expect("static: one title and one search description", src.count("<title>Hyeongjin Kim</title>") == 1 and src.count('<meta name="claude:search"') == 1)
    for name, rx in (("Working Papers section", build_working_papers.SECTION_RE), ("Work in Progress section", build_working_papers.WIP_RE),
                     ("Working Papers sub-link", build_working_papers.NAV_WP_RE), ("Work in Progress sub-link", build_working_papers.NAV_WIP_RE),
                     ("Last updated line", build_working_papers.UPDATED_RE), ("Last updated line (body sync)", sync_body.UPDATED_RE)):
        n = len(rx.findall(src))
        expect(f"static: the sync tools find the {name} once", n == 1, f"{n} matches")
    expect("static: sub-links for the two generated sections keep their plain form",
           '<a href="#working-papers"><span class="n"></span>Working Papers</a>' in src and '<a href="#work-in-progress"' in src)
    expect("static: six theme colours, each written once", theme is not None)
    if theme:
        low = apply_theme.low_contrast(theme)
        expect(f"static: text and accent contrast at least {apply_theme.MIN_CONTRAST}", not low, "; ".join(low))
    faces = re.findall(r"@font-face \{ font-family: '([^']+)'; font-style: (\w+); font-weight: (\d+); font-display: swap; src: url\('([^']+)'\) format\('woff2'\); \}", src)
    expect("static: five font faces (Computer Modern roman, italic, bold, bold italic, typewriter)",
           [(f[0], f[1], f[2]) for f in faces] == [("Computer Modern", "normal", "400"), ("Computer Modern", "italic", "400"), ("Computer Modern", "normal", "700"),
                                                   ("Computer Modern", "italic", "700"), ("Computer Modern Typewriter", "normal", "400")], str([f[:3] for f in faces]))
    known = []
    for f in faces:
        m = re.fullmatch(re.escape(webfonts.JSDELIVR) + r"((?:@[^/@]+/)?[^/@]+)@([^/]+)/.+\.woff2", f[3])
        known.append(bool(m) and webfonts.PACKAGES.get(m.group(1)) == m.group(2))
    expect("static: font files pinned to the versions listed in tools/webfonts.py", bool(faces) and all(known), str([f[3] for f in faces]))
    preloads = set(re.findall(r'<link rel="preload" as="font" type="font/woff2" crossorigin href="([^"]+)">', src))
    expect("static: preloaded fonts are among the declared faces", bool(preloads) and preloads <= {f[3] for f in faces}, str(preloads))
    expect("static: Korean font link", src.count(f'<link rel="stylesheet" href="{webfonts.GOOGLE_CSS}&display=swap">') == 1)
    expect("static: running foot drawn by the page (@page margin boxes)", "@bottom-left { content:" in src and '@bottom-right { content: counter(page) " / " counter(pages);' in src)
    folder = re.findall(r"var FOLDER = '([^']+)';", src)
    minimum = re.findall(r"var MIN_CONTRAST = ([\d.]+);", src)
    expect("static: Theme panel writes requests where the sync job reads them", folder == [dropbox_sync.THEME_DIR], str(folder))
    expect("static: Theme panel and tools use the same contrast floor", [float(x) for x in minimum] == [apply_theme.MIN_CONTRAST], str(minimum))
    expect("static: no tokens of the earlier designs", not any(k in src for k in ("Newsreader", "Source Sans", "IBM Plex", "--muted", "--faint", "--surface", "--accent-ink", "--focus")))


# ---------------------------------------------------------------- look: 공개 페이지의 꼴
def check_look(sc, theme, tabs):
    light, dark = theme["light"], theme["dark"]
    ctx, pg = sc.open(1280, 860, "light", "#" + tabs[1][1][0] if len(tabs) > 1 else "")
    loaded = set(pg.evaluate("Array.from(document.fonts).filter(f => f.status === 'loaded').map(f => f.family.replace(/['\"]/g, '') + ' ' + f.weight + ' ' + f.style)"))
    want = {"Computer Modern 400 normal", "Computer Modern 400 italic", "Computer Modern 700 normal", "Computer Modern Typewriter 400 normal", "Nanum Myeongjo 400 normal"}
    expect("look: web fonts loaded" + ("" if sc.local_fonts else " (if this fails without network, use --local-fonts)"), want <= loaded, str(sorted(want - loaded)))
    body = pg.evaluate(CS, "body")
    expect("look: body in Computer Modern, 18px, regular", body["ff"].startswith('"Computer Modern"') and body["fs"] == "18px" and body["fw"] == "400", str(body))
    h2 = pg.evaluate(CS, "#publications h2")
    expect("look: section headings bold", h2["fw"] == "700" and h2["ff"].startswith('"Computer Modern"'), str(h2))
    t = pg.evaluate(CS, "#publications .t")
    expect("look: row titles regular weight", t["fw"] == "400", str(t))
    me, auth = pg.evaluate(CS, "#publications .auth .me"), pg.evaluate(CS, "#publications .auth")
    expect("look: own name in author lines is not bold", bool(me) and me["fw"] == auth["fw"] == "400" and me["color"] == auth["color"], str(me))
    expect("look: journal names italic", pg.evaluate(CS, "#publications .meta em")["fst"] == "italic")
    ko = pg.evaluate(CS, "#publications .ko")
    expect("look: Korean lines use Computer Modern for digits, then Nanum Myeongjo", ko["ff"].startswith('"Computer Modern"') and '"Nanum Myeongjo"' in ko["ff"], str(ko))
    doi, doia = pg.evaluate(CS, "#publications .doi"), pg.evaluate(CS, "#publications .doi a")
    expect("look: DOI in typewriter, underlined, in the accent colour", doi["ff"].startswith('"Computer Modern Typewriter"') and doia["deco"] == "underline" and doia["color"] == rgb(light["accent"]), str(doia))
    tab = pg.evaluate(CS, '#tabs a[aria-current="page"]')
    expect("look: tabs in small capitals", tab["caps"] == "small-caps" and tab["deco"] == "none", str(tab))
    marks = pg.evaluate("() => Array.from(document.querySelectorAll('#tabs a')).map(a => [a.getAttribute('aria-current') === 'page', getComputedStyle(a).boxShadow !== 'none'])")
    expect("look: a line under the tab in view only", all(m[0] == m[1] for m in marks) and sum(m[0] for m in marks) == 1, str(marks))
    nav = pg.evaluate(CS, "#nav a.active")
    expect("look: sub-link in view is italic and underlined", bool(nav) and nav["fst"] == "italic" and nav["deco"] == "underline", str(nav))
    copy = pg.evaluate(CS, ".copy")
    expect("look: buttons in small capitals", copy["caps"] == "small-caps", str(copy))
    expect("look: contact values in typewriter", pg.evaluate(CS, ".contact .val")["ff"].startswith('"Computer Modern Typewriter"'))
    used = pg.evaluate("() => { const c = getComputedStyle(document.body); return [c.backgroundColor, c.color]; }")
    expect("look: light screen uses the light background and text colours", used == [rgb(light["bg"]), rgb(light["ink"])], str(used))
    base = pg.evaluate("""() => { const r = document.querySelector('#publications .row'); const y = r.querySelector('.y'), t = r.querySelector('.t');
      function baseline(el) { const s = document.createElement('span'); s.style.cssText = 'display:inline-block;width:0;height:0'; el.insertBefore(s, el.firstChild); const b = s.getBoundingClientRect().bottom; s.remove(); return b; }
      return [baseline(y), baseline(t)]; }""")
    expect("look: year and title share a baseline", abs(base[0] - base[1]) < 0.6, str(base))
    expect("look: Theme panel hidden on the public page, no colours overridden", pg.evaluate(PANEL)["hidden"] and pg.evaluate(OVERRIDES) == [""] * 6)
    sc.shot(pg, "look_wide_light")
    ctx.close()

    ctx, pg = sc.open(1280, 860, "dark", "#about")
    used = pg.evaluate("() => { const c = getComputedStyle(document.body); return [c.backgroundColor, c.color]; }")
    expect("look: dark screen uses the dark background and text colours", used == [rgb(dark["bg"]), rgb(dark["ink"])], str(used))
    sc.shot(pg, "look_wide_dark")
    ctx.close()
    for attr, system, want in (("dark", "light", dark["bg"]), ("light", "dark", light["bg"])):
        ctx, pg = sc.open(1280, 860, system, "#about")
        pg.evaluate(f"document.documentElement.setAttribute('data-theme', '{attr}')")
        expect(f"look: data-theme={attr} wins over the system setting", pg.evaluate("getComputedStyle(document.body).backgroundColor") == rgb(want))
        ctx.close()

    # 보이는 글자의 색은 글자색과 강조색뿐이다(흐린 글자색을 두지 않음)
    for scheme, colours in (("light", light), ("dark", dark)):
        allowed = {rgb(colours["ink"]), rgb(colours["accent"])}
        ctx, pg = sc.open(1280, 860, scheme, "#about")
        for name, sections in tabs:
            pg.click(f'#tabs a[data-tab="{name}"]')
            pg.wait_for_timeout(150)
            seen = set(pg.evaluate(COLOURS))
            expect(f"look: {scheme} {name}: text only in the text and accent colours", bool(seen) and seen <= allowed, str(sorted(seen - allowed)))
        ctx.close()

    # 넘침과 남는 폭
    least = {"tabsSpare": 9999, "navSpare": 9999, "nameSpare": 9999}
    for w, h in PHONES + [(w, 800) for w in WIDTHS]:
        ctx, pg = sc.open(w, h, "light", "#about", wait=250)
        for name, sections in tabs:
            pg.click(f'#tabs a[data-tab="{name}"]')
            pg.wait_for_timeout(120)
            f = pg.evaluate(FIT)
            expect(f"look: {w}px {name}: nothing runs past the edge", f["over"] <= 0 and f["tabs"] <= 0 and f["nav"] <= 0, str(f))
            for key in least:
                if f[key] is not None:
                    least[key] = min(least[key], f[key])
            if f["nameLines"] is not None:
                expect(f"look: {w}px {name}: name on one line", f["nameLines"] == 1, str(f))
            if (w, h) == (390, 844):
                note(f"390x844 {name}: {f['height']}px ({f['height'] / h:.1f} screens)")
        if (w, h) == (390, 844):
            sc.shot(pg, "look_phone", full=False)
        ctx.close()
    expect(f"look: spare width of about 10px or more on the name line, the tab line and the sub-links", min(least.values()) >= SPARE, str(least))
    note(f"가장 적게 남는 폭: 이름 {least['nameSpare']}px, 탭 줄 {least['tabsSpare']}px, 바로가기 {least['navSpare']}px")


# ---------------------------------------------------------------- tabs: 탭과 절
def read_tabs(sc):
    """탭 이름과 그 탭에서 보이는 절(페이지에서 읽음)."""
    ctx, pg = sc.open(1280, 860, "light", "", wait=250)
    tabs = []
    for name in pg.evaluate("Array.from(document.querySelectorAll('#tabs a[data-tab]')).map(a => a.getAttribute('data-tab'))"):
        pg.click(f'#tabs a[data-tab="{name}"]')
        pg.wait_for_timeout(120)
        tabs.append((name, pg.evaluate(VISIBLE)))
    ctx.close()
    return tabs


def check_tabs(sc, tabs):
    ctx, pg = sc.open(1280, 860, "light", "", wait=250)
    every = pg.evaluate("Array.from(document.querySelectorAll('.main > .section')).filter(s => !s.hidden).map(s => s.id)")
    shown = [s for _, sections in tabs for s in sections]
    expect("tabs: four tabs, none empty", len(tabs) == 4 and all(sections for _, sections in tabs), str(tabs))
    expect("tabs: every section sits in exactly one tab", sorted(shown) == sorted(every) and len(set(shown)) == len(shown), str(sorted(set(every) ^ set(shown))))
    for name, sections in tabs:
        pg.click(f'#tabs a[data-tab="{name}"]')
        pg.wait_for_timeout(120)
        sub = pg.evaluate(SUBLINKS)
        expect(f"tabs: {name}: sub-links name its sections in order" if len(sections) > 1 else f"tabs: {name}: no sub-links for a single section",
               sub == (sections if len(sections) > 1 else []), f"{sub} vs {sections}")
    counts = pg.evaluate("""() => Array.from(document.querySelectorAll('.main > .section')).filter(s => !s.hidden && s.querySelector('h2 .count'))
      .map(s => [s.id, s.querySelector('h2 .count').textContent, s.querySelectorAll('.ledger .row').length])""")
    bad = [c for c in counts if not re.match(r"\d+", c[1]) or int(re.match(r"\d+", c[1]).group()) != c[2]]
    expect("tabs: the number beside a section title equals its rows", bool(counts) and not bad, str(bad))
    links = pg.evaluate("Array.from(document.querySelectorAll('.links a')).map(a => [a.textContent, a.href, a.target])")
    expect("tabs: PDF and ORCID buttons open in a new window", len(links) == 2 and links[0][1].endswith("/releases/download/cv-pdf/Hyeongjin_Kim_CV.pdf")
           and links[1][1].startswith("https://orcid.org/") and all(l[2] == "_blank" for l in links), str(links))
    wp = pg.evaluate(LIST, "working-papers")
    groups = [x for x in wp if x.startswith("G:")]
    rows = [x.split(" | ") for x in wp if not x.startswith("G:")]
    expect("tabs: Working Papers groups are Selected then Other working papers, or none", groups in ([], ["G:" + build_working_papers.GROUP_FEATURED, "G:" + build_working_papers.GROUP_OTHER]), str(groups))
    expect("tabs: no journal named for Submitted and Under review", all(r[3] == "" for r in rows if r[0] in ("Submitted", "Under review")))
    expect("tabs: Working Papers carries the drafts-on-request note", pg.evaluate("!!document.querySelector('#working-papers .note a[href^=\"mailto:\"]')"))
    ctx.close()
    # 주소 끝의 절 이름과 탭 이름
    for name, sections in tabs:
        for target in [name] + sections:
            ctx, pg = sc.open(1280, 860, "light", "#" + target, wait=450)
            got = pg.evaluate("document.documentElement.getAttribute('data-tab')")
            expect(f"tabs: address #{target} opens the {name} tab", got == name and (target == name or target in pg.evaluate(VISIBLE)), str(got))
            ctx.close()


# ---------------------------------------------------------------- marks: 바로가기의 지금 보는 절 표시
def check_marks(sc, tabs):
    for w, h in ((1280, 800), (1280, 1400), (390, 844)):
        ctx, pg = sc.open(w, h, "light", "", wait=300)
        for name, sections in tabs:
            if len(sections) < 2:
                continue
            pg.click(f'#tabs a[data-tab="{name}"]')
            pg.wait_for_timeout(500)
            expect(f"marks: {w}x{h} {name}: starts at its first section", pg.evaluate(ACTIVE) == sections[:1], str(pg.evaluate(ACTIVE)))
            pg.evaluate("window.scrollTo({top: document.documentElement.scrollHeight, behavior: 'instant'})")
            pg.wait_for_timeout(600)
            expect(f"marks: {w}x{h} {name}: the end of the page marks its last section", pg.evaluate(ACTIVE) == sections[-1:], str(pg.evaluate(ACTIVE)))
            pg.evaluate("window.scrollTo({top: 0, behavior: 'instant'})")
            pg.wait_for_timeout(600)
            expect(f"marks: {w}x{h} {name}: back at the top marks the first again", pg.evaluate(ACTIVE) == sections[:1], str(pg.evaluate(ACTIVE)))
            for s in sections:
                pg.click(f'#nav a[href="#{s}"]')
                pg.wait_for_timeout(1100)
                top = pg.evaluate(f"Math.round(document.getElementById('{s}').getBoundingClientRect().top)")
                active = pg.evaluate(ACTIVE)
                expect(f"marks: {w}x{h} {name}: after choosing {s} it is on screen and one sub-link is marked", len(active) == 1 and -2 <= top < h, f"top {top}, marked {active}")
            expect(f"marks: {w}x{h} {name}: choosing the last sub-link marks it", pg.evaluate(ACTIVE) == sections[-1:], str(pg.evaluate(ACTIVE)))
        ctx.close()
        for name, sections in tabs:
            if len(sections) < 2:
                continue
            ctx, pg = sc.open(w, h, "light", "#" + sections[-1], wait=1900)
            expect(f"marks: {w}x{h} address #{sections[-1]} marks it", pg.evaluate(ACTIVE) == sections[-1:], str(pg.evaluate(ACTIVE)))
            ctx.close()


# ---------------------------------------------------------------- print: 인쇄와 PDF 의 꼴
def check_print(sc, theme, tabs):
    ctx, pg = sc.open(1280, 860, "dark", "#about", media="print")
    pr = pg.evaluate("""() => ({bg: getComputedStyle(document.body).backgroundColor, ink: getComputedStyle(document.body).color,
      deco: getComputedStyle(document.querySelector('.doi a')).textDecorationLine, zoom: getComputedStyle(document.querySelector('.page')).zoom,
      only: getComputedStyle(document.querySelector('.print-only')).display, onlyFont: getComputedStyle(document.querySelector('.print-only')).fontFamily.split(',')[0],
      links: getComputedStyle(document.querySelector('.links')).display, tabbar: getComputedStyle(document.getElementById('tabbar')).display,
      copy: getComputedStyle(document.querySelector('.copy')).display, panel: getComputedStyle(document.getElementById('theme')).display})""")
    expect("print: light text colour on white even from a dark screen", pr["bg"] == "rgb(255, 255, 255)" and pr["ink"] == rgb(theme["light"]["ink"]), str(pr))
    expect("print: links not underlined, 0.74 scale", pr["deco"] == "none" and pr["zoom"] == "0.74", str(pr))
    expect("print: tabs, buttons and the Theme panel hidden, web address line shown in typewriter",
           pr["links"] == pr["tabbar"] == pr["copy"] == pr["panel"] == "none" and pr["only"] == "block" and "Typewriter" in pr["onlyFont"], str(pr))
    every = sum(len(sections) for _, sections in tabs)
    expect("print: all sections of all tabs shown", len(pg.evaluate(VISIBLE)) == every, f"{len(pg.evaluate(VISIBLE))} of {every}")
    ctx.close()


# ---------------------------------------------------------------- theme: Theme 판(원본 페이지 전용)
def as_list(theme):
    return [theme[scheme][part] for scheme, part, _ in apply_theme.KEYS]


def as_theme(values):
    theme = {"light": {}, "dark": {}}
    for (scheme, part, _), v in zip(apply_theme.KEYS, values):
        theme[scheme][part] = v
    return theme


def check_theme(sc, theme):
    base = as_list(theme)
    # 시험에 쓰는 색: 파일의 색과 다르고 대비가 넉넉한 두 벌
    navy = ["#F6F7F9", "#171B24", "#1F3F8A", "#131620", "#E8EAF0", "#A3B8F2"]
    brick = ["#F8F6F4", "#1D1A19", "#8C3222", "#171616", "#ECE8E4", "#E59C86"]
    other = navy if base != navy else brick
    third = brick if other == navy and base != brick else ["#FFFFFF", "#000000", "#0B4F6C", "#101010", "#F2F2F2", "#9AD1E3"]
    pick_accent = "#1F3F8A" if base[2] != "#1F3F8A" else "#8C3222"
    pick_bg = "#FFFFFF" if base[0] != "#FFFFFF" else "#FAFAF7"
    sent = "Saved. The public page and the PDF take these colours at their next sync"

    def started(init=None, scheme="light", w=1280, h=900):
        return sc.open(w, h, scheme, "#about", init=init)

    ctx, pg = started()
    st = pg.evaluate(PANEL)
    expect("theme: public page: panel hidden, nothing overridden", st["hidden"] and pg.evaluate(OVERRIDES) == [""] * 6 and st["bg"] == rgb(base[0]), str(st))
    ctx.close()
    ctx, pg = started(fake(db=False))
    expect("theme: no data store: panel stays hidden", pg.evaluate(PANEL)["hidden"])
    ctx.close()

    # 저장된 테마가 없는 원본 페이지
    ctx, pg = started(fake())
    st = pg.evaluate(PANEL)
    expect("theme: master: panel shown, closed, filled with the colours of the file", (not st["hidden"]) and st["open"] is False and st["inputs"] == base and st["outs"] == base, str(st))
    expect("theme: master: nothing to save yet", not st["save"] and not st["revert"] and st["status"] == "Using the colours of the public page.", st["status"])
    expect("theme: master: contrast shown for both screens", st["lnote"].startswith("Contrast: text ") and "too low" not in st["lnote"] + st["dnote"], st["lnote"] + " | " + st["dnote"])
    expect("theme: master: reads settings/theme once", pg.evaluate("[window.__path, window.__subs]") == ["settings/theme", 1])
    pg.evaluate("document.getElementById('theme').open = true")
    pg.evaluate(PICK, ["l-accent", pick_accent])
    pg.evaluate(PICK, ["l-bg", pick_bg])
    st = pg.evaluate(PANEL)
    expect("theme: pick: shown at once", st["bg"] == rgb(pick_bg) and st["link"] == rgb(pick_accent) and st["ink"] == rgb(base[1]), str(st))
    expect("theme: pick: only the changed colours are overridden", pg.evaluate(OVERRIDES) == [pick_bg, "", pick_accent, "", "", ""], str(pg.evaluate(OVERRIDES)))
    expect("theme: pick: Save and Revert offered", st["save"] and st["revert"] and st["status"] == "Not saved yet.", st["status"])
    pg.evaluate(PICK, ["l-ink", pick_bg])
    st = pg.evaluate(PANEL)
    expect("theme: too little contrast: said so and Save is off", "too low" in st["lnote"] and not st["save"] and st["status"] == "Not saved. The contrast is too low to save.", st["lnote"] + " | " + st["status"])
    pg.evaluate(PICK, ["l-ink", base[1]])
    pg.click("#th-save")
    pg.wait_for_function("() => window.__sets.length >= 2", timeout=5000)
    pg.wait_for_timeout(120)
    sets, calls, st = pg.evaluate("window.__sets"), [c for c in pg.evaluate("window.__calls") if c["tool"] != "fetch"], pg.evaluate(PANEL)
    want = as_theme([pick_bg, base[1], pick_accent] + base[3:])
    expect("theme: save: the six colours go to the data store first, marked as not passed on", sets[0]["light"] == want["light"] and sets[0]["dark"] == want["dark"] and sets[0]["request"] is None
           and sets[0]["savedAt"].startswith("20"), str(sets[0]))
    path_ok = len(calls) == 1 and calls[0]["server"] == "Dropbox" and calls[0]["tool"] == "create_file" and re.fullmatch(re.escape(dropbox_sync.THEME_DIR) + r"/theme_\d{6}_\d{6}\.json", calls[0]["input"].get("path", ""))
    expect("theme: save: one new request file in the Dropbox folder the sync job reads", bool(path_ok) and sorted(calls[0]["input"]) == ["content", "path"], str(calls))
    if path_ok:
        name = calls[0]["input"]["path"].rsplit("/", 1)[1]
        body = json.loads(calls[0]["input"]["content"])
        expect("theme: save: the request holds the same colours and the sync job accepts it", body == {"light": want["light"], "dark": want["dark"], "savedAt": sets[0]["savedAt"]}
               and dropbox_sync.THEME_NAME.fullmatch(name) and len(calls[0]["input"]["content"].encode()) <= dropbox_sync.THEME_MAX_BYTES
               and apply_theme.check(body) == want and not apply_theme.low_contrast(want), str(body))
        seoul = dt.datetime.fromisoformat(sets[0]["savedAt"].replace("Z", "+00:00")) + dt.timedelta(hours=9)
        expect("theme: save: the request is named by the Seoul time of saving", name == f"theme_{seoul:%y%m%d_%H%M%S}.json", name)
        expect("theme: save: then the data store notes which request carried it", len(sets) == 2 and sets[1]["request"] == name and sets[1]["light"] == want["light"], str(sets[1:]))
    expect("theme: save: status says the public page follows at the next sync", not st["save"] and st["status"].startswith(sent), st["status"])
    # 미리 맞춘 색
    for preset in pg.evaluate("Array.from(document.querySelectorAll('#theme [data-preset]')).map(b => b.getAttribute('data-preset'))"):
        pg.click(f'#theme [data-preset="{preset}"]')
        st = pg.evaluate(PANEL)
        expect(f"theme: preset {preset}: six colours with enough contrast, shown at once", len(set(st["outs"])) >= 2 and "too low" not in st["lnote"] + st["dnote"]
               and st["bg"] == rgb(st["outs"][0]) and st["save"] == (st["outs"] != as_list(want)), str(st["outs"]))
    pg.click("#th-revert")
    st = pg.evaluate(PANEL)
    expect("theme: revert: back to the saved colours", st["outs"] == as_list(want) and not st["save"] and st["bg"] == rgb(pick_bg), str(st["outs"]))
    # 미리보기
    pg.click('#theme [data-view="dark"]')
    pg.wait_for_timeout(60)
    st = pg.evaluate(PANEL)
    expect("theme: preview dark", st["theme"] == "dark" and st["bg"] == rgb(base[3]) and st["pressed"] == ["dark"], str(st["theme"]) + str(st["pressed"]))
    pg.click('#theme [data-view="auto"]')
    pg.wait_for_timeout(60)
    st = pg.evaluate(PANEL)
    expect("theme: preview auto gives the screen setting back", st["theme"] is None and st["bg"] == rgb(pick_bg) and st["pressed"] == ["auto"], str(st["theme"]) + str(st["pressed"]))
    pg.click('#theme [data-view="light"]')
    pg.wait_for_timeout(60)
    pg.evaluate("document.documentElement.setAttribute('data-theme', 'dark')")
    pg.wait_for_timeout(60)
    st = pg.evaluate(PANEL)
    expect("theme: when the viewer changes the theme the preview returns to auto", st["pressed"] == ["auto"] and st["theme"] == "dark", str(st["pressed"]))
    ctx.close()

    # 저장되고 넘겨진 테마
    stored = dict(as_theme(other), savedAt="2026-01-01T00:00:00.000Z", request="theme_260101_090000.json")
    ctx, pg = started(fake(stored))
    st = pg.evaluate(PANEL)
    expect("theme: saved theme: put on when the page opens", st["bg"] == rgb(other[0]) and st["ink"] == rgb(other[1]) and st["link"] == rgb(other[2]) and st["outs"] == other, str(st))
    expect("theme: saved theme: nothing left to do", not st["save"] and st["status"].startswith(sent), st["status"])
    pg.evaluate("window.__remote(%s)" % json.dumps(dict(as_theme(third), savedAt="2026-01-02T00:00:00.000Z", request="theme_260102_090000.json")))
    pg.wait_for_timeout(80)
    st = pg.evaluate(PANEL)
    expect("theme: a save made elsewhere is followed", st["outs"] == third and st["bg"] == rgb(third[0]), str(st["outs"]))
    pg.evaluate(PICK, ["l-bg", "#EEEEEE"])
    pg.evaluate("window.__remote(%s)" % json.dumps(stored))
    pg.wait_for_timeout(80)
    st = pg.evaluate(PANEL)
    expect("theme: a save made elsewhere does not undo a pick in progress", st["outs"][0] == "#EEEEEE" and st["bg"] == "rgb(238, 238, 238)" and st["save"], str(st["outs"]))
    ctx.close()
    ctx, pg = started(fake(stored), scheme="dark")
    st = pg.evaluate(PANEL)
    expect("theme: saved theme on a dark screen", st["bg"] == rgb(other[3]) and st["ink"] == rgb(other[4]) and st["link"] == rgb(other[5]), str(st))
    ctx.close()

    # 저장은 됐으나 넘기지 못한 테마: Save 로 다시 넘긴다
    waiting = dict(as_theme(other), savedAt="2026-01-01T00:00:00.000Z", request=None)
    ctx, pg = started(fake(waiting))
    st = pg.evaluate(PANEL)
    expect("theme: saved but not passed on: says so and offers Save", st["save"] and not st["revert"] and st["status"].startswith("Saved here, but not yet passed on"), st["status"])
    pg.evaluate("document.getElementById('theme').open = true")
    pg.click("#th-save")
    pg.wait_for_function("() => window.__sets.length >= 2", timeout=5000)
    pg.wait_for_timeout(120)
    st, calls = pg.evaluate(PANEL), [c for c in pg.evaluate("window.__calls") if c["tool"] == "create_file"]
    expect("theme: saved but not passed on: Save passes it on", len(calls) == 1 and not st["save"] and st["status"].startswith(sent), st["status"])
    ctx.close()
    # 넘겼는지 적는 칸이 없던 때의 기록
    ctx, pg = started(fake(dict(as_theme(other), savedAt="2026-01-01T00:00:00.000Z")))
    st = pg.evaluate(PANEL)
    expect("theme: earlier record that differs from the file: treated as not passed on", st["save"] and st["status"].startswith("Saved here, but not yet passed on"), st["status"])
    ctx.close()
    ctx, pg = started(fake(dict(theme, savedAt="2026-01-01T00:00:00.000Z")))
    st = pg.evaluate(PANEL)
    expect("theme: earlier record equal to the file: nothing to do", not st["save"] and st["status"] == "Saved. The public page uses the same colours." and pg.evaluate(OVERRIDES) == [""] * 6, st["status"])
    ctx.close()

    # 저장소의 값이 색 꼴이 아니면 버린다
    ctx, pg = started(fake({"light": {"bg": "red; } body { display: none", "ink": "#12345", "accent": 7}, "dark": "x"}))
    st = pg.evaluate(PANEL)
    expect("theme: stored values that are not colours are ignored", st["outs"] == base and st["bg"] == rgb(base[0]) and pg.evaluate(OVERRIDES) == [""] * 6, str(st["outs"]))
    ctx.close()

    # 저장이 거절될 때(소유자가 아님): Dropbox 는 부르지 않는다
    ctx, pg = started(fake(reject=True))
    pg.evaluate("document.getElementById('theme').open = true")
    pg.evaluate(PICK, ["l-accent", pick_accent])
    pg.click("#th-save")
    pg.wait_for_timeout(200)
    st, calls = pg.evaluate(PANEL), [c for c in pg.evaluate("window.__calls") if c["tool"] == "create_file"]
    expect("theme: save refused by the data store: said so, the pick stays, Dropbox untouched", st["status"].startswith("Could not save (invalid_argument).") and st["save"] and st["outs"][2] == pick_accent and not calls, st["status"])
    ctx.close()

    # Dropbox 쪽이 받지 않을 때: 까닭마다 다른 안내, 색은 이 페이지에 저장된 채, Save 로 다시 넘길 수 있다
    cases = [("approval_required", "", "needs your approval of the Dropbox step"), ("needs_reauth", "", "Reconnect Dropbox"), ("server_not_connected", "", "Add Dropbox"),
             ("not_in_manifest", "", "not allowed for this page"), ("tool_error", "PARENT_NOT_FOUND: no such folder", "is missing"),
             ("tool_error", "TOO_MANY_WRITE_OPERATIONS <b>x</b>", "Dropbox refused the copy for the public page: TOO_MANY_WRITE_OPERATIONS <b>x</b>"),
             ("server_unavailable", "", "did not answer (server_unavailable)")]
    for code, message, words in cases:
        ctx, pg = started(fake(fail={"code": code, "message": message}))
        pg.evaluate("document.getElementById('theme').open = true")
        pg.evaluate(PICK, ["l-accent", pick_accent])
        pg.click("#th-save")
        pg.wait_for_timeout(250)
        st = pg.evaluate(PANEL)
        expect(f"theme: Dropbox answers {code}{' (' + message.split(':')[0].split(' ')[0] + ')' if message else ''}: saved here, told what to do, Save offered again",
               st["status"].startswith("Saved here.") and words in st["status"] and st["save"] and len(pg.evaluate("window.__sets")) == 1
               and pg.evaluate("document.getElementById('th-status').children.length") == 0, st["status"])
        if code == "approval_required":
            pg.evaluate("window.__fail = null")
            pg.click("#th-save")
            pg.wait_for_function("() => window.__sets.length >= 3", timeout=5000)
            pg.wait_for_timeout(120)
            st, calls = pg.evaluate(PANEL), [c for c in pg.evaluate("window.__calls") if c["tool"] == "create_file"]
            expect("theme: after approval a second Save passes the colours on", len(calls) == 2 and not st["save"] and st["status"].startswith(sent), st["status"])
        ctx.close()
    ctx, pg = started(fake(mcp=False))
    pg.evaluate("document.getElementById('theme').open = true")
    pg.evaluate(PICK, ["l-accent", pick_accent])
    pg.click("#th-save")
    pg.wait_for_timeout(250)
    st = pg.evaluate(PANEL)
    expect("theme: no connector in this view: saved here and said so", st["status"].startswith("Saved here. Dropbox cannot be reached from this view") and st["save"], st["status"])
    ctx.close()

    # 휴대폰 폭: 판이 About 탭에서만 보이고 화면을 넘지 않는다
    ctx, pg = started(fake(), w=390, h=844)
    pg.evaluate("document.getElementById('theme').open = true")
    pg.wait_for_timeout(100)
    fit = pg.evaluate("() => ({over: document.documentElement.scrollWidth - innerWidth, w: Math.round(document.getElementById('theme').getBoundingClientRect().width)})")
    expect("theme: phone: panel fits the screen", fit["over"] <= 0 and fit["w"] <= 390, str(fit))
    sc.shot(pg, "theme_phone", full=True)
    pg.evaluate("location.hash = '#publications'")
    pg.wait_for_timeout(1500)
    expect("theme: phone: panel hidden outside the About tab", pg.evaluate(PANEL)["hidden"])
    ctx.close()
    # 넓은 화면: 판을 펴도 Save 단추와 안내 줄까지 볼 수 있다(왼쪽 단이 그 자리에서 스크롤됨)
    for h in (720, 800, 900):
        ctx, pg = started(fake(waiting), h=h)
        pg.evaluate("window.scrollTo(0, 600)")
        pg.wait_for_timeout(200)
        pg.click("#theme summary")
        pg.wait_for_timeout(250)
        r = pg.evaluate("""() => { const s = document.getElementById('th-status').getBoundingClientRect(), b = document.getElementById('th-save').getBoundingClientRect();
          return {statusBottom: Math.round(s.bottom), saveTop: Math.round(b.top), h: innerHeight, over: document.documentElement.scrollWidth - innerWidth}; }""")
        expect(f"theme: wide screen {h}px high: the open panel ends inside the window", 0 < r["saveTop"] and r["statusBottom"] <= r["h"] and r["over"] <= 0, str(r))
        if h == 800:
            sc.shot(pg, "theme_wide")
        pg.click("#theme summary")
        pg.wait_for_timeout(150)
        back = pg.evaluate("() => [getComputedStyle(document.querySelector('.rail')).overflowY, Math.round(document.querySelector('.name').getBoundingClientRect().top)]")
        expect(f"theme: wide screen {h}px high: the closed panel leaves the column as it was", back[0] == "visible" and back[1] > 0, str(back))
        ctx.close()


# ---------------------------------------------------------------- sync: 자동 반영이 테마 요청을 다루는 규칙(Dropbox 없이 함수만)
def check_sync(src, theme):
    entries = [
        {".tag": "file", "name": "theme_261225_170000.json", "server_modified": "2026-12-25T08:00:01Z", "size": 200, "id": "id:a"},
        {".tag": "file", "name": "theme_261225_180000.json", "server_modified": "2026-12-25T09:00:01Z", "size": 200, "id": "id:b"},
        {".tag": "file", "name": "theme_261225_190000.json", "server_modified": "2026-12-25T10:00:01Z", "size": 999999, "id": "id:big"},
        {".tag": "file", "name": "notes.json", "server_modified": "2026-12-25T11:00:01Z", "size": 10, "id": "id:other"},
        {".tag": "folder", "name": "theme_261225_200000.json", "id": "id:folder"},
    ]
    newest = dropbox_sync.newest_theme_request(entries)
    expect("sync: the newest well-formed request is taken, other files are ignored", bool(newest) and newest["id"] == "id:b", str(newest))
    expect("sync: an empty folder gives no request", dropbox_sync.newest_theme_request([]) is None)
    expect("sync: a request is new only if it came after the last one handled",
           dropbox_sync.is_new(newest, {}) and dropbox_sync.is_new(newest, {"request": "theme_261225_170000.json", "modified": "2026-12-25T08:00:01Z"})
           and not dropbox_sync.is_new(newest, {"request": newest["name"], "modified": newest["server_modified"]})
           and not dropbox_sync.is_new(newest, {"request": "by hand", "modified": "2026-12-25T09:30:00Z"}))
    other = as_theme(["#F6F7F9", "#171B24", "#1F3F8A", "#131620", "#E8EAF0", "#A3B8F2"])
    if other == theme:
        other = as_theme(["#F8F6F4", "#1D1A19", "#8C3222", "#171616", "#ECE8E4", "#E59C86"])
    with tempfile.TemporaryDirectory() as d:
        index = pathlib.Path(d) / "index.html"
        index.write_text(src, encoding="utf-8")
        got = dropbox_sync.take_theme(json.dumps(other).encode(), index)
        expect("sync: a good request rewrites the six colour lines and nothing else", got == "applied" and apply_theme.read(index.read_text(encoding="utf-8")) == other
               and apply_theme.apply(index.read_text(encoding="utf-8"), theme) == src, got)
        expect("sync: the same colours again change nothing", dropbox_sync.take_theme(json.dumps(other).encode(), index) == "same colours")
        after = index.read_text(encoding="utf-8")
        bad = [(b"not json", "JSON"), (json.dumps({"light": {"bg": "javascript:alert(1)//private words"}, "dark": {}}).encode(), "#RRGGBB"),
               (json.dumps(as_theme(["#FFFFFF", "#F0F0F0", "#1F3F8A", "#131620", "#E8EAF0", "#A3B8F2"])).encode(), "대비")]
        results = [dropbox_sync.take_theme(raw, index) for raw, _ in bad]
        expect("sync: a request that is not JSON, not colours, or too low in contrast is refused and the page left alone",
               all(r.startswith("refused: ") and words in r for r, (_, words) in zip(results, bad)) and index.read_text(encoding="utf-8") == after, str(results))
        expect("sync: a refusal does not copy the bad value into the public record", "private words" not in " ".join(results))
        body = src.replace("\r\n", "\n")
        swapped = apply_theme.apply(body, other)
        expect("sync: moving the master page body into the repository keeps the repository's six colours",
               apply_theme.read(sync_body.keep_repo_parts(swapped, body)) == theme)
        state_before = apply_theme.STATE.read_bytes() if apply_theme.STATE.exists() else None
        run = subprocess.run([sys.executable, str(ROOT / "tools/apply_theme.py"), "--html", str(index), "-"], input=json.dumps(theme), capture_output=True, text=True)
        expect("sync: apply_theme.py on another file rewrites it and leaves the repository's record alone", run.returncode == 0
               and apply_theme.read(index.read_text(encoding="utf-8")) == theme and (apply_theme.STATE.read_bytes() if apply_theme.STATE.exists() else None) == state_before, run.stdout + run.stderr)
    today = dt.date(2026, 12, 25)
    messages = [dropbox_sync.commit_message(True, None, False, today), dropbox_sync.commit_message(False, ("theme_261225_180000.json", "applied"), True, today),
                dropbox_sync.commit_message(True, ("theme_261225_180000.json", "applied"), True, today),
                dropbox_sync.commit_message(False, ("theme_261225_180000.json", "refused: x\ny"), False, today)]
    expect("sync: one-line commit messages for each kind of change", len(set(messages)) == 4 and all("\n" not in m and m.startswith("CV: ") for m in messages), str(messages))
    state = apply_theme.load_state()
    expect("sync: the repository records the last theme request handled (tools/theme_state.json)",
           isinstance(state.get("request"), str) and re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", str(state.get("modified", ""))) is not None, str(state))


# ---------------------------------------------------------------- live: 실시간 목록(받아 둔 사본이 있을 때)
def check_live(sc, status, entries):
    files = {dropbox_sync.STATUS: status, dropbox_sync.ENTRIES: entries}
    ctx, pg = sc.open(1280, 860, "light", "#publications")
    static_wp, static_wip = pg.evaluate(LIST, "working-papers"), pg.evaluate(LIST, "work-in-progress")
    ctx.close()
    ctx, pg = sc.open(1280, 860, "light", "#publications", init=fake(db=False, files=files), wait=600)
    asked = sorted(c["input"]["id"] for c in pg.evaluate("window.__calls") if c["tool"] == "fetch")
    expect("live: the page asks Dropbox for the two files", asked == sorted(files), str(asked))
    live_wp, live_wip = pg.evaluate(LIST, "working-papers"), pg.evaluate(LIST, "work-in-progress")
    expect("live: Working Papers drawn from Dropbox equals the list in the file", live_wp == static_wp,
           "\n" + "\n".join(f"  live   {a}\n  static {b}" for a, b in zip(live_wp, static_wp) if a != b) + f"\n  {len(live_wp)} vs {len(static_wp)} lines")
    expect("live: Work in Progress drawn from Dropbox equals the list in the file", live_wip == static_wip)
    rows = [x for x in live_wp if not x.startswith("G:")]
    expect("live: counts follow", pg.evaluate("[document.querySelector('#working-papers h2 .count').textContent, document.querySelector('#work-in-progress h2 .count').textContent]") == [str(len(rows)), str(len(live_wip))])
    ctx.close()
    plain = json.dumps({**json.loads(entries), "featured": []}, ensure_ascii=False)
    ctx, pg = sc.open(1280, 860, "light", "#publications", init=fake(db=False, files={dropbox_sync.STATUS: status, dropbox_sync.ENTRIES: plain}), wait=600)
    got = pg.evaluate(LIST, "working-papers")
    expect("live: without a Selected list the rows form one plain list", not any(x.startswith("G:") for x in got) and len(got) == len(rows), str(got[:2]))
    ctx.close()


# ---------------------------------------------------------------- pdf: PDF 판
def check_pdf(html, local_fonts):
    try:
        import pypdf
    except ImportError:
        expect("pdf: pypdf installed (pip install pypdf)", False)
        return
    if html.resolve() != (ROOT / "index.html").resolve():
        note("pdf 묶음은 저장소의 index.html 만 찍는다")
    with tempfile.TemporaryDirectory() as d:
        out = pathlib.Path(d) / "cv.pdf"
        run = subprocess.run([sys.executable, str(ROOT / "tools/build_pdf.py")] + (["--local-fonts"] if local_fonts else []) + [str(out)], capture_output=True, text=True)
        expect("pdf: tools/build_pdf.py makes the file", run.returncode == 0 and out.is_file(), (run.stdout + run.stderr)[-400:])
        if not out.is_file():
            return
        reader = pypdf.PdfReader(str(out))
        fonts, texts = set(), []
        for page in reader.pages:
            for f in ((page.get("/Resources") or {}).get("/Font") or {}).values():
                o = f.get_object()
                fonts.add((str(o.get("/BaseFont")), str(o.get("/Subtype"))))
            texts.append(page.extract_text() or "")
        names = " ".join(n for n, _ in fonts)
        expect("pdf: real fonts embedded (no Type 3), Computer Modern and Nanum Myeongjo among them",
               bool(fonts) and all(t != "/Type3" for _, t in fonts) and "CMUSerif-Roman" in names and "CMUSerif-Bold" in names and "NanumMyeongjo" in names, str(sorted(fonts))[:400])
        expect("pdf: running foot on every page", all("Curriculum Vitae" in t for t in texts), str([i + 1 for i, t in enumerate(texts) if "Curriculum Vitae" not in t]))
        expect("pdf: no Theme panel words", not any(re.search(r"Presets|Not saved yet|Using the colours", t) for t in texts))
        print(f"     PDF: {len(reader.pages)} pages, {out.stat().st_size:,} bytes")


def main():
    global quiet
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--html", default=str(ROOT / "index.html"))
    ap.add_argument("--local-fonts", action="store_true")
    ap.add_argument("--only", default="")
    ap.add_argument("--status")
    ap.add_argument("--entries")
    ap.add_argument("--pdf", action="store_true")
    ap.add_argument("--shots")
    ap.add_argument("-q", "--quiet", action="store_true")
    args = ap.parse_args()
    quiet = args.quiet
    only = [g for g in args.only.split(",") if g]
    unknown = [g for g in only if g not in GROUPS]
    if unknown:
        sys.exit("모르는 묶음: " + ", ".join(unknown) + " (" + ", ".join(GROUPS) + ")")
    live = bool(args.status and args.entries)
    run = only or [g for g in GROUPS if g not in ("live", "pdf")] + (["live"] if live else []) + (["pdf"] if args.pdf else [])
    if "live" in run and not live:
        sys.exit("live 묶음에는 --status 와 --entries 가 필요함")
    html = pathlib.Path(args.html)
    src = html.read_text(encoding="utf-8")
    try:
        theme = apply_theme.read(src)
    except apply_theme.ThemeError as e:
        theme = None
        print("FAIL static: six theme colours, each written once  " + str(e))
        fails.append("static: six theme colours")
    if "static" in run:
        check_static(src, theme)
    if "sync" in run and theme:
        check_sync(src, theme)
    screen = [g for g in run if g in ("look", "tabs", "marks", "print", "theme", "live")]
    if screen and theme:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            sc = Screen(p, html.resolve().as_uri(), args.local_fonts, args.shots)
            tabs = read_tabs(sc)
            if "look" in run:
                check_look(sc, theme, tabs)
            if "tabs" in run:
                check_tabs(sc, tabs)
            if "marks" in run:
                check_marks(sc, tabs)
            if "print" in run:
                check_print(sc, theme, tabs)
            if "theme" in run:
                check_theme(sc, theme)
            if "live" in run:
                check_live(sc, pathlib.Path(args.status).read_text(encoding="utf-8"), pathlib.Path(args.entries).read_text(encoding="utf-8"))
            sc.browser.close()
        expect("no script errors on any screen", not errors, str(errors[:5]))
    if "pdf" in run:
        check_pdf(html, args.local_fonts)
    print(("\nALL PASSED" if not fails else f"\nFAILED ({len(fails)}): " + "; ".join(fails)) + f"  [{', '.join(run)}]")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
