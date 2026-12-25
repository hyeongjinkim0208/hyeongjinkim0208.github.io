"""GitHub Actions 에서 Dropbox 의 논문 상태 기록과 테마 요청을 읽어 CV 의 Working Papers 절과 테마 색을 맞춘다.

사용법(.github/workflows/sync-working-papers.yml 이 부름)
  python3 tools/dropbox_sync.py pull <작업 폴더>   # 두 파일을 받아 build_working_papers.py 를 돌리고, 새 테마 요청이 있으면 옮김, index.html 과 tools/theme_state.json 이 바뀔 수 있음
  python3 tools/dropbox_sync.py push <작업 폴더>   # CV 반영 기록이 바뀌었으면 Dropbox 의 옛 판을 _bak 에 복사하고 새 판을 올림

환경 변수(GitHub 저장소 Secrets): DROPBOX_APP_KEY, DROPBOX_APP_SECRET, DROPBOX_REFRESH_TOKEN

규칙
  - _paper_status.json 은 읽기만 함
  - _cv_entries.json 은 받은 판(rev)에서 바뀌지 않았을 때만 덮어씀, 그사이 누가 고쳤으면 이번 회차는 멈추고 다음 회차에 다시 함
  - 옛 판 사본은 /Research/working/_bak/_cv_entries_YYMMDD_v<n>.json (Asia/Seoul 날짜)
  - 테마 요청(CV_갱신절차.md 10절): 원본 페이지의 Theme 판이 Save 때 /Research/working/_cv_theme/theme_YYMMDD_HHMMSS.json 을 새로 만든다,
    그 폴더에서 가장 늦게 올라온 요청 하나만 보고, tools/theme_state.json 에 적힌 것보다 늦은 것이면 tools/apply_theme.py 의 기준(색 꼴, 대비 4.5)으로 옮긴다,
    요청 파일은 읽기만 하고 지우거나 고치지 않는다, 폴더가 없거나 요청을 읽지 못해도 Working Papers 쪽은 그대로 진행한다
  - 커밋에 쓸 한 줄은 <작업 폴더>/commit_message 에 적어 둔다
"""
import datetime as dt
import json
import os
import pathlib
import re
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from zoneinfo import ZoneInfo

import apply_theme

ROOT = "/Research/working"
STATUS = f"{ROOT}/_paper_status.json"
ENTRIES = f"{ROOT}/_cv_entries.json"
BAK = f"{ROOT}/_bak"
THEME_DIR = f"{ROOT}/_cv_theme"
THEME_NAME = re.compile(r"theme_\d{6}_\d{6}\.json")
THEME_MAX_BYTES = 4096
REPO = pathlib.Path(__file__).resolve().parent.parent


class DropboxError(Exception):
    """Dropbox 가 요청을 받아들이지 않음."""


def token():
    data = urllib.parse.urlencode({
        "grant_type": "refresh_token",
        "refresh_token": os.environ["DROPBOX_REFRESH_TOKEN"],
        "client_id": os.environ["DROPBOX_APP_KEY"],
        "client_secret": os.environ["DROPBOX_APP_SECRET"],
    }).encode()
    with urllib.request.urlopen("https://api.dropbox.com/oauth2/token", data=data, timeout=30) as r:
        return json.load(r)["access_token"]


def call(tok, endpoint, body):
    req = urllib.request.Request(f"https://api.dropboxapi.com/2/{endpoint}", data=json.dumps(body).encode(),
                                 headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise DropboxError(f"Dropbox {endpoint} 실패 {e.code}: {e.read().decode(errors='replace')[:500]}") from None
    except urllib.error.URLError as e:
        raise DropboxError(f"Dropbox {endpoint} 에 닿지 못함: {e.reason}") from None


def fetch(tok, path):
    req = urllib.request.Request("https://content.dropboxapi.com/2/files/download", data=b"",
                                 headers={"Authorization": f"Bearer {tok}", "Dropbox-API-Arg": json.dumps({"path": path})})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.read(), json.loads(r.headers["Dropbox-API-Result"])
    except urllib.error.HTTPError as e:
        raise DropboxError(f"Dropbox 내려받기 실패 {path} {e.code}: {e.read().decode(errors='replace')[:500]}") from None
    except urllib.error.URLError as e:
        raise DropboxError(f"Dropbox 내려받기에 닿지 못함 {path}: {e.reason}") from None


def rpc(tok, endpoint, body):
    try:
        return call(tok, endpoint, body)
    except DropboxError as e:
        sys.exit(str(e))


def download(tok, path):
    try:
        return fetch(tok, path)
    except DropboxError as e:
        sys.exit(str(e))


def upload(tok, path, content, rev):
    arg = {"path": path, "mode": {".tag": "update", "update": rev}, "autorename": False, "mute": True}
    req = urllib.request.Request("https://content.dropboxapi.com/2/files/upload", data=content,
                                 headers={"Authorization": f"Bearer {tok}", "Dropbox-API-Arg": json.dumps(arg),
                                          "Content-Type": "application/octet-stream"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"Dropbox 올리기 실패 {e.code}: {e.read().decode(errors='replace')[:500]}")


def list_all(tok, path):
    res = call(tok, "files/list_folder", {"path": path})
    entries = list(res["entries"])
    while res.get("has_more"):
        res = call(tok, "files/list_folder/continue", {"cursor": res["cursor"]})
        entries += res["entries"]
    return entries


def next_backup_name(tok, today):
    try:
        names = [x["name"] for x in list_all(tok, BAK)]
    except DropboxError as e:
        sys.exit(str(e))
    stem = f"_cv_entries_{today:%y%m%d}_v"
    ns = [int(m.group(1)) for n in names for m in [re.fullmatch(re.escape(stem) + r"(\d+)\.json", n)] if m]
    return f"{stem}{max(ns or [0]) + 1}.json"


def newest_theme_request(entries):
    """요청 폴더의 목록에서 가장 늦게 올라온 요청 파일(없으면 None), 이름 꼴이 다르거나 너무 큰 파일은 보지 않는다."""
    files = [x for x in entries if x.get(".tag") == "file" and THEME_NAME.fullmatch(x.get("name", ""))
             and x.get("size", 0) <= THEME_MAX_BYTES and x.get("server_modified")]
    return max(files, key=lambda x: (x["server_modified"], x["name"])) if files else None


def is_new(request, state):
    """요청이 마지막으로 옮긴(또는 본) 것보다 늦은지."""
    return (request["server_modified"], request["name"]) > (str(state.get("modified", "")), str(state.get("request", "")))


def take_theme(raw, index):
    """요청의 글(raw)을 index.html 에 옮기고 결과를 돌려준다: applied, same colours, refused: 까닭(틀린 값 자체는 적지 않는다, 기록이 공개되므로)."""
    try:
        try:
            data = json.loads(raw.decode("utf-8"))
        except ValueError:
            raise apply_theme.ThemeError("JSON 으로 읽히지 않음") from None
        theme = apply_theme.check(data, echo=False)
        low = apply_theme.low_contrast(theme)
        if low:
            raise apply_theme.ThemeError(f"대비가 {apply_theme.MIN_CONTRAST} 에 못 미침: " + "; ".join(low))
        html = index.read_text(encoding="utf-8")
        if theme == apply_theme.read(html):
            return "same colours"
        index.write_text(apply_theme.apply(html, theme), encoding="utf-8")
        return "applied"
    except apply_theme.ThemeError as e:
        return "refused: " + str(e)[:300]


def pull_theme(tok):
    """새 테마 요청이 있으면 옮긴다, (요청 파일 이름, 결과) 또는 None 을 돌려준다. Working Papers 쪽을 멈추게 하지 않는다."""
    try:
        request = newest_theme_request(list_all(tok, THEME_DIR))
        if not request:
            print("테마: 요청 없음")
            return None
        if not is_new(request, apply_theme.load_state()):
            print(f"테마: 새 요청 없음(마지막 요청 {request['name']})")
            return None
        raw, _ = fetch(tok, request["id"])
    except DropboxError as e:
        if "not_found" in str(e):
            print(f"테마: 요청 폴더({THEME_DIR})가 없음")
        else:
            print(f"::warning::테마 요청을 읽지 못해 이번 회차는 테마를 건너뜀: {e}")
        return None
    result = take_theme(raw, REPO / "index.html")
    apply_theme.stamp(request["name"], request["server_modified"], result)
    if result.startswith("refused"):
        print(f"::warning::테마 요청 {request['name']} 을 옮기지 않음: {result}")
    else:
        print(f"테마: {request['name']} → {result}")
    return request["name"], result


def commit_message(wp_changed, theme, theme_changed, today):
    if wp_changed and theme_changed:
        return f"CV: sync Working Papers and theme colours ({today.isoformat()})"
    if wp_changed:
        return f"CV: sync Working Papers with paper status ({today.isoformat()})"
    if theme_changed:
        return f"CV: theme colours from the master page ({theme[0]})"
    if theme:
        return f"CV: theme request {theme[0]} left the page as it was ({theme[1].split(':')[0]})"
    return f"CV: sync ({today.isoformat()})"


def pull(work):
    work.mkdir(parents=True, exist_ok=True)
    today = dt.datetime.now(ZoneInfo("Asia/Seoul")).date()
    index = REPO / "index.html"
    before = index.read_bytes()
    tok = token()
    status, _ = download(tok, STATUS)
    entries, meta = download(tok, ENTRIES)
    (work / "status.json").write_bytes(status)
    (work / "_cv_entries.json").write_bytes(entries)
    json.loads(status)
    json.loads(entries)
    bak = next_backup_name(tok, today)
    state = {"entries_rev": meta["rev"], "backup_name": bak, "today": today.isoformat()}
    (work / "state.json").write_text(json.dumps(state))
    subprocess.run([sys.executable, str(REPO / "tools/build_working_papers.py"),
                    "--status", str(work / "status.json"), "--entries", str(work / "_cv_entries.json"),
                    "--today", today.isoformat(), "--backup-name", f"_bak/{bak}"], check=True)
    changed = (work / "_cv_entries.json").read_bytes() != entries
    (work / "entries_changed").write_text("1" if changed else "0")
    print("CV 반영 기록: " + ("바뀜, push 단계에서 Dropbox 에 올림" if changed else "변경 없음"))
    after_wp = index.read_bytes()
    try:
        theme = pull_theme(tok)
    except Exception as e:  # 테마 쪽에서 무슨 일이 나도 위에서 만든 Working Papers 절은 커밋되게 한다
        print(f"::warning::테마 요청을 다루다 멈춤, 이번 회차는 테마를 건너뜀: {type(e).__name__}: {e}")
        theme = None
        if index.read_bytes() != after_wp:
            index.write_bytes(after_wp)
    (work / "commit_message").write_text(commit_message(after_wp != before, theme, index.read_bytes() != after_wp, today), encoding="utf-8")


def push(work):
    if (work / "entries_changed").read_text() != "1":
        print("Dropbox 에 올릴 것 없음")
        return
    state = json.loads((work / "state.json").read_text())
    tok = token()
    rpc(tok, "files/copy_v2", {"from_path": ENTRIES, "to_path": f"{BAK}/{state['backup_name']}", "autorename": False})
    res = upload(tok, ENTRIES, (work / "_cv_entries.json").read_bytes(), state["entries_rev"])
    print(f"Dropbox 고침: {res['path_display']} ({res['size']} bytes), 옛 판 {BAK}/{state['backup_name']}")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("pull", "push"):
        sys.exit(__doc__)
    missing = [k for k in ("DROPBOX_APP_KEY", "DROPBOX_APP_SECRET", "DROPBOX_REFRESH_TOKEN") if not os.environ.get(k)]
    if missing:
        print("::warning::Dropbox 열쇠가 저장소 Secrets 에 없어 이번 회차를 건너뜀: " + ", ".join(missing))
        sys.exit(0)
    {"pull": pull, "push": push}[sys.argv[1]](pathlib.Path(sys.argv[2]))
