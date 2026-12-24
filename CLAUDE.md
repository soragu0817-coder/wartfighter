# wartfighter — 후한의원 천안점 편평사마귀·쥐젖·잡티 제거 사이트 작업 규칙

후한의원 천안점(대표원장 구소라 한의사)의 편평사마귀·쥐젖·비립종·검버섯·점 제거 전문 사이트. 정적 사이트이며 `python3 build.py`로 `docs/`를 만들고, main 브랜치에 푸시하면 GitHub Pages에 반영된다.
- 주소: https://wartfighter.kr (GitHub Pages, 저장소 soragu0817-coder/wartfighter)
- 도메인을 사면 `build.py`의 `SITE["base_url"]`을 `https://도메인`으로, `SITE["domain"]`을 도메인으로 바꾸고 빌드한다(→ `docs/CNAME` 생성).
- `static/` 폴더 파일(네이버·구글 확인 파일 등)은 빌드 때 사이트 맨 위에 그대로 복사된다. 지우지 않는다.
- 페이지 구성: 메뉴마다 따로 된 페이지다(한 페이지에 이어 붙이지 않는다).
  - `content/index.html` 첫 화면(히어로 + 메뉴 안내 카드)
  - `content/pages/*.html` 메뉴별 페이지: wart(편평사마귀란, 맨 아래 전후사진) / treatment(치료방법) / cost(비용) / skintag(쥐젖) / milium(비립종) / sk(검버섯·주근깨·흑자·기미, 맨 아래 검버섯 전후사진) / mole(점) / cases(전후사진 모음) / faq / access(오시는 길·상담 예약). 머리말에 path·nav·label·title·description·h1·lead.
  - `content/doctor.html` 의료진 소개 — 원장 칼럼 목록(/column/) 맨 위에 고정.
  - `content/cta.html` 모든 페이지 맨 아래 상담 배너.
  - 메뉴 순서는 `build.py`의 `NAV`.
- 전후사진 추가: `assets/cases/`에 `이름-before.jpg`/`이름-after.jpg`(같은 크기·같은 부위 위치로 맞춰 자름)로 넣고 본문에서 `{assets}/cases/파일명`으로 쓴다. `<figcaption><b>부위 · 기간</b> YY.MM.DD → YY.MM.DD</figcaption>` 형식. 해당 질환 페이지 맨 아래와 cases.html 둘 다에 넣는다. (`assets/images/`에 파일을 넣으면 모든 이미지가 로컬로 바뀌니 사례 사진은 넣지 않는다.)
- 이미지: `assets/images/`에 파일(logo.png, hero-main.jpg, treatment-co2.jpg, treatment-eryag.jpg, skintag-intro.jpg, doctor-gu.jpg, wart1~4-before/after.jpg)을 넣으면 자동으로 그쪽을 쓴다. 폴더가 비어 있으면 hoocawart.com의 같은 이름 이미지를 불러온다.
- hoocawart.com과 구성은 같지만 문장은 다르게 쓴다(검색 중복 문서 방지). hoocawart.com 문장을 그대로 복사하지 않는다.

## 칼럼 쓰는 법
- 파일: `content/column/YYYY-MM-DD-영문슬러그.html`
- 머리말: `path`(`column/영문-슬러그/`), `kind: "column"`, `date`, `title`, `h1`, `description`, `summary`(목록에 보일 한 줄), `note`(선택: 위험 신호 안내)
- 주제: `content/column-questions.md`의 아직 쓰지 않은 질문 하나. 환자가 AI나 검색창에 실제로 물어볼 구체적인 질문. 제목(H1)은 그 질문 그대로.
- 발행하면 그 질문을 `- [x] 질문 (발행일, /column/슬러그/)`로 바꾼다.
- 분야: 편평사마귀(가장 많이) / 쥐젖 / 비립종 / 검버섯(지루각화증) / 점·돌출점 / 한관종 / 피지선증식증 / 흑자. 최근 2개와 같은 세부 항목은 피한다.
- 지역 키워드: 천안이 기본, 아산·평택은 가끔 자연스럽게(방문 동선·주말 진료 같은 맥락에서만). title, description, FAQ 한 곳 정도.
- 구조: 굵은 결론(`<p class="answer">`) → 공감 도입 → 원인/설명 → 표 또는 목록 → 진료실에서 하는 것(병변 감별, CO2·어븀야그 역할 나눔 등은 간단히) → 정리 → FAQ 2~3개(`<details class="faq"><summary>질문</summary><div>답</div></details>`, 마지막 질문에 "천안")
- 칼럼 아래에는 비용 보기·이벤트 링크가 자동으로 붙는다.
- 분량: 본문 1,500~2,500자.
- hoosora.kr 칼럼과 같은 질문을 같은 문장으로 쓰지 않는다. 겹치는 주제라도 관점과 문장을 다르게.

## 글투
- 건강 정보 위주, 환자 질문에 답하는 Q&A 흐름, 따뜻하고 다정한 말투, 어려운 용어는 쉽게.
- 사례는 노골적으로 쓰지 않는다("진료실에서 이런 질문을 자주 받습니다" 수준).
- 원장님은 한의사다. 피부과를 권하는 문장은 쓰지 않는다. 점이 빠르게 변하거나 피가 나는 등 위험 신호는 "미루지 말고 진료를 받아 정확히 확인하세요"처럼 진료과를 지목하지 않고 안내.

## 반드시 지킬 것 (의료광고법·정확성)
- 칼럼 본문에 치료 후기, 전후 비교, 효과 보장·단정 표현("완치", "100%", "최고", "1위", "부작용 없음", "흉터 없음") 금지
- 다른 의료기관·치료법 비하 금지
- 칼럼 본문에는 가격을 적지 않는다(가격은 비용 페이지 /cost/와 이벤트 페이지에만).
- 확인되지 않은 시술명·장비명·경력을 지어내지 않는다. 장비는 CO2레이저, 어븀야그(Er:YAG) 레이저, 아그네스(한관종·피지선증식증), 532nm 색소 레이저(주근깨·흑자·검버섯)만. 한관종·피지선증식증 시술로 피파침도 있다.
- 병변별 방법: 돌출점·진피내모반은 침으로 제거(레이저 아님). 작고 납작한 점은 CO2·어븀야그. 흑자는 532nm(어븀야그 아님). 주근깨는 532nm. 검버섯은 CO2·어븀야그·532nm 중 병변에 적합한 것.
- 기간·횟수는 "보통", "경우가 많습니다"처럼 범위로.

## 확인된 사실
- 주소: 충남 천안시 동남구 만남로 52 문타워 3층 (천안종합버스터미널 앞)
- 전화 041-622-7073 / 평일 10:30–20:30(점심 13:30–14:30), 토·일 10:00–16:00
- 주차: 건물 기계식(RV·SUV 불가), 신부동 제5공영주차장 이용 시 주차권 지급
- 시술 진행: 편평사마귀 시술 중 통증이 있으면 잠시 쉬어 가며 진행, 개수가 많으면 부위를 나눠 진행 가능 (원장님 확인 2026-12-24)
- 상담·예약: 상담 신청 버튼(상단 메뉴·첫 화면·하단 고정바)은 https://ca.hooclinic.co.kr/clinicPriceSide/reservation.php (build.py `SITE["reservation"]`, 본문에서는 `{reservation}`) · 이벤트 https://ca.hooclinic.co.kr/clinicPrice/eventList.php?cate=1744 · 카카오톡 https://pf.kakao.com/_eNnPj · 네이버 예약 https://m.place.naver.com/hospital/37803413/booking

## 발행 순서
1. 칼럼 파일 작성 → 2. 원장님 확인 → 3. `python3 build.py` → 4. 깨진 링크 확인 → 5. 커밋(작성자 구소라 / soragu0817@gmail.com)·푸시
