#!/usr/bin/env bash
# CV 의 PDF 판을 다시 찍어 GitHub Release(cv-pdf)의 파일을 바꿔 끼운다(CV_갱신절차.md 9절)
#   bash tools/publish_pdf.sh           index.html 이 지난번 찍은 것과 같으면 아무것도 하지 않음
#   bash tools/publish_pdf.sh --force   같아도 다시 찍음
# 필요한 것: gh(로그인돼 있거나 GH_TOKEN 과 GH_REPO), python3, Chrome
# 공개 주소: https://github.com/<저장소>/releases/download/cv-pdf/Hyeongjin_Kim_CV.pdf (index.html 의 Download CV (PDF) 단추가 가리킴)
# PDF 는 git 에 넣지 않는다(Working Papers 가 바뀔 때마다 다시 찍혀 저장소가 불어나므로), Release 의 source.sha256 에 찍을 때의 index.html 지문을 적어 둔다
set -euo pipefail

TAG=cv-pdf
PDF=Hyeongjin_Kim_CV.pdf
cd "$(dirname "$0")/.."

now=$(sha256sum index.html | cut -d' ' -f1)
old=$(gh release download "$TAG" --pattern source.sha256 --output - 2>/dev/null | tr -d '[:space:]' || true)
if [ "$now" = "$old" ] && [ "${1:-}" != "--force" ]; then
  echo "PDF 최신: index.html 이 지난번 찍은 것과 같음"
  exit 0
fi

out="${RUNNER_TEMP:-$(mktemp -d)}/cv-pdf"
mkdir -p "$out"
python3 -m pip install --quiet --disable-pip-version-check playwright
python3 tools/build_pdf.py "$out/$PDF"
echo "$now" > "$out/source.sha256"

if ! gh release view "$TAG" >/dev/null 2>&1; then
  gh release create "$TAG" --latest=false --title "CV (PDF)" \
    --notes "PDF copy of the CV page (index.html), rebuilt by tools/publish_pdf.sh whenever the page changes. Not a versioned release: the file is replaced in place."
fi
gh release upload "$TAG" "$out/$PDF" "$out/source.sha256" --clobber
echo "올림: $PDF ($(stat -c %s "$out/$PDF") bytes), index.html ${now:0:12}"
