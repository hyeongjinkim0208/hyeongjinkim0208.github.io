"""index.html 의 테마 여섯 색을 바꾼다(CV_갱신절차.md 10절).

원본 페이지(Claude 안)의 Theme 판에서 HJ 가 색을 고르고 Save 를 누르면 그 색이 Dropbox 의 /Research/working/_cv_theme 에
요청 파일(theme_YYMMDD_HHMMSS.json)로 남는다. GitHub 자동 반영(tools/dropbox_sync.py)이 다음에 돌 때 이 파일의 함수로
index.html 의 여섯 줄(--l-bg, --l-ink, --l-accent, --d-bg, --d-ink, --d-accent)을 고친다. 기다리지 않고 바로 옮길 때는 이 스크립트를 손으로 돌린다.

사용법
  python3 tools/apply_theme.py --show                    # 지금 index.html 에 적힌 여섯 색을 JSON 으로 보임
  python3 tools/apply_theme.py theme.json                # {"light": {"bg", "ink", "accent"}, "dark": {"bg", "ink", "accent"}} 을 적어 넣음
  python3 tools/apply_theme.py - < theme.json            # 표준 입력에서 읽음
  python3 tools/apply_theme.py --html <파일> theme.json   # index.html 대신 다른 파일(원본 페이지 본문 파일)을 고침

규칙
  - 색은 #RRGGBB 꼴만 받는다, 그 밖의 값이 하나라도 있으면 아무것도 고치지 않고 끝낸다
  - 글자와 바탕, 강조와 바탕의 대비(WCAG 대비 비율)가 4.5 에 못 미치면 알리고 끝낸다(--force 를 붙이면 그대로 적음), Theme 판도 같은 기준으로 Save 를 막는다
  - 줄, 밑줄, 옅은 바탕 같은 나머지 색은 index.html 이 여섯 색에서 섞어 만들므로(color-mix) 따로 고치지 않는다
  - 인쇄와 PDF 는 밝은 화면의 글자색과 강조색을 흰 바탕에 쓴다
  - 저장소의 index.html 을 고치러 돌리면(--html 없이) tools/theme_state.json 에 지금 시각을 적는다: 자동 반영은 그 시각보다 늦게 올라온 요청만 옮기므로
    Dropbox 에 남아 있는 옛 요청이 손으로 옮긴 색을 되돌리지 않는다
"""
import datetime as dt
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
STATE = ROOT / "tools" / "theme_state.json"
KEYS = [("light", "bg", "l-bg"), ("light", "ink", "l-ink"), ("light", "accent", "l-accent"),
        ("dark", "bg", "d-bg"), ("dark", "ink", "d-ink"), ("dark", "accent", "d-accent")]
HEX = re.compile(r"#[0-9A-Fa-f]{6}")
MIN_CONTRAST = 4.5


class ThemeError(Exception):
    """테마를 읽거나 옮길 수 없는 까닭."""


def line_re(name):
    return re.compile(r"(^[ \t]*--" + re.escape(name) + r":[ \t]*)(#[0-9A-Fa-f]{6})(;)", re.M)


def read(html):
    """index.html 에 적힌 여섯 색."""
    theme = {"light": {}, "dark": {}}
    for scheme, part, name in KEYS:
        found = line_re(name).findall(html)
        if len(found) != 1:
            raise ThemeError(f"--{name} 줄이 {len(found)}번 나옴: index.html 의 테마 줄을 확인할 것")
        theme[scheme][part] = found[0][1].upper()
    return theme


def luminance(colour):
    def channel(i):
        c = int(colour[i:i + 2], 16) / 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * channel(1) + 0.7152 * channel(3) + 0.0722 * channel(5)


def contrast(a, b):
    x, y = luminance(a), luminance(b)
    return (max(x, y) + 0.05) / (min(x, y) + 0.05)


def check(theme, echo=True):
    """꼴이 맞는 테마만 돌려준다(여섯 색 모두 #RRGGBB). echo 가 False 면 틀린 값을 알림 글에 옮겨 적지 않는다(공개 기록에 남는 자동 반영용)."""
    if not isinstance(theme, dict):
        raise ThemeError("테마가 {\"light\": {...}, \"dark\": {...}} 꼴이 아니라 고치지 않음")
    clean = {"light": {}, "dark": {}}
    bad = []
    for scheme, part, name in KEYS:
        value = (theme.get(scheme) or {}).get(part) if isinstance(theme.get(scheme), dict) else None
        if isinstance(value, str) and HEX.fullmatch(value.strip()):
            clean[scheme][part] = value.strip().upper()
        else:
            bad.append(f"{scheme}.{part}" + (f"={str(value)[:40]!r}" if echo else ""))
    if bad:
        raise ThemeError("색 꼴(#RRGGBB)이 아닌 값이 있어 고치지 않음: " + ", ".join(bad))
    return clean


def low_contrast(theme):
    low = []
    for scheme in ("light", "dark"):
        for part in ("ink", "accent"):
            ratio = contrast(theme[scheme][part], theme[scheme]["bg"])
            if ratio < MIN_CONTRAST:
                low.append(f"{scheme} {part} {theme[scheme][part]} / bg {theme[scheme]['bg']} = {ratio:.1f}")
    return low


def apply(html, theme):
    for scheme, part, name in KEYS:
        html, n = line_re(name).subn(lambda m: m.group(1) + theme[scheme][part] + m.group(3), html)
        if n != 1:
            raise ThemeError(f"--{name} 줄을 {n}번 고침: index.html 의 테마 줄을 확인할 것")
    return html


def load_state():
    """마지막으로 옮긴(또는 본) 테마 요청: {"request": 파일 이름 또는 "by hand", "modified": 올라온 시각(UTC), "result": 결과}."""
    try:
        state = json.loads(STATE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return state if isinstance(state, dict) else {}


def stamp(request, modified, result):
    STATE.write_text(json.dumps({"request": request, "modified": modified, "result": result}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def utc_now():
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def main():
    args = sys.argv[1:]
    force = "--force" in args
    args = [a for a in args if a != "--force"]
    path = ROOT / "index.html"
    if "--html" in args:
        i = args.index("--html")
        path = pathlib.Path(args[i + 1])
        del args[i:i + 2]
    own = path.resolve() == (ROOT / "index.html").resolve()
    html = path.read_text(encoding="utf-8")
    try:
        now = read(html)
        if args == ["--show"]:
            print(json.dumps(now, indent=2))
            return
        if len(args) != 1:
            sys.exit(__doc__)
        raw = sys.stdin.read() if args[0] == "-" else pathlib.Path(args[0]).read_text(encoding="utf-8")
        theme = check(json.loads(raw))
        low = low_contrast(theme)
        if low and not force:
            raise ThemeError(f"대비가 {MIN_CONTRAST} 에 못 미쳐 고치지 않음(--force 로 넘길 수 있음): " + "; ".join(low))
        if theme == now:
            print("테마 최신: " + path.name + " 에 적힌 색과 같음")
            result = "same colours"
        else:
            path.write_text(apply(html, theme), encoding="utf-8")
            changed = [f"--{name} {now[scheme][part]} → {theme[scheme][part]}" for scheme, part, name in KEYS if now[scheme][part] != theme[scheme][part]]
            print(f"테마 고침({path.name}): " + ", ".join(changed) + ("; 대비 낮음: " + "; ".join(low) if low else ""))
            result = "applied"
    except (ThemeError, ValueError) as e:
        sys.exit(str(e))
    if own:
        stamp("by hand", utc_now(), result)


if __name__ == "__main__":
    main()
