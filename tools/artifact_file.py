"""원본 페이지(Claude artifact)에 올릴 파일을 만든다: 받아 둔 원본 페이지 파일의 본문을 index.html 의 CV-BODY 표시 사이 본문으로 갈아 끼운다.

사용법: python3 tools/artifact_file.py <받아 둔 원본 페이지 파일> <낼 파일>

tools/sync_body.py 의 반대 방향이다(저장소의 index.html 을 먼저 고쳤을 때 쓴다, CV_갱신절차.md 5절).
받아 둔 파일의 앞(<title>Hyeongjin Kim</title> 앞에 플랫폼이 붙인 머리)과 뒤(</body> 부터)는 그대로 두고 그 사이만 바꾼다.
본문은 저장소 것을 통째로 쓴다, Working Papers 절과 테마 여섯 색과 Last updated 도 저장소 값이 들어간다
(원본 페이지는 열 때 Dropbox 와 자료 저장소에서 다시 그리므로 파일에 적힌 값은 바탕일 뿐이고, 저장소 쪽이 늘 같거나 앞선다).
낸 파일은 tools/check_page.py --html <낸 파일> 로 한 번 본 뒤 올린다.
"""
import pathlib
import sys

import sync_body

ROOT = pathlib.Path(__file__).resolve().parent.parent
TITLE = "<title>Hyeongjin Kim</title>"


def repo_body():
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    s, e = html.find(sync_body.START), html.find(sync_body.END)
    if s < 0 or e < 0 or e < s:
        sys.exit("index.html 에서 CV-BODY 표시를 찾지 못함")
    return html[html.index("\n", s) + 1:e].rstrip("\n")


def build(stored):
    i, j = stored.find(TITLE), stored.rfind("</body>")
    if i < 0 or j < i or stored.count(TITLE) != 1:
        sys.exit("받아 둔 파일이 원본 페이지 파일의 꼴이 아님(<title>Hyeongjin Kim</title> 한 번, 그 뒤에 </body>)")
    old = stored[i:j]
    gap = old[len(old.rstrip("\n")):]  # 본문 끝과 </body> 사이의 줄바꿈은 받아 둔 파일대로
    return stored[:i] + repo_body() + gap + stored[j:]


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    out = build(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    pathlib.Path(sys.argv[2]).write_text(out, encoding="utf-8")
    print(f"원본 페이지 파일: {sys.argv[2]} ({len(out.encode('utf-8')):,} bytes)")


if __name__ == "__main__":
    main()
