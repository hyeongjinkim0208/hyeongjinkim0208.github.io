"""누리집 글꼴을 컴퓨터에 받아 두고 Playwright 화면에 물려 준다(글꼴 주소에 닿지 않는 작업 공간에서 점검하고 PDF 를 찍을 때).

사용법
  python3 tools/webfonts.py            # tools/.webfonts 에 글꼴 꾸러미를 받음(npm), 이미 받은 판이 맞으면 그대로 둠
  python3 tools/webfonts.py --where    # 받아 둔 자리를 보임(없으면 실패로 끝남)

쓰는 곳: tools/check_page.py --local-fonts, tools/build_pdf.py --local-fonts

규칙(CV_갱신절차.md 10절)
  - 받는 꾸러미와 판은 index.html 이 가리키는 것과 같다: computer-modern, katex 는 jsDelivr 의 npm 주소가 가리키는 바로 그 npm 꾸러미이고,
    나눔명조는 Google Fonts 가 주는 것과 같은 조각을 담은 @fontsource/nanum-myeongjo 이다
  - index.html 의 글꼴 판을 바꾸면 아래 PACKAGES 도 같이 고친다(tools/check_page.py 가 index.html 의 주소와 이 표가 맞는지 본다)
  - 받아 둔 글꼴은 git 에 넣지 않는다(.gitignore 의 tools/.webfonts/)
  - 물려 줄 때는 글꼴 주소만 받아 둔 파일로 답하고, 그 밖의 바깥 주소는 모두 끊는다(화면이 바깥에 닿지 않게)
"""
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIR = ROOT / "tools" / ".webfonts"
NM = DIR / "node_modules"
PACKAGES = {"computer-modern": "0.1.3", "katex": "0.16.22", "@fontsource/nanum-myeongjo": "5.3.1"}
JSDELIVR = "https://cdn.jsdelivr.net/npm/"
GOOGLE_CSS = "https://fonts.googleapis.com/css2?family=Nanum+Myeongjo"
KO_FILES = "https://webfonts.invalid/nanum-myeongjo/files/"  # 받아 둔 나눔명조 조각을 가리키는 지어낸 주소, route() 만 답한다
TYPES = {".woff2": "font/woff2", ".woff": "font/woff", ".ttf": "font/ttf", ".css": "text/css"}


def installed():
    """꾸러미가 모두 적힌 판으로 받아져 있는지."""
    for name, version in PACKAGES.items():
        meta = NM / name / "package.json"
        if not meta.is_file() or json.loads(meta.read_text(encoding="utf-8")).get("version") != version:
            return False
    return True


def install():
    if installed():
        return False
    DIR.mkdir(parents=True, exist_ok=True)
    subprocess.run(["npm", "install", "--prefix", str(DIR), "--no-audit", "--no-fund", "--silent"]
                   + [f"{name}@{version}" for name, version in PACKAGES.items()], check=True)
    if not installed():
        sys.exit("글꼴 꾸러미를 받지 못함: " + str(DIR))
    return True


def korean_css():
    """Google Fonts 의 나눔명조 글꼴 선언과 같은 구실을 하는 선언(받아 둔 조각을 가리킴)."""
    css = (NM / "@fontsource/nanum-myeongjo/400.css").read_text(encoding="utf-8")
    return css.replace("url(./files/", f"url({KO_FILES}")


def local_file(url):
    """글꼴 주소에 해당하는 받아 둔 파일(없으면 None)."""
    url = url.split("?")[0].split("#")[0]
    if url.startswith(JSDELIVR):
        m = re.fullmatch(r"((?:@[^/@]+/)?[^/@]+)@([^/]+)/(.+)", url[len(JSDELIVR):])
        if not m or PACKAGES.get(m.group(1)) != m.group(2):
            return None
        f = (NM / m.group(1) / m.group(3)).resolve()
        return f if f.is_file() and NM.resolve() in f.parents else None
    if url.startswith(KO_FILES):
        f = (NM / "@fontsource/nanum-myeongjo/files" / url[len(KO_FILES):]).resolve()
        return f if f.is_file() and NM.resolve() in f.parents else None
    return None


def route(page):
    """page 의 글꼴 요청을 받아 둔 파일로 답하게 한다, 그 밖의 바깥 주소는 끊는다."""
    if not installed():
        sys.exit("받아 둔 글꼴이 없음: 먼저 python3 tools/webfonts.py 를 돌릴 것")
    cors = {"access-control-allow-origin": "*"}

    def handler(r):
        url = r.request.url
        if url.startswith(("file:", "data:", "about:", "blob:")):
            return r.continue_()
        if url.startswith(GOOGLE_CSS):
            return r.fulfill(body=korean_css(), content_type="text/css", headers=cors)
        f = local_file(url)
        if f:
            return r.fulfill(path=str(f), content_type=TYPES.get(f.suffix, "application/octet-stream"), headers=cors)
        return r.abort()

    page.route("**/*", handler)


if __name__ == "__main__":
    if sys.argv[1:] == ["--where"]:
        if not installed():
            sys.exit("받아 둔 글꼴이 없음: python3 tools/webfonts.py")
        print(NM)
    elif sys.argv[1:]:
        sys.exit(__doc__)
    else:
        print(("글꼴을 받음: " if install() else "글꼴이 이미 있음: ") + str(NM))
