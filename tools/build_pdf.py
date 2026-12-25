"""index.html 을 A4 PDF 로 찍는다(CV 의 PDF 판, 파일 이름 Hyeongjin_Kim_CV.pdf).

사용법
  python3 tools/build_pdf.py [낼 파일]            # 기본은 저장소 폴더의 Hyeongjin_Kim_CV.pdf (git 에는 넣지 않음, .gitignore)
  python3 tools/build_pdf.py --local-fonts [낼 파일]   # 글꼴 주소에 닿지 않는 작업 공간에서: python3 tools/webfonts.py 로 받아 둔 글꼴을 물려서 찍음

필요한 것
  - pip install playwright
  - 컴퓨터에 깔린 Chrome(GitHub Actions 의 ubuntu-latest 에는 이미 있음), 다른 실행 파일을 쓰려면 환경 변수 CHROME_PATH 에 경로

규칙(CV_갱신절차.md 9절)
  - 꼴은 index.html 의 @page 와 @media print 가 정한다(A4, 한 단, 모든 탭의 절을 페이지 순서대로, 밝은 색), 이 스크립트는 찍기만 한다
  - 쪽 아래의 이름과 쪽 번호(쪽/전체)도 index.html 의 @page 가 그린다(여백 상자 @bottom-left, @bottom-right, 본문과 같은 글꼴),
    그래서 Chrome 131 이상이 필요하고 이 스크립트는 머리말과 꼬리말을 따로 넣지 않는다, 쪽 여백은 index.html 의 @page 와 같은 값을 쓴다
  - 누리집 글꼴(jsDelivr 의 Computer Modern, Google Fonts 의 나눔명조)이 다 내려오지 않으면 실패로 끝낸다(대체 글꼴로 찍힌 PDF 를 올리지 않으려는 것),
    --local-fonts 로 찍을 때도 받아 둔 글꼴이 다 물렸는지 같은 검사를 한다, 올리는 PDF 는 --local-fonts 없이 찍는다(tools/publish_pdf.sh)
  - 올리기는 tools/publish_pdf.sh 가 한다(GitHub Release cv-pdf 의 파일을 바꿔 끼움)
"""
import os
import pathlib
import sys

from playwright.sync_api import sync_playwright

import webfonts

ROOT = pathlib.Path(__file__).resolve().parent.parent
DEFAULT_OUT = ROOT / "Hyeongjin_Kim_CV.pdf"
MARGIN = {"top": "15mm", "right": "16mm", "bottom": "17mm", "left": "16mm"}  # index.html 의 @page 와 같게
# 페이지가 쓰는 글꼴(굵기, 크기, 이름)과 검사에 쓸 글자
FONTS = [
    ("400 18px 'Computer Modern'", "Aa"),
    ("italic 400 18px 'Computer Modern'", "Aa"),
    ("700 18px 'Computer Modern'", "Aa"),
    ("400 15px 'Computer Modern Typewriter'", "Aa"),
    ("400 14px 'Nanum Myeongjo'", "가나"),
]
LOAD_FONTS = """async (fonts) => {
  const missing = [];
  for (const [spec, sample] of fonts) {
    let faces = [];
    try { faces = await document.fonts.load(spec, sample); } catch (e) {}
    if (!faces.length) missing.push(spec);
  }
  await document.fonts.ready;
  return missing;
}"""


def main():
    args = [a for a in sys.argv[1:] if a != "--local-fonts"]
    local_fonts = "--local-fonts" in sys.argv[1:]
    out = pathlib.Path(args[0]) if args else DEFAULT_OUT
    with sync_playwright() as p:
        exe = os.environ.get("CHROME_PATH")
        opts = ["--no-sandbox"] if hasattr(os, "geteuid") and os.geteuid() == 0 else []
        browser = p.chromium.launch(executable_path=exe, args=opts) if exe else p.chromium.launch(channel="chrome", args=opts)
        page = browser.new_page()
        if local_fonts:
            webfonts.route(page)
        page.goto((ROOT / "index.html").as_uri(), wait_until="load")
        page.emulate_media(media="print")
        missing = page.evaluate(LOAD_FONTS, FONTS)
        if missing:
            browser.close()
            sys.exit("글꼴이 내려오지 않아 PDF 를 만들지 않음: " + ", ".join(missing))
        sections = page.evaluate("Array.from(document.querySelectorAll('.main > .section')).filter(s => getComputedStyle(s).display !== 'none').length")
        page.pdf(path=str(out), format="A4", prefer_css_page_size=True, print_background=True, margin=MARGIN,
                 display_header_footer=False, outline=True, tagged=True)
        browser.close()
    print(f"PDF: {out} ({out.stat().st_size:,} bytes, 절 {sections}개)" + (", 받아 둔 글꼴로 찍음" if local_fonts else ""))


if __name__ == "__main__":
    main()
