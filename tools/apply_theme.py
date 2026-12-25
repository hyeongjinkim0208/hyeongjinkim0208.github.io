"""index.html 의 테마 여섯 색을 바꾼다(CV_갱신절차.md 10절).

원본 페이지(Claude 안)의 Theme 판에서 HJ 가 고른 색은 그 페이지의 자료 저장소(settings/theme)에 있다.
그 값을 공개 페이지와 PDF 에 옮길 때 이 스크립트로 index.html 의 여섯 줄(--l-bg, --l-ink, --l-accent, --d-bg, --d-ink, --d-accent)을 고친다.

사용법
  python3 tools/apply_theme.py --show                    # 지금 index.html 에 적힌 여섯 색을 JSON 으로 보임
  python3 tools/apply_theme.py theme.json                # {"light": {"bg", "ink", "accent"}, "dark": {"bg", "ink", "accent"}} 을 적어 넣음
  python3 tools/apply_theme.py - < theme.json            # 표준 입력에서 읽음
  python3 tools/apply_theme.py --html <파일> theme.json   # index.html 대신 다른 파일(원본 페이지 본문 파일)을 고침

규칙
  - 색은 #RRGGBB 꼴만 받는다, 그 밖의 값이 하나라도 있으면 아무것도 고치지 않고 끝낸다
  - 글자와 바탕, 강조와 바탕의 대비(WCAG 대비 비율)가 4.5 에 못 미치면 알리고 끝낸다(--force 를 붙이면 그대로 적음)
  - 줄, 밑줄, 옅은 바탕 같은 나머지 색은 index.html 이 여섯 색에서 섞어 만들므로(color-mix) 따로 고치지 않는다
  - 인쇄와 PDF 는 밝은 화면의 글자색과 강조색을 흰 바탕에 쓴다
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
KEYS = [("light", "bg", "l-bg"), ("light", "ink", "l-ink"), ("light", "accent", "l-accent"),
        ("dark", "bg", "d-bg"), ("dark", "ink", "d-ink"), ("dark", "accent", "d-accent")]
HEX = re.compile(r"#[0-9A-Fa-f]{6}")


def line_re(name):
    return re.compile(r"(^[ \t]*--" + re.escape(name) + r":[ \t]*)(#[0-9A-Fa-f]{6})(;)", re.M)


def read(html):
    """index.html 에 적힌 여섯 색."""
    theme = {"light": {}, "dark": {}}
    for scheme, part, name in KEYS:
        found = line_re(name).findall(html)
        if len(found) != 1:
            sys.exit(f"--{name} 줄이 {len(found)}번 나옴: index.html 의 테마 줄을 확인할 것")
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


def check(theme):
    """꼴이 맞는 테마만 돌려준다(여섯 색 모두 #RRGGBB)."""
    clean = {"light": {}, "dark": {}}
    bad = []
    for scheme, part, name in KEYS:
        value = (theme.get(scheme) or {}).get(part) if isinstance(theme.get(scheme), dict) else None
        if isinstance(value, str) and HEX.fullmatch(value.strip()):
            clean[scheme][part] = value.strip().upper()
        else:
            bad.append(f"{scheme}.{part}={value!r}")
    if bad:
        sys.exit("색 꼴(#RRGGBB)이 아닌 값이 있어 고치지 않음: " + ", ".join(bad))
    return clean


def low_contrast(theme):
    low = []
    for scheme in ("light", "dark"):
        for part in ("ink", "accent"):
            ratio = contrast(theme[scheme][part], theme[scheme]["bg"])
            if ratio < 4.5:
                low.append(f"{scheme} {part} {theme[scheme][part]} / bg {theme[scheme]['bg']} = {ratio:.1f}")
    return low


def apply(html, theme):
    for scheme, part, name in KEYS:
        html, n = line_re(name).subn(lambda m: m.group(1) + theme[scheme][part] + m.group(3), html)
        if n != 1:
            sys.exit(f"--{name} 줄을 {n}번 고침: index.html 의 테마 줄을 확인할 것")
    return html


def main():
    args = sys.argv[1:]
    force = "--force" in args
    args = [a for a in args if a != "--force"]
    path = ROOT / "index.html"
    if "--html" in args:
        i = args.index("--html")
        path = pathlib.Path(args[i + 1])
        del args[i:i + 2]
    html = path.read_text(encoding="utf-8")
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
        sys.exit("대비가 4.5 에 못 미쳐 고치지 않음(--force 로 넘길 수 있음): " + "; ".join(low))
    if theme == now:
        print("테마 최신: index.html 에 적힌 색과 같음")
        return
    path.write_text(apply(html, theme), encoding="utf-8")
    changed = [f"--{name} {now[scheme][part]} → {theme[scheme][part]}" for scheme, part, name in KEYS if now[scheme][part] != theme[scheme][part]]
    print(f"테마 고침({path.name}): " + ", ".join(changed) + ("; 대비 낮음: " + "; ".join(low) if low else ""))


if __name__ == "__main__":
    main()
