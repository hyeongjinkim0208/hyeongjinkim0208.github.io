# CV 갱신 절차 점검표

영문 CV 페이지를 고칠 때마다 이 순서대로 처리한다

## 1. 파일 위치

- 원본은 Claude artifact "Hyeongjin Kim"(https://claude.ai/artifact/WTGE4GsR2NqgDpkA1C8RHE)이다
- 공개 페이지는 GitHub Pages 주소 https://hyeongjinkim0208.github.io/ 이고 저장소는 hyeongjinkim0208/hyeongjinkim0208.github.io 이다
- Google Sites에는 공개 페이지 주소만 링크하고 내용은 따로 고치지 않는다
- 저장소 index.html 에서 `<!-- CV-BODY-START` 와 `<!-- CV-BODY-END -->` 사이는 원본 페이지 본문과 늘 같아야 한다, 예외는 Working Papers 절, Work in Progress 절(목차 줄의 hidden 포함), "Last updated" 줄(7절), 테마 여섯 색 줄(10절)로 저장소 쪽이 앞설 수 있다
- 표시 바깥(문서 머리 부분, meta 설명, 끝 태그)은 저장소에서만 관리한다
- Working Papers 절과 Work in Progress 절은 논문 상태 기록 `Dropbox/Research/working/_paper_status.json`(Research milestone 상황판이 읽는 파일)에서 `tools/build_working_papers.py` 로 만든다, 두 절은 손으로 고치지 않는다(7절)
- CV 쪽 반영 기록과 CV 표기 덮어쓰기는 `Dropbox/Research/working/_cv_entries.json` 에 둔다, 상태 파일은 여러 세션이 함께 고치므로 CV 작업에서는 읽기만 한다
- PDF 판은 페이지 왼쪽의 Download CV (PDF) 단추가 가리키는 파일이다(GitHub Release `cv-pdf` 의 `Hyeongjin_Kim_CV.pdf`), 손으로 만들지 않고 저장소 Actions 가 index.html 이 바뀔 때마다 다시 찍어 바꿔 끼운다(9절)

## 2. 고치기 전 확인

- 원본 페이지 최신본을 먼저 읽는다
- 저장소를 받아 index.html 표시 사이 본문이 원본과 같은지 확인한다
- 둘이 다르면 어느 쪽이 최신인지 먼저 확인하고, 임의로 한쪽을 덮어쓰지 않는다
- 새로 넣을 사실(투고일, 학술지명, 과제번호, 쪽수, DOI)은 메일, 원고, 증빙 파일에서 확인한 값만 쓴다

## 3. 표기 기준

- About은 1인칭(I)으로 쓴다, 두 문단으로 쓴다(큰 글씨 머리 문단과 자료, 방법을 적는 한 문단, HJ 선택 2026-12-25), 직위와 학위는 왼쪽 이름 아래와 Appointments, Education 절에 있으므로 About 에 되풀이하지 않는다
- 학위는 미국식으로 적는다(공학 학사는 B.S.)
- 지도교수와 공저자 전봉걸은 "Bong Guel Chun"으로 적는다
- 페이지에는 한글을 적지 않는다(HJ 결정 2026-12-25): 국문 이름, 국문 직함, 국문 원제를 모두 뺐고 국문 발표물은 영문 제목만 적는다, 아래 줄들의 국문 원제 규칙은 다시 넣을 때를 위한 기록이다(뺀 글은 2026-12-25 이전 커밋의 index.html 에 있음)
- 위탁 기관은 실제 수행 센터가 아니라 상위 기관 약어로 적는다(LIMAC은 KRILA, LOMAC은 LOFA)
- 연도 칸은 게재 연도, Forthcoming, Revise and resubmit, Under review, Submitted, Draft(Working Papers 의 투고 전 초고), In progress(Work in Progress 절) 중 하나로 쓴다
- 연구비는 지원 기관, 재원 부처, 과제번호를 함께 적는다(예: National Research Foundation of Korea (NRF), funded by the Ministry of Education · NRF-2023S1A5B5A19093456)
- 논문으로 받은 상은 수여 기관 뒤에 수상 논문 제목을 for “제목” 꼴로 붙인다, 제목은 Journal Articles 절의 영문 제목과 글자까지 같게 적는다
- 원고번호(manuscript number)는 CV에 넣지 않는다
- MRTC 발간물은 연구원 시리즈 이름으로 적는다: MRTC Research Report Series(연구보고서, Basic 은 붙이지 않음), MRTC Policy Report Series(정책보고서), MRTC Working Paper Series(워킹페이퍼), 브리프는 MRTC Issue Brief, MRTC Statistics Brief, MRTC Brief (Issue) 그대로
- MRTC 발간물에는 시리즈 이름 뒤에 발간번호를 "No. 2025-09" 꼴로 붙인다, 번호는 연구원 누리집 발간물 상세 화면의 발간번호나 발간본 파일 이름에서 확인한 값만 쓰고 과제 폴더 번호(R9, R11 등)는 발간번호와 다를 수 있으니 그대로 옮기지 않는다(2024년 이민과 경제(I)는 폴더 24-R9, 발간번호 2024-03), 발간 전 과제는 HJ 가 알려 준 번호를 쓴다
- MRTC 발간물의 국문 원제는 연구원 누리집 발간물 상세 화면의 제목에 맞춘다, 띄어쓰기도 그대로 옮기고 부제 앞에만 쌍점을 둔다, 새 발간물을 올릴 때는 상세 화면에서 발간번호, 제목, 저자를 한 번에 확인한다, 원제의 낱말이 바뀌어 뜻이 달라지면 영문 제목도 같이 고친다
- Policy Research Reports 의 저자 표시는 HJ 의 역할에 따라 셋으로 적는다: HJ 가 연구책임(PM, 1저자)이고 공동 저자가 있으면 "with 이름"으로 공동 저자를 적고, HJ 단독이면 아무 표시도 하지 않으며, HJ 가 공동연구진으로 참여한 과제에만 co-authored 를 붙인다, 역할과 공동 저자는 발간된 것은 누리집 상세 화면의 저자(책임, 공동), 발간 전인 것은 평가본 원고 표지(수탁 과제는 제출문)의 연구책임자와 공동연구자로 확인한다, 발간 전 과제의 국문 원제와 영문 제목도 평가본 표지와 영문 인용 표기(Citation)를 따른다, 착수 단계 계획서는 최종 연구진과 다를 수 있어 쓰지 않는다, 연구보조원과 조사수행기관은 적지 않고, 영문 이름은 평가본 표지의 표기를 쓰며 표기가 없으면 본인이 쓰는 표기를 확인해 적는다
- Journal Articles 와 Policy Research Reports 절 머리에는 설명 글을 두지 않는다(HJ 결정 2026-11-24)
- Working Papers 의 학술지 이름은 수정 요청(Revise and resubmit)부터 적는다, Submitted 와 Under review 는 연도 칸의 상태만 보이고 학술지 이름과 투고 연월은 적지 않는다(HJ 결정 2026-12-25)
- Working Papers 는 대표작을 앞 묶음(Selected)에, 나머지를 뒤 묶음(Other working papers)에 둔다, 대표작은 _cv_entries.json 의 featured 에 보일 순서대로 적고 요약은 붙이지 않는다(HJ 결정 2026-12-25, 지금은 park, thresholds, zone_cross), 절 머리에는 초고를 요청하면 보내 준다는 안내 한 줄을 둔다, 원고 PDF 링크는 두지 않는다(HJ 가 올리기로 정하면 그때 더함)
- 공저 원고의 저자 줄은 "with 이름" 꼴로 이름을 다 적는다(with Junyoung So, Chung Choe, and Heonjae Song), 머리글자로 줄이지 않는다
- DOI 가 없는 국내 학술지 논문은 doi 줄 자리에 KCI 논문 화면 주소를 "KCI ART…" 로 적는다(재정학연구 18(1)), DOI 는 게재본 첫 쪽이나 학술지 화면에서 확인한 값만 쓴다
- 학술지 논문의 국문 원제와 영문 학술지 이름은 게재본 첫 쪽에 맞춘다(한국경제연구는 Journal of Korean Economic Studies, 원제의 조사 하나도 게재본대로)
- 왼쪽 연락처 아래에는 PDF 판 단추와 ORCID(0009-0001-0714-5371) 단추를 둔다
- Presentations 절은 연도별 한 줄에 행사 이름만 적는다, 발표 제목, 날짜, 장소는 적지 않는다(HJ 결정 2026-12-25, 목록이 길어지지 않게), 한 해 안에서는 학회를 앞에 두고 포럼과 세미나를 뒤에 둔다
- Presentations 에는 프로그램, 결과보고, 주최 쪽 메일에서 HJ 가 발표자로 확인된 행사만 올린다(공동 발표 포함), 토론만 맡은 행사는 Professional Service 의 Discussant 에 적는다, 비공개 토론회와 원내 전문가 토론회도 행사 이름은 올린다(HJ 결정 2026-12-25, 이름만 보이고 내용은 드러나지 않음), 발표 자료와 원고는 링크하지 않는다
- Professional Service 절은 심사한 학술지(Referee), 토론을 맡은 학회(Discussant), 자문한 기관(Advisory)을 이름만 적는다, 세부 내용과 연도는 적지 않는다(HJ 결정 2026-12-25), Advisory 에는 심사위원, 평가위원, 면접위원으로 참여한 기관도 넣는다
- Working Papers 와 Work in Progress 의 제목은 Title Case 로 적고, 학술지가 붙이는 접두어(JUE Insight: 등)와 국문 메모는 뺀다, 원고 제목이 다른 꼴이면 _cv_entries.json 의 overrides 에 CV 표기를 적는다, 가제인 원고는 내부 약칭이 아니라 주제가 드러나는 짧은 제목을 같은 자리에 적는다(Work in Progress 절 머리에 제목이 잠정이라는 안내가 있음)

## 4. 논문 상태가 바뀔 때

- 아래 사건이 생기면 상태 파일의 그 원고 줄을 먼저 고친다(원고 폴더 세션의 CLAUDE.md 규칙), Working Papers 절과 Work in Progress 절은 거기서 자동으로 따라온다
  - 제목 확정이나 변경 → title(CV 표기가 다르면 _cv_entries.json 의 overrides 에 그 원고의 title)
  - 투고 → stage review, submitted_on, target_journal, 연도 칸은 Submitted, 설명 줄은 없다(학술지 이름과 투고 연월은 CV 에 보이지 않음, 3절)
  - 심사 시작(데스크 통과) → stage 는 review 그대로 두고 events 에 그 학술지의 "심사 시작" 줄(날짜, 저널)을 더한다, 연도 칸은 Under review, 설명 줄은 없다
  - 수정 요청 → stage rr, 설명은 "Revise and resubmit, *학술지명*"
  - 채택 → stage accepted, 설명은 "*학술지명*, forthcoming"
  - 게재 → stage published, 스크립트가 Working Papers 에서 빼고 알려 주면 Journal Articles 로 손으로 옮기고 권, 호, 쪽수, DOI를 넣는다
  - 상태 파일에 원고 줄이 생기면(설계 단계, 저자 미정 포함) → Work in Progress 절에 In progress 로 자동으로 오른다, 저자 줄이 없으면 단독으로 읽히므로 공저가 정해지면 _cv_entries.json 의 overrides 에 그 원고의 authors("with ...")를 적는다
  - 통합본(원고 항목 7번)이 done 이 되면 → Working Papers 절로 옮겨 가고 연도 칸은 Draft
  - 원고마다 CV 등재 여부를 따로 묻거나 cv.list 를 고칠 필요가 없다(2026-11-21), 일부러 감추려면(보류한 원고 등) _cv_entries.json 의 overrides 에 그 원고의 hide 를 true 로 적는다, list 는 쓰지 않는다
- 항목을 옮기거나 더하면 섹션 제목 옆 개수 표시도 함께 고친다(Working Papers 와 Work in Progress 는 스크립트가 고침)

## 5. 반영 순서

- Working Papers 나 Work in Progress 가 바뀔 때: 할 일이 없다, 상태 파일만 고치면 GitHub 자동 반영이 다음에 돌 때 공개 페이지를 고치고(예약은 10분마다이나 실제로는 몇 시간에 한 번, 7절), 원본 페이지는 Claude 안에서 열 때 Dropbox 에서 바로 다시 그린다, 급하면 GitHub 저장소 Actions 탭의 Sync Working Papers 에서 Run workflow 를 누른다
- 다른 절이 바뀔 때: 원본 페이지를 고쳐 다시 게시하고, 게시한 본문 파일로 `python3 tools/sync_body.py <본문 파일>` 을 실행해 index.html 표시 사이를 교체한다, 이때 Working Papers 절과 Work in Progress 절, 테마 여섯 색은 index.html 에 있던 것을 그대로 두고 "Last updated" 는 늦은 달을 쓴다
- 저장소의 index.html 을 먼저 고쳤을 때는 반대로 `python3 tools/artifact_file.py <받아 둔 원본 페이지 파일> <낼 파일>` 로 원본 페이지에 올릴 파일을 만든다, 받아 둔 파일의 머리와 꼬리는 그대로 두고 본문만 저장소 것으로 바꾼다
- 원본 페이지를 다시 게시할 때는 capabilities 를 빼고 게시해 Dropbox 설정(mcp: Dropbox 의 fetch 와 create_file)과 자료 저장소 설정(db, 테마 색을 담음, 10절)을 그대로 둔다
- 올리기 전에 `python3 tools/check_page.py` 로 점검한다(6절), 저장소의 index.html 과 원본 페이지에 올릴 파일을 둘 다 본다
- `git diff` 로 의도한 줄만 바뀌었는지 확인한다
- 바뀐 내용을 한 줄로 적어 main에 커밋하고 push한다
- 1–2분 뒤 공개 주소에서 바뀐 항목이 보이는지 확인한다
- index.html 을 올리면 Actions 의 Build CV PDF 가 PDF 판을 다시 찍는다(9절), Actions 탭에서 초록 표시를 확인한다

## 6. 마무리 확인

- 왼쪽 "Last updated" 의 월을 고친 달로 맞춘다
- 섹션 개수 표시와 실제 항목 수가 같은지 본다
- 투고 원고, CV, 다른 문서 사이에 이름 철자나 과제번호가 다르게 적힌 곳이 있으면 알린다
- `python3 tools/check_page.py` 를 돌려 마지막 줄이 ALL PASSED 인지 본다(HJ 요청 2026-12-25, 점검 스크립트를 저장소에 둠), 원본 페이지에 올릴 파일은 `--html <파일>` 로 한 번 더 본다, 틀린 줄만 보려면 `-q`
- 글꼴 주소(jsDelivr, Google Fonts)에 닿지 않는 작업 공간에서는 먼저 `python3 tools/webfonts.py` 로 글꼴을 받아 두고(`tools/.webfonts`, git 에는 넣지 않음) `--local-fonts` 를 붙인다, PDF 의 쪽수와 글꼴까지 보려면 `--pdf` 를 더한다(pypdf 필요)
- 점검은 묶음으로 나뉜다: 파일 글(static), 꼴과 넘침과 남는 폭(look), 탭과 절과 개수 표시(tabs), 바로가기의 지금 보는 절 표시(marks), 인쇄(print), Theme 판(theme), 자동 반영이 테마 요청을 다루는 규칙(sync), `--only static,theme` 처럼 골라 돌릴 수 있다
- 받아 둔 `_paper_status.json`, `_cv_entries.json` 사본을 `--status`, `--entries` 로 주면 Claude 안에서 다시 그리는 목록이 정적 목록과 같은지도 본다(live), 이 사본은 비공개 자료라 저장소 밖에 둔다
- 점검의 기대값은 내용이 아니라 꼴에서 온다(절, 항목 수, 색을 페이지에서 읽어 서로 맞는지 봄), CV 내용을 고칠 때는 점검을 고치지 않고 꼴을 일부러 바꿀 때(글꼴, 굵기, Theme 판의 안내 글)만 `tools/check_page.py` 의 해당 줄을 같이 고친다
- Theme 판과 실시간 목록은 `window.claude` 를 흉내 낸 것으로 보므로 실제 Claude 화면의 동작(Dropbox 허락 창 등)은 이 점검으로 확인되지 않는다

## 7. Research milestone 연계

- 상태 파일의 원고 줄은 title, authors, stage, target_journal, submitted_on, milestones, events 와 `cv` 칸(hide, title, authors, journal)을 가진다, 원고 폴더 세션이 고치는 값이다
- overrides 에 적은 원고는 상태 파일의 cv 칸을 통째로 갈음한다(칸별로 합치지 않음), cv 칸에 있던 값 가운데 계속 쓸 것은 overrides 에도 적는다
- 등재 판정(2026-11-21): 먼저 hide 가 true 면 올리지 않는다, stage 가 review, rr, accepted 이거나 통합본이 done 이거나 events 에 투고 줄이 있으면 Working Papers(한 번 투고한 원고는 재구성으로 통합본이 partial 로 돌아가도 내리지 않는다), 그 밖의 원고는 모두 Work in Progress(설계 단계와 저자 미정 포함, 같은 날 오전 HJ 결정으로 설계 확정과 저자 조건을 없앰), cv.list 는 true 든 false 든 쓰지 않는다
- 등재 규칙의 글은 이 문서 4절과 7절에만 둔다, _cv_entries.json 의 _readme 에는 옮겨 적지 않고 이 문서를 가리키게 한다(규칙이 바뀔 때 고칠 곳을 줄임)
- Work in Progress 에 올릴 원고가 없으면 스크립트가 그 절과 목차 줄에 hidden 을 붙여 감춘다, 목차 번호는 CSS 카운터라 감춘 줄을 건너뛴다
- `_cv_entries.json` 은 CV 쪽 기록이다: `overrides`(원고별 CV 표기와 hide, 있으면 상태 파일의 cv 칸 대신 씀), `featured`(Working Papers 맨 앞 Selected 묶음에 둘 대표작의 paper_id 목록, 적힌 순서대로 보임), `synced`(CV 에 올린 제목, 상태, 학술지, 날짜, 스크립트가 적음), `changelog`
- 대표작 묶음: featured 에 적힌 원고 가운데 Working Papers 에 있는 것만 Selected 묶음에 오르고 나머지는 Other working papers 묶음에 7절의 순서 규칙대로 선다, featured 가 비었거나 Working Papers 의 원고가 모두 대표작이거나 하나도 아니면 묶음 이름 없이 한 목록으로 보인다, 대표작이 게재돼 Journal Articles 로 옮겨 가면 featured 에서 지운다
- 상태 파일의 cv.synced 는 2026-10-24 판의 흔적이다, _cv_entries.json 이 있으면 쓰지 않는다
- 상황판(Research milestone)은 상태 파일과 overrides 로 CV 에 나올 값을 계산해 synced 와 비교하고, 다르면 논문별 현황 표의 CV 열에 "갱신 필요"를 보인다, 자동 반영이 한 번 돌면 사라진다, 예약은 10분마다이지만 GitHub 이 실제로는 몇 시간에 한 번만 돌리므로(2026-12-25 실행 기록 확인, 간격 4–7시간) 몇 시간 남아 있는 것은 정상이다, 하루 넘게 남아 있으면 Actions 탭에서 실패나 멈춤을 확인한다
- GitHub 자동 반영: `.github/workflows/sync-working-papers.yml` 이 예약(10분마다로 적었으나 실제로는 몇 시간에 한 번)에 따라 `tools/dropbox_sync.py` 를 돌린다, Dropbox API 로 두 파일을 받아 스크립트를 돌리고, 새 테마 요청이 있으면 테마 여섯 색도 옮기고(10절), index.html 이나 `tools/theme_state.json` 이 바뀌면 커밋해 push 하고, synced 가 바뀌면 Dropbox 의 옛 판을 `_bak/_cv_entries_YYMMDD_v<n>.json` 으로 복사한 뒤 덮어쓴다(받은 뒤 누가 고쳤으면 덮어쓰지 않고 다음 회차에 다시 함), 마지막 단계에서 PDF 판을 맞춘다(9절)
- overrides 나 featured 를 손으로 고칠 때는 규칙 폴더 dropbox_작업규칙.md 대로 그날 첫 수정 전에 `_bak/_cv_entries_YYMMDD.json` 사본을 한 번 남기고 제자리에서 고친다, 고친 뒤 스크립트를 한 번 돌려 synced 까지 맞추거나 자동 반영을 기다린다
- 자동 반영에 쓰는 열쇠는 저장소 Settings → Secrets and variables → Actions 의 DROPBOX_APP_KEY, DROPBOX_APP_SECRET, DROPBOX_REFRESH_TOKEN 이다, Dropbox 앱 이름은 hj-cv-sync
- 자동 반영이 실패하면 GitHub 이 메일로 알린다, 저장소에 60일 동안 커밋이 없으면 GitHub 이 예약 실행을 멈추므로 그런 메일이 오면 Actions 탭에서 다시 켠다
- 원본 페이지(artifact)의 Working Papers 절과 Work in Progress 절은 Claude 안에서 열면 Dropbox 의 두 파일을 읽어 같은 규칙으로 다시 그린다, 처음 열 때 Dropbox 사용을 묻는다, Claude 밖이나 공개 페이지에서는 저장된 정적 목록을 보인다
- 스크립트 사용법: `--check` 는 고치지 않고 갱신이 필요한 줄만 보여 준다, `--status <경로>` 와 `--entries <경로>` 로 두 파일 위치를 바꾼다(기본 ~/Dropbox/Research/working/), `--html <파일>` 로 원본 페이지 본문 파일도 함께 고친다, `--no-mark` 는 HTML 만 고친다, `--today` 로 날짜를 정한다
- 순서 규칙: Working Papers 는 Forthcoming → Revise and resubmit → Under review → Submitted(둘 다 투고일 늦은 것부터) → Draft, Draft 와 Work in Progress 안에서는 stage 순(투고 준비 → 집필 → 분석 → 설계, 같으면 상태 파일 순서), 대표작 묶음 안에서는 featured 에 적힌 순서
- 등재 판정과 Under review 판정은 스크립트(placement, under_review), 원본 페이지와 index.html 의 실시간 스크립트(place, underReview), 상황판의 CV 열(cv_sync)이 같은 규칙으로 한다(Under review 는 stage review, events 의 event 나 note 에 "심사 시작" 또는 "under review", 저널명이 target_journal 과 같고 날짜가 submitted_on 이후), 셋 중 하나만 고치면 CV 열에 갱신 필요가 계속 남는다
- 화면에 보이는 꼴(설명 줄, 대표작 묶음, 절 머리 안내)은 스크립트(entry, render)와 실시간 스크립트(rowEl, render) 두 곳에 같은 규칙으로 있다, 하나만 고치면 공개 페이지와 Claude 안의 원본 페이지가 달라진다
- Submitted 와 Under review 의 학술지 이름과 투고일은 화면에만 보이지 않고 상태 파일과 synced 에는 그대로 있다, 그래서 상황판 CV 열의 비교(제목, 상태, 학술지)는 표기 규칙이 바뀌어도 그대로다
- 데스크 리젝 뒤 다른 학술지로 옮기면 상태 파일의 target_journal 과 submitted_on 만 고치면 된다, overrides 에 옛 학술지가 남아 있으면 지운다

## 8. 탭 구성

- 본문은 네 탭으로 나뉘고 한 번에 한 탭의 절만 보인다(HJ 선택 2026-12-25, 페이지가 길어 스크롤이 많다는 이유): About(about, appointments, education, honors, service), Research(publications, working-papers, work-in-progress, presentations), Policy Reports(reports, books), Other(projects)
- 본문 안에서 Presentations 절은 Books 다음, Professional Service 절은 Honors 다음에 있다, 그래서 모든 절이 페이지 순서대로 나오는 PDF 판에서는 발표가 보고서와 책 뒤, 수상 앞에 온다
- 어느 절이 어느 탭에 드는지는 `<main>` 첫머리 스크립트의 TABS 표 한 곳에서만 정한다, 절을 더하거나 옮기면 그 표와 바로 아래 `#nav` 줄(탭 안 바로가기)만 고친다
- 탭 줄(`#tabs`)과 탭 안 바로가기(`#nav`)는 `<main>` 맨 위 `nav.tabbar` 에 있고 스크롤해도 화면 위에 붙는다, 절이 하나뿐인 탭에서는 바로가기 줄이 보이지 않는다, 예전에 왼쪽에 있던 Contents 목록은 없앴다
- `#nav` 의 Working Papers 와 Work in Progress 줄은 `<a href="#working-papers">`, `<a href="#work-in-progress">` 꼴 그대로 둔다, 속성을 더하면 tools/build_working_papers.py 와 tools/sync_body.py 가 줄을 찾지 못해 Work in Progress 줄을 하나 더 만든다, 두 절의 `<section ...>` 여는 줄과 들여쓰기도 그대로 둔다
- 한 단으로 보이는 좁은 화면(880px 이하, 휴대폰)에서는 탭 줄이 페이지 맨 위에 오고, 이름과 연락처, Last updated 는 About 탭에서만 보인다(HJ 결정 2026-12-25, 탭이 연락처 아래에 있어 처음 화면에서 잘 보이지 않았음), 넓은 화면은 왼쪽에 이름과 연락처, 오른쪽 본문 위에 탭 줄 그대로다, 좁은 화면에서는 `.rail` 과 `.main` 이 display: contents 라 그 안의 묶음이 한 줄로 늘어서고 탭 줄만 order 로 앞에 온다
- 주소 끝에 탭 이름(#about, #research, #policy, #other)이나 절 이름(#working-papers 등)을 붙이면 그 탭과 절이 바로 열린다
- 탭 안 바로가기는 창 위에서 20–30% 자리를 지나는 절을 지금 보는 절로 표시한다, 페이지 끝에서는 짧은 마지막 절(Presentations, Professional Service)이 그 자리까지 올라오지 못하므로 주소에 적힌 절이 화면에 보이면 그 절을, 아니면 그 탭의 마지막 절을 표시한다(2026-12-25, 두 절을 더한 뒤 앞 절이 표시되던 것을 고침), 탭의 첫 절보다 위에 있을 때(휴대폰 About 탭의 이름과 연락처 자리)는 첫 절을 표시한다
- 인쇄할 때와 스크립트가 돌지 않는 화면에서는 탭과 관계없이 모든 절이 보인다
- 탭 안 바로가기의 이름은 탭 이름과 겹치지 않게 About 절은 Overview, Policy Research Reports 절은 Reports 로 적는다, Presentations 절은 Talks, Professional Service 절은 Service 로 줄여 적는다(휴대폰에서 바로가기가 한 줄에 다 들어가게), 좁은 화면(520px 이하)에서는 Honors & Grants 의 & Grants 와 Journal Articles 의 Journal 을 감춘다(`.wide`), 바로가기 앞의 번호는 넓은 화면(1040px 초과)에서만 보인다
- Other 탭은 Other Research Projects 절을 담는다, 지금 경력에서 비중이 낮은 내용이라 Projects 대신 Other 로 부른다(HJ 결정 2026-12-25)

## 9. PDF 판

- 파일은 GitHub Release `cv-pdf` 의 `Hyeongjin_Kim_CV.pdf` 이고 주소는 https://github.com/hyeongjinkim0208/hyeongjinkim0208.github.io/releases/download/cv-pdf/Hyeongjin_Kim_CV.pdf 이다, 페이지 왼쪽의 Download CV (PDF) 단추가 이 주소를 가리킨다(원본 페이지 안에서는 인쇄와 내려받기가 막혀 있어 같은 단추가 공개 판 PDF 를 새 창으로 연다)
- PDF 는 git 에 넣지 않는다(.gitignore), Working Papers 가 바뀔 때마다 다시 찍히므로 한 번에 0.5MB 남짓이라 저장소에 쌓으면 해마다 수백 MB 까지 늘 수 있다, Release 의 파일을 바꿔 끼우는 방식이라 주소는 늘 같다
- 꼴은 index.html 의 `@page` 와 `@media print` 가 정한다: A4, 한 단, 0.74 배율(본문이 10pt 가 되는 값), 탭과 관계없이 모든 절을 페이지 순서대로, 화면이 어두운 색이어도 밝은 색, 탭 줄과 Copy 단추와 링크 단추는 감추고 이름 아래에 누리집 주소와 ORCID 한 줄을 보인다, 줄 하나(.row)는 쪽 사이에서 갈라지지 않는다, 쪽 아래의 이름과 쪽 번호도 `@page` 의 여백 상자(@bottom-left, @bottom-right)가 본문과 같은 글꼴로 그린다, 브라우저에서 바로 인쇄해도 같은 꼴이다
- 찍기는 `tools/build_pdf.py`(Playwright 로 Chrome 을 띄워 인쇄, 머리말과 꼬리말은 따로 넣지 않음, 여백 상자를 그리려면 Chrome 131 이상)가 하고, 누리집 글꼴(10절)이 다 내려오지 않으면 실패로 끝낸다
- 올리기는 `tools/publish_pdf.sh` 가 한다: index.html 의 지문(sha256)이 Release 의 `source.sha256` 과 같으면 아무것도 하지 않고, 다르면 다시 찍어 두 파일을 바꿔 끼운다, Release 가 없으면 만든다
- 도는 때: index.html 이나 두 스크립트가 main 에 올라올 때(`.github/workflows/build-pdf.yml`), Working Papers 자동 반영의 마지막 단계(Actions 가 한 push 는 다른 워크플로를 깨우지 않아 따로 부름), Actions 탭 Build CV PDF 의 Run workflow
- 절을 더하거나 꼴을 바꾼 뒤에는 PDF 를 내려받아 쪽 나눔과 글꼴을 한 번 본다, 컴퓨터에서 미리 찍어 보려면 `pip install playwright` 뒤 `python3 tools/build_pdf.py`, 글꼴 주소에 닿지 않는 곳에서는 `python3 tools/webfonts.py` 로 글꼴을 받은 뒤 `--local-fonts` 를 붙인다(받아 둔 글꼴을 화면에 물려 찍고 글꼴 검사도 그대로 함), Release 에 올리는 PDF 는 늘 `--local-fonts` 없이 Actions 가 찍는다

## 10. 글꼴과 색

- 글꼴은 TeX 의 Computer Modern 한 벌이다(HJ 결정 2026-12-25): 본문과 제목은 CMU Serif(보통, 기울임, 굵게), 라벨(탭, Contact 같은 작은 머리, 묶음 이름, 단추)은 같은 글꼴의 작은 대문자, 전자우편과 전화번호와 DOI 는 타자기체, 한글은 쓰지 않아 국문 글꼴(나눔명조)은 부르지 않는다
- 글꼴 파일은 본문 머리의 `@font-face` 다섯 줄이 판 번호를 붙여 부른다: jsDelivr 의 `computer-modern@0.1.3`(CMU Serif 네 벌)과 `katex@0.16.22`(KaTeX_Typewriter), 판 번호를 붙이지 않은 주소는 쓰지 않는다
- CMU Serif 는 TrueType 윤곽 파일을 쓴다, CFF 윤곽 파일(@fontsource/cmu-serif)은 Chrome 이 PDF 에 Type 3 로 싣는 것을 확인했다(2026-12-25), 글꼴을 바꿀 때는 PDF 의 글꼴 목록에 Type 3 가 없는지 본다
- 글꼴을 바꾸면 `tools/build_pdf.py` 의 FONTS(내려받기 검사 목록), `@page` 여백 상자의 글꼴 이름, `tools/webfonts.py` 의 PACKAGES(받아 둘 꾸러미와 판)도 같이 고친다
- 작은 대문자는 글꼴의 smcp 기능으로 나온다(`font-variant-caps: small-caps`), 단추처럼 대문자가 섞인 라벨은 `text-transform: lowercase` 를 같이 쓴다(글꼴의 c2sc 표에 대문자 I 가 없어 all-small-caps 로는 I 만 크게 나옴)
- 줄 제목(.t)과 저자 줄은 보통 굵기다, 저자 줄의 본인 이름도 굵게 하지 않는다(HJ 요청 2026-12-25, `<span class="me">` 표시는 그대로 둠), 굵은 것은 절 제목(h2)뿐이다
- 색은 테마 여섯 색으로 정한다: 밝은 화면과 어두운 화면마다 바탕, 글자, 강조 세 색이고 본문 스타일 머리의 `--l-bg`, `--l-ink`, `--l-accent`, `--d-bg`, `--d-ink`, `--d-accent` 여섯 줄이 그 값이다, 줄과 밑줄과 옅은 바탕은 여섯 색에서 섞어 만들므로(color-mix) 따로 적지 않는다
- 기본값은 강조색 없이 글자색 하나다(HJ 결정 2026-12-25, 민트색을 빼고 검정으로, 어두운 화면도 그에 맞춤): 밝은 화면은 종이색 바탕(#F8F7F4)에 먹색 글자(#1B1A18), 어두운 화면은 그 반전(바탕 #181715, 글자 #EDE9E0)이다
- 흐린 글자색은 두지 않는다(HJ 결정 2026-12-25): 모든 글자가 글자색 하나이고, 지금 보는 탭은 아래 줄로, 지금 보는 바로가기는 밑줄로 표시한다
- 링크는 색 대신 가는 밑줄로 알아보게 한다(인쇄에서는 밑줄을 뺌)
- 인쇄와 PDF 는 밝은 화면의 글자색과 강조색을 흰 바탕에 쓴다
- 테마는 HJ 가 원본 페이지에서 직접 고른다(HJ 요청 2026-12-25): 왼쪽 단의 Theme 판(원본 페이지에서만 보이고 공개 페이지에서는 감춰짐)에서 여섯 색을 고르면 화면에 바로 보이고, Save 를 누르면 그 페이지의 자료 저장소(db 의 `settings/theme`, 소유자만 씀)에 남는다, 판에는 밝은 화면과 어두운 화면 미리보기, 미리 맞춘 색(Ink, Navy, Brick), 글자와 바탕의 대비 표시가 있다, 넓은 화면에서 판을 펴면 왼쪽 단이 창보다 길어질 수 있어 판을 편 동안에는 왼쪽 단이 그 자리에서 스크롤된다
- 글자나 강조색의 대비가 4.5 에 못 미치면 Save 가 눌리지 않는다, 공개 페이지로 옮기는 쪽(`tools/apply_theme.py` 의 MIN_CONTRAST)과 같은 기준이다
- Save 는 공개 페이지와 PDF 까지 이어진다(HJ 요청 2026-12-25): 자료 저장소에 쓴 뒤 같은 색을 Dropbox 의 `/Research/working/_cv_theme/theme_YYMMDD_HHMMSS.json`(Asia/Seoul 시각) 요청 파일로 새로 만든다(Dropbox 커넥터의 create_file, 있는 파일은 건드리지 않음), 처음 쓸 때 Claude 가 Dropbox 에 쓰는 것을 허락할지 물을 수 있다(플랫폼 설명에 따른 것), 넘기지 못하면 판이 까닭(허락 필요, Dropbox 다시 연결, 폴더 없음 등)을 적고 Save 를 다시 누르면 다시 넘긴다, 자료 저장소의 request 칸이 넘긴 요청 파일 이름이고 null 이면 아직 넘기지 못한 것이다
- 요청은 GitHub 자동 반영(7절)이 옮긴다: `tools/dropbox_sync.py` 가 그 폴더에서 가장 늦게 올라온 요청 하나를 보고, `tools/theme_state.json` 에 적힌 마지막 요청보다 늦으면 색 꼴(#RRGGBB)과 대비 4.5 를 본 뒤 index.html 의 여섯 줄을 고치고 그 기록을 `tools/theme_state.json` 에 적어 함께 커밋한다, PDF 도 같은 회차에 다시 찍힌다, 기준에 맞지 않는 요청은 옮기지 않고 기록에 refused 로 남긴다, 폴더가 없거나 요청을 읽지 못하면 그 회차는 테마만 건너뛰고 Working Papers 반영은 그대로 한다
- 예약 실행이 몇 시간에 한 번이라 Save 뒤 공개 페이지가 바뀌기까지 몇 시간 걸릴 수 있다, 급하면 Actions 탭 Sync Working Papers 의 Run workflow 를 누르거나 Claude 에게 테마 반영을 요청한다
- 요청 파일은 읽기만 하고 지우지 않으므로 Save 한 번에 작은 파일이 하나씩 쌓인다, 정리는 HJ 가 요청할 때만 한다
- 확인한 범위(2026-12-25): 자동 반영 쪽은 Dropbox 커넥터의 create_file 로 만든 시험 요청(`theme_261225_173603.json`, 그때의 색 그대로)을 Actions 에서 끝까지 돌려 확인했다, Theme 판이 Dropbox 에 쓰는 부분은 `window.claude` 를 흉내 낸 점검(6절)으로만 보았고 실제 Claude 화면에서는 HJ 가 처음 Save 할 때 확인된다
- 기다리지 않고 바로 옮길 때는 Claude 가 한다: 원본 페이지의 `settings/theme` 을 읽어(`db_get`) `python3 tools/apply_theme.py <json 파일>` 로 index.html 의 여섯 줄을 고치고 push 한다, 이 스크립트는 `tools/theme_state.json` 에 지금 시각을 적어 Dropbox 에 남아 있는 옛 요청이 나중에 색을 되돌리지 않게 한다
- Theme 판을 거치지 않고 색을 고쳤으면(HJ 가 채팅으로 색을 정해 준 경우 등) 같은 색을 원본 페이지의 `settings/theme` 에도 쓴다(`db_write`, request 칸에는 "by hand"), 그러지 않으면 원본 페이지가 예전에 저장된 색을 덧입혀 공개 페이지와 달라 보인다
- 원본 페이지 파일에 적힌 여섯 색은 저장소보다 뒤처져 있을 수 있다(자동 반영은 저장소만 고침), 원본 페이지는 저장된 색을 열 때 덧입히므로 보이는 색은 같고, 원본 페이지 파일을 다시 올릴 때 저장소 값으로 맞춰진다(5절), `tools/sync_body.py` 는 저장소의 여섯 색을 그대로 둔다
- 원본 페이지의 선언(capabilities)은 mcp(Dropbox 의 fetch 와 create_file)와 db(settings 는 소유자만 씀) 둘이다, Theme 판의 스크립트와 판의 꼴은 본문에 있어 공개 페이지에도 같은 글이 들어가지만 `window.claude` 가 없어 돌지 않는다
- 이름 줄, 탭 줄, 탭 안 바로가기는 한 줄에 딱 맞지 않게 10px 쯤은 남긴다(브라우저마다 글자 폭이 조금씩 달라 이름이 두 줄로 넘어가는 것을 미리보기에서 봄, 이름 39px 에서 넓은 화면의 남는 폭 13px, 가장 적게 남는 곳은 360px 화면 About 바로가기의 10px), 점검(`tools/check_page.py` 의 SPARE)은 9.5px 을 기준으로 본다
- 글자 크기는 본문 18px(520px 이하 17.5px)이고 인쇄는 0.74 배율이라 10pt 다, Computer Modern 은 글자 폭이 넓어 고치기 전보다 휴대폰에서 탭마다 4–9% 길다(390×844 화면에서 About 4.3 → 4.6화면, Research 6.3 → 6.6, Policy Reports 5.2 → 5.4, Other 6.2 → 6.7)

## 수정 이력

- 2026-10-17: 점검표 작성, index.html 에 본문 표시와 sync_body.py 추가
- 2026-10-24: Working Papers 절을 논문 상태 기록에서 만드는 tools/build_working_papers.py 추가, 1절·3절·4절·5절을 그에 맞춰 고치고 7절(Research milestone 연계)을 더함, 첫 실행으로 Economics Letters 와 Journal of Urban Economics 투고(2026-10-24)를 Submitted 로, ai words·firm productivity·investment rnd 의 제목을 현재 원고 제목으로, immigrant inflow 를 In progress 로 더함(8편 → 9편)
- 2026-10-29: 상태 파일이 바뀌어도 CV 가 따라오지 않던 문제를 고침, CV 반영 기록을 _cv_entries.json 으로 떼고 스크립트는 상태 파일을 읽기만 하게 바꿈, 산업단지(JPubE 투고), 빵집 거리 제한(JUE 리젝 뒤 IJIO 투고, 새 제목), 자동화(새 제목)를 반영
- 2026-10-29(오후): GitHub 자동 반영(10분마다)을 더하고, 원본 페이지 Working Papers 절은 Dropbox 에서 바로 그리게 함, sync_body.py 는 Working Papers 절을 저장소 쪽으로 둠, 1절, 5절, 7절 고침
- 2026-11-03: 연도 칸에 Under review 를 더함(심사 시작 event 로 판정, 스크립트·원본 페이지·상황판 CV 열에 같이 반영), About 에 연구 흐름 문단(지역·재정 → 이민 → IO 와 측정)을 더함, 3절, 4절, 7절 고침
- 2026-11-21: CV 등재를 자동 판정으로 바꾸고 Work in Progress 절을 더함(HJ 결정: 설계 확정과 저자 결정이면 Work in Progress, 통합본이면 Working Papers, 투고 전 초고의 연도 칸은 Draft), cv.list 는 미리 올리는 스위치로만 남기고 hide 를 더함, 목차 번호를 CSS 카운터로 바꿈, 스크립트·실시간 스크립트·상황판 CV 열·sync_body.py 에 같이 반영, 1절, 3절, 4절, 5절, 7절 고침, 첫 실행으로 auto·firm productivity·investment rnd 는 Draft, manuprotection 은 Work in Progress 로 옮기고 factory thresholds 를 Work in Progress 에 더함
- 2026-11-21(오전, 두 번째): 설계 단계와 저자 미정 원고도 Work in Progress 에 올리기로 함(HJ 결정), 설계 확정과 저자 조건, list 스위치를 없애고 hide 만 남김, 절 머리 안내를 design 포함으로 고침, fireworks 와 reallocation 을 Work in Progress 에 더함(2편 → 4편), firm productivity 의 새 제목 반영, 4절, 7절 고침
- 2026-11-22: About 을 HJ 가 준 글로 바꿈(네 문단, 첫 문단은 큰 글씨 머리 문단), 칩을 Research fields(Public Economics, Urban and Regional Economics, Labor Economics)와 Research interests(Place-based Policy, Immigration, Firm Behavior) 두 줄로 나눔
- 2026-11-24: Policy Research Reports 절의 MRTC 발간물 표기를 연구원 시리즈 이름으로 맞춤(MRTC Basic Research Report 9건 → MRTC Research Report Series, MRTC Policy Report → MRTC Policy Report Series, MRTC Working Paper → MRTC Working Paper Series), 3절에 표기 기준을 더함
- 2026-11-24(두 번째): MRTC 발간물 14건에 발간번호를 붙임, 2026년 5건(연구보고서 2026-05, 2026-13, 2026-11, 2026-17, 브리프 2026-02)은 HJ 가 알려 준 값, 2024–2025년 9건은 연구원 누리집 발간물 화면과 발간본 파일 이름으로 확인(연구보고서 2025-09, 2025-10, 2025-02, 2024-03, 2024-07, 정책보고서 2024-02, 이슈브리프 2024-06, 워킹페이퍼 2024-01, 통계브리프 2024-07), 3절에 번호 기준을 더함
- 2026-11-24(세 번째): MRTC 발간물의 국문 원제와 공저 표시를 연구원 누리집 등록 내용에 맞춤, 원제 7건(2025-10 외국인주민 집중거주지역, 2025-02 국내 외국인 유학생, 2024-07 돌봄서비스 외국인력 정책 전망, 2024-02 정책보고서 연구개발에 미치는 영향과 향후 과제, 2024-03 이민과 경제(I), 통계브리프 2024-07 등록 공장과 연도 괄호 앞 빈칸, 브리프 2026-02 두뇌유출), 공저 표시 2건(연구보고서 2025-09 공동 소준영, 정책보고서 2024-02 공동 전봉걸), 돌봄 보고서 영문 제목에서 Introducing 을 뺌, 국민연금 추납 브리프(2026-03)는 누리집 브리프 목록 첫 화면에 없어 그대로 둠, 3절에 기준을 더함
- 2026-11-24(네 번째): Policy Research Reports 의 저자 표시를 HJ 의 역할로 나눔(HJ 결정: PM 과제는 with 이름, 참여 과제는 co-authored), 연구보고서 2025-09 는 with Junyoung So, 정책보고서 2024-02 는 with Bong Guel Chun 으로 바꾸고 연구보고서 2026-05 에 with Heonjae Song 을 더함(연구사업계획서의 공동연구 기준), PM 과제인 연구보고서 2026-13(공동 최서리, 송헌재, 강덕수)과 법무부 수탁 외국인 유입 적정규모(공동연구원 12인)는 영문 표기와 적는 방식을 HJ 에게 확인한 뒤 반영하기로 함, 3절 기준을 고침
- 2026-11-24(다섯 번째): 평가본 원고 표지로 연구진을 다시 확인함, 연구보고서 2026-05 는 HJ 단독이라 with Heonjae Song 을 지우고(착수 단계 계획서의 공동연구는 최종 연구진과 달랐음), 2026-13 에 with Seori Choi, Heonjae Song, and Deoksoo Kang 을 더하고, 법무부 수탁 외국인 유입 적정규모에는 제출문의 공동연구원 10인을 모두 적음(조사수행기관 케이스탯리서치와 연구보조원은 적지 않음, 영문 표기 가운데 평가본과 공개 자료로 확인한 것은 Seori Choi, Chang Won Lee, Seunghoon Han 이고 나머지는 HJ 확인 대기), Journal Articles 와 Policy Research Reports 절 머리 설명 글을 뺌(HJ 결정), 3절 기준을 고침
- 2026-11-24(여섯 번째): 연구보고서 2026-13 의 제목을 평가본에 맞춤(국문 "글로벌 인재 유치를 위한 주요국의 전략과 조세제도 및 시사점", 영문은 평가본 영문 인용 표기의 "Global Talent Attraction Strategies and Tax Systems of Major Countries and Their Implications for Korea"), 2026-05 는 평가본과 같아 그대로 둠, 3절에 발간 전 과제의 제목 기준을 더함
- 2026-12-25: 법무부 수탁 2건(외국인 유입 적정규모 산정 및 외국인 유입의 경제·사회적 영향 분석, 취업비자 임금요건 기준 연구)을 Forthcoming 에서 2026 으로 바꿈(HJ 요청), 발간본 제출문으로 제목과 연구진을 확인함(둘 다 2026. 11. 제출, 발간등록번호 11-1270000-100079-01, 11-1270000-100080-01), 임금요건의 국문 원제를 발간본 표지대로 "취업비자 임금요건 기준 연구"로 고치고 영문 제목도 A Study on Wage Requirement Standards for Work Visas 로 맞춤(HJ 결정), 2026년 묶음에서는 두 보고서를 브리프 앞에 두고 발간 전인 상생협약 과제는 Forthcoming 묶음 끝으로 올림
- 2026-12-25(두 번째): Other Research Projects 의 개수 표시를 39에서 35로 고침(목록은 처음 올린 2026-09-28 부터 35건, HJ 확인), 본문 머리에 Claude 검색용 설명 줄(meta claude:search)을 더함
- 2026-12-25(세 번째): 본문을 네 탭(About, Research, Policy Reports, Other)으로 나눔(HJ 선택, 휴대폰에서 약 20화면이던 길이가 탭마다 4–7화면), 왼쪽 Contents 목록을 없애고 본문 위에 탭 줄과 탭 안 바로가기를 둠, 8절(탭 구성)을 더함, tools 의 두 스크립트는 고치지 않음(apply_html 을 사본에 돌려 확인)
- 2026-12-25(네 번째): 좁은 화면(휴대폰)에서 탭 줄을 페이지 맨 위로 올리고 이름, 연락처, Last updated 는 About 탭에서만 보이게 함(HJ 결정), 넓은 화면은 그대로, 8절에 기준을 더함
- 2026-12-25(다섯 번째): Claude 앱처럼 화면 위 표시줄 아래까지 페이지가 그려지는 곳에서, 고정된 탭 줄 위 틈으로 본문 글자가 비쳐 보이던 것을 가림(`.tabbar::before`, HJ 가 휴대폰 화면으로 알려 줌)
- 2026-12-25(여섯 번째): CV 검토 뒤 HJ 결정으로 고침, (1) Working Papers 의 학술지 이름은 수정 요청부터 보이고 Submitted 와 Under review 는 연도 칸의 상태만 보임(투고 연월도 뺌), (2) 대표작 세 편(park, thresholds, zone_cross)을 Selected 묶음으로 앞에 두고 요약은 붙이지 않음, 절 머리에 초고 요청 안내를 둠, (3) _cv_entries.json 의 overrides 에 reallocation, manuprotection 의 Title Case 제목과 fireworks_rct 의 가제, lp 의 저자 표기(이름을 다 적음)를 더하고 featured 를 새로 둠, (4) DOI 가 없던 학술지 논문 세 편에 링크를 더함(한국스포츠산업경영학회지는 게재본 첫 쪽의 DOI, 재정학연구와 한국경제연구는 KCI 화면), (5) 왼쪽에 PDF 판 단추와 ORCID 단추를 더하고 PDF 판을 Actions 가 찍어 Release 에 올리게 함(9절), 인쇄 꼴을 A4 한 단으로 다듬음, (6) 자동 반영이 10분이 아니라 실제로는 4–7시간에 한 번 도는 것을 실행 기록으로 확인해 5절, 7절의 설명을 고침, 1절, 3절, 4절, 5절, 7절을 고치고 9절을 더함
- 2026-12-25(일곱 번째): HJ 확인 뒤 Presentations 와 Professional Service 두 절을 공개 페이지에도 넣음(여섯 번째 수정 때는 원본 페이지에만 초안으로 두었음), (1) Presentations 는 2024–2026년 10건을 연도별 한 줄로 적음, 2026년은 경제학 공동학술대회, 한국재정학회 추계학술대회, 연세대 인구와 인재 연구원 공동 학술정책포럼, 임금경제분석센터 신설 기념 세미나, 조선업 성과공유 토론회, 글로벌 우수 인재 전문가 토론회, 2025년은 한국재정학회 추계학술대회(HJ 가 알려 줘 프로그램으로 확인)와 연세대 인구와 인재 연구원 공동 학술포럼, 2024년은 서울대 국가미래전략원 공동 포럼과 국립창원대 공동 정책포럼, 프로그램과 결과보고로 발표자를 확인했고 2025년 연세대 포럼과 2024년 서울대 포럼은 프로그램에 세 사람이 함께 발표자로 올라 있어 직접 발표 여부는 HJ 확인 대기, 2025년 한국노동경제학회 하계학술대회는 프로그램에 토론자로만 올라 있어 Discussant 에만 둠, (2) 비공개 토론회 2건(2026-11-05 조선업 성과공유 토론회, 2026-11-23 글로벌 우수 인재 전문가 토론회)은 처음에 뺐다가 HJ 결정으로 이름만 넣음, 박사과정 때 발표는 Dropbox, 메일, 지원 서류에서 찾지 못해 비워 둠(2020년과 2021년 한국재정학회 추계학술대회 자료는 진행을 도운 기록이고 프로그램에 발표자로 나오지 않음), (3) Professional Service 의 Advisory 에 National Tax Service 와 Gallup Korea 를 더함(HJ 요청), (4) About 을 두 문단으로 줄임(HJ 선택), (5) 한국경제연구 41(3) 논문을 게재본 첫 쪽에 맞춤(국문 원제 "온누리상품권의 소비촉진 효과와 활성화 방안 연구", 영문 학술지 이름 Journal of Korean Economic Studies, KCI 주소 대신 게재본의 DOI), (6) Outstanding Paper Award 는 정식 이름이라 그대로 둠(HJ 확인), 수상 논문을 붙임: 2023년 줄에 운동경기부 논문(한국스포츠산업경영학회지 28(1)), 2024년 줄에 연구개발특구 논문(HJ 확인으로 두 편 가운데 뒤의 것, 시장경제연구 52(1)), 해와 논문의 짝은 HJ 가 말한 순서(운동부, 연구개발특구)대로 둔 것이라 HJ 확인 대기, (7) 탭 안 바로가기가 페이지 끝의 짧은 절을 제대로 표시하게 고침, 3절과 8절을 고침
- 2026-12-25(여덟 번째): 글꼴과 색을 바꿈(HJ 요청: 글꼴은 TeX 꼴로, 민트색은 밝은 화면과 어두운 화면 모두에서 빼고 검정으로 맞춤), (1) 글꼴을 Newsreader, Source Sans 3, IBM Plex Mono, Noto Sans KR 에서 Computer Modern(CMU Serif), KaTeX_Typewriter, 나눔명조로 바꾸고 라벨을 작은 대문자로, 탭 안 바로가기를 기울임꼴로 적음, (2) 색을 강조색 없는 먹색 한 가지로 바꾸고 링크에 가는 밑줄을 둠, 인쇄 색도 검정으로, (3) 줄 제목을 보통 굵기로 바꿈, (4) PDF 의 쪽 아래 이름과 쪽 번호를 Arial 꼬리말에서 `@page` 여백 상자로 옮겨 본문 글꼴로 찍고 인쇄 배율을 0.78 에서 0.74 로 고침(9쪽 그대로), tools/build_pdf.py 의 글꼴 검사 목록과 꼬리말을 그에 맞춤, (5) 좁은 화면의 바로가기에서 Journal 을 감추고 번호는 넓은 화면에서만 보이게 함(글자 폭이 넓어져 한 줄에 들어가지 않았음), (6) Claude 검색용 설명 줄의 꼴 설명을 고침, 10절(글꼴과 색)을 더하고 8절, 9절을 고침, 본문 내용은 바꾸지 않음, 같은 날 이름 크기를 41px 에서 39px 로 줄임(41px 은 왼쪽 단 폭 272px 에 남는 폭 없이 맞아 Claude 안 미리보기에서 두 줄로 넘어감)
- 2026-12-25(아홉 번째): HJ 요청 두 가지를 반영함, (1) 흐린 글자색을 없애 모든 글자를 글자색 하나로 맞춤(지금 보는 탭은 아래 줄, 바로가기는 밑줄로 표시, DOI 와 국문 줄과 연도 칸도 같은 색, PDF 도 같음), (2) 테마 색을 HJ 가 원본 페이지에서 직접 고를 수 있게 함: 색을 테마 여섯 색(밝은 화면과 어두운 화면의 바탕, 글자, 강조)으로 줄이고 나머지 색은 거기서 섞어 만들게 고침(옛 --muted, --faint, --surface, --accent-ink, --focus 는 없앰), 왼쪽 단에 Theme 판을 더하고(원본 페이지에서만 보임) 고른 색은 원본 페이지의 자료 저장소(db)에 둠, 원본 페이지 선언에 db 를 더함, 공개 페이지와 PDF 로 옮기는 tools/apply_theme.py 를 더함, 5절과 10절을 고침, 본문 내용은 바꾸지 않음, 같은 날 넓은 화면에서 Theme 판을 펴면 왼쪽 단이 창보다 길어져 Save 단추가 화면 밖에 놓이는 것을 고침(판을 편 동안 왼쪽 단이 그 자리에서 스크롤됨)
- 2026-12-25(열 번째): HJ 요청 세 가지를 반영함, (1) Journal Articles 저자 줄의 본인 이름에서 굵은 글씨를 뺌, (2) Theme 판에서 Save 를 누르면 공개 페이지와 PDF 까지 따라가게 함: 판이 고른 색을 Dropbox 의 `/Research/working/_cv_theme` 에 요청 파일로 남기고(원본 페이지 선언의 Dropbox 도구에 create_file 을 더함, 폴더를 새로 만듦), 자동 반영(`tools/dropbox_sync.py`)이 가장 늦은 요청을 `tools/apply_theme.py` 의 기준으로 옮겨 `tools/theme_state.json` 에 적음, 대비가 4.5 에 못 미치는 색은 판에서 Save 가 눌리지 않게 함, `tools/sync_body.py` 가 저장소의 여섯 색을 그대로 두게 함, (3) 그동안 작업 공간에만 있던 점검 스크립트를 `tools/check_page.py` 하나로 묶어 저장소에 넣음: 기대값을 내용이 아니라 꼴에서 읽게 고쳐 쓰고 비공개 자료(논문 상태 기록)의 경로는 선택 인자로 뺌, 글꼴 주소에 닿지 않는 곳에서 쓰는 `tools/webfonts.py`(글꼴을 받아 화면에 물림)와 저장소 본문으로 원본 페이지 파일을 만드는 `tools/artifact_file.py` 를 더함, `tools/build_pdf.py` 의 `--local-fonts` 는 받아 둔 글꼴을 물려 찍는 뜻으로 바꿈, 그 밖에 점검에서 드러난 것 하나를 고침(휴대폰 About 탭에서 맨 아래에 있다가 맨 위로 한 번에 올라가면 바로가기 표시가 마지막 절에 남던 것, 첫 절보다 위에서는 첫 절을 표시), 저장소에 잘못 들어가 있던 `tools/__pycache__` 의 파일을 뺌, 1절, 5절, 6절, 7절, 8절, 9절, 10절을 고침, 본문 내용은 바꾸지 않음
- 2026-12-25(열한 번째): HJ 요청으로 페이지의 한글을 모두 뺌: 이름 아래 국문 이름, Appointments 의 국문 직함, 학위논문과 학술지 논문과 보고서와 책의 국문 원제 32줄, 맨 아래 안내는 "Works published in Korean are listed with English titles." 로 고침, 나눔명조 글꼴 링크와 `--ko` 글꼴 묶음, `tools/build_pdf.py` 와 `tools/webfonts.py` 와 `tools/check_page.py` 의 나눔명조 줄도 뺌(점검은 페이지에 한글이 없는지를 봄), 3절과 10절을 고침
