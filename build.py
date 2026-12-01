#!/usr/bin/env python3
"""wartfighter — 후한의원 천안점 편평사마귀·쥐젖·잡티 제거 사이트 빌더.

content/index.html      메인(첫 화면 + 메뉴 안내)
content/pages/*.html    메뉴별 페이지 (편평사마귀란·치료방법·비용·쥐젖·비립종·검버섯·주근깨·흑자·기미·점·전후사진·FAQ·오시는 길)
content/doctor.html     의료진 소개 — 원장 칼럼 목록 맨 위에 고정
content/cta.html        모든 페이지 맨 아래 상담 배너
content/column/*.html   원장 칼럼 (맨 위 <!--meta {...} --> 머리말)
assets/                 스타일·스크립트·이미지

python3 build.py 를 실행하면 docs/ 폴더에 완성본이 만들어지고,
GitHub Pages가 main 브랜치의 docs/ 폴더를 그대로 공개합니다.
"""
import json, re, shutil, html
from pathlib import Path

ROOT = Path(__file__).parent
SRC = ROOT / "content"
OUT = ROOT / "docs"
ASSETS = ROOT / "assets"

# ── 사이트 공통 정보 (바뀌면 여기만 고치세요) ─────────────────────────
SITE = {
    # 도메인을 사면 여기를 "https://도메인" 으로 바꾸고 DOMAIN도 채우세요.
    "base_url": "https://wartfighter.kr",
    "domain": "wartfighter.kr",  # 예: "wartfighter.kr" — 채우면 docs/CNAME 이 만들어집니다.
    "site_name": "후한의원 천안점 편평사마귀·쥐젖·잡티 제거",
    "clinic": "후한의원 천안점",
    "doctor": "구소라",
    "role": "후한의원 천안점 대표원장",
    "address": "충남 천안시 동남구 만남로 52, 문타워 3층",
    "phone": "041-622-7073",
    "events": "https://ca.hooclinic.co.kr/clinicPrice/eventList.php?cate=1744",
    "reservation": "https://ca.hooclinic.co.kr/clinicPriceSide/reservation.php",
    "kakao": "https://pf.kakao.com/_eNnPj",
    "naver_booking": "https://m.place.naver.com/hospital/37803413/booking",
    "naver_place": "https://m.place.naver.com/hospital/37803413/home",
    "homepage": "https://ca.hooclinic.co.kr/",
    # 검색엔진 소유확인 코드 (등록 후 채우기)
    "naver_verify": "850a64b7210d44c034456676a3d0bb6be4ec2f9a",
    "google_verify": "d9Fah-OKH16o7hPeu9_XKfTC7OKWX8BelTWsxkhRu6c",
}

# 이미지 위치. assets/images/ 에 같은 이름의 파일을 넣으면 자동으로 그쪽을 씁니다.
IMG_FALLBACK = "https://hoocawart.com/assets/images"

NAV = [
    ("편평사마귀란", "/wart/"),
    ("치료방법", "/treatment/"),
    ("비용", "/cost/"),
    ("쥐젖", "/skintag/"),
    ("비립종", "/milium/"),
    ("검버섯·주근깨·흑자·기미", "/sk/"),
    ("점", "/mole/"),
    ("전후사진", "/cases/"),
    ("원장 칼럼", "/column/"),
    ("FAQ", "/faq/"),
    ("오시는 길", "/access/"),
]


def parse(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"\s*<!--meta\s*(\{.*?\})\s*-->\s*", text, re.S)
    if not m:
        raise SystemExit(f"머리말이 없습니다: {path}")
    return json.loads(m.group(1)), text[m.end():]


def rel(depth, href):
    """사이트 안 절대경로(/x/)를 상대경로로 — github.io 하위 주소와 도메인 모두에서 동작."""
    if not href.startswith("/"):
        return href
    prefix = "../" * depth if depth else "./"
    target = href.lstrip("/")
    anchor = ""
    if "#" in target:
        target, anchor = target.split("#", 1)
        anchor = "#" + anchor
    if target == "" or target.endswith("/"):
        target += "index.html"
    return prefix + target + anchor


def img_base(depth):
    local = ASSETS / "images"
    if local.exists() and any(local.iterdir()):
        return ("../" * depth if depth else "./") + "assets/images"
    return IMG_FALLBACK


def fill(body, depth):
    return (body.replace("{img}", img_base(depth))
                .replace("{events}", SITE["events"])
                .replace("{reservation}", SITE["reservation"])
                .replace("{assets}", ("../" * depth if depth else "./") + "assets")
                .replace("{naver_place}", SITE["naver_place"]))


def head(meta, url, depth, ld):
    e = html.escape
    v = ""
    if SITE["naver_verify"]:
        v += f'<meta name="naver-site-verification" content="{SITE["naver_verify"]}">\n'
    if SITE["google_verify"]:
        v += f'<meta name="google-site-verification" content="{SITE["google_verify"]}">\n'
    p = "../" * depth if depth else "./"
    og_img = img_base(0) if img_base(0).startswith("http") else SITE["base_url"] + "/assets/images"
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in ld)
    return f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(meta["title"])}</title>
<meta name="description" content="{e(meta["description"])}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{'article' if meta.get('kind') == 'column' else 'website'}">
<meta property="og:site_name" content="{e(SITE["clinic"])}">
<meta property="og:locale" content="ko_KR">
<meta property="og:title" content="{e(meta["title"])}">
<meta property="og:description" content="{e(meta["description"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_img}/hero-main.jpg">
<meta name="twitter:card" content="summary_large_image">
{v}<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;800&display=swap">
<link rel="stylesheet" href="{p}assets/style.css">
{lds}</head>
<body>
"""


def header(depth, current=""):
    links = "".join(
        f'<a href="{rel(depth, h)}"{" class=\"on\"" if current and h.strip("/") == current.strip("/").split("/")[0] else ""}>{t}</a>'
        for t, h in NAV)
    return f"""<header class="top">
  <div class="wrap bar">
    <a class="logo" href="{rel(depth, '/')}"><img src="{img_base(depth)}/logo.png" alt="후한의원 천안점 로고" width="36" height="36"><span>후한의원 천안점<small>HOO KOREAN MEDICAL CLINIC</small></span></a>
    <nav class="menu" id="menu">{links}<a class="cta-link" href="{SITE['reservation']}" target="_blank" rel="noopener">상담·예약</a></nav>
    <button class="burger" aria-label="메뉴 열기" onclick="document.getElementById('menu').classList.toggle('open')">☰</button>
  </div>
</header>
"""


def footer(depth):
    return f"""<div class="dock">
  <a href="{SITE['reservation']}" target="_blank" rel="noopener">상담 신청</a>
  <a href="{SITE['kakao']}" target="_blank" rel="noopener">카카오톡</a>
  <a href="{SITE['naver_booking']}" target="_blank" rel="noopener">네이버 예약</a>
  <a class="call" href="tel:{SITE['phone']}">전화 상담</a>
</div>
<footer class="foot">
  <div class="wrap">
    <p class="f-name">후한의원 천안점</p>
    <p>{SITE['address']} (천안터미널 앞) · <a href="tel:{SITE['phone']}">{SITE['phone']}</a></p>
    <p>천안·아산·평택 편평사마귀, 쥐젖, 비립종, 지루각화증(검버섯), 점, 한관종, 피지선증식증 제거 상담</p>
    <p class="copy">COPYRIGHT HOO KOREAN MEDICAL CLINIC CHEONAN. ALL RIGHTS RESERVED.</p>
  </div>
</footer>
</body>
</html>
"""


def clinic_ld():
    return {
        "@context": "https://schema.org", "@type": "MedicalClinic",
        "name": SITE["clinic"], "telephone": SITE["phone"],
        "url": SITE["base_url"] + "/",
        "address": {"@type": "PostalAddress", "streetAddress": "만남로 52 문타워 3층",
                    "addressLocality": "천안시 동남구", "addressRegion": "충청남도", "addressCountry": "KR"},
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "10:30", "closes": "20:30"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Saturday", "Sunday"], "opens": "10:00", "closes": "16:00"},
        ],
        "medicalSpecialty": "Dermatology",
    }


def faq_ld(body):
    qs = re.findall(r'<details class="faq"><summary>(.*?)</summary>\s*<div>(.*?)</div></details>', body, re.S)
    if not qs:
        return None
    strip = lambda s: re.sub(r"<[^>]+>", "", s).strip()
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": strip(q),
                            "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in qs]}


def write(path_rel, meta, body, depth, ld):
    url = SITE["base_url"] + "/" + path_rel
    out = OUT / path_rel / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    body = fill(body, depth)
    # 본문 안 사이트 내부 링크(/x/)도 상대경로로
    body = re.sub(r'href="(/[^"]*)"', lambda m: f'href="{rel(depth, m.group(1))}"', body)
    ld = [x for x in ld + [faq_ld(body)] if x]
    out.write_text(head(meta, url, depth, ld) + header(depth, path_rel) + "<main>\n" + body + "\n</main>\n" + footer(depth), encoding="utf-8")
    print("built", out.relative_to(ROOT))
    return url


def page_head(meta):
    return f"""<section class="page-head">
  <div class="wrap">
    <nav class="crumb"><a href="/">홈</a> › {html.escape(meta["nav"])}</nav>
    <p class="label">{html.escape(meta["label"])}</p>
    <h1>{html.escape(meta["h1"])}</h1>
    <p class="lead">{html.escape(meta["lead"])}</p>
  </div>
</section>
"""


def column_page(meta, body):
    date = meta["date"]
    note = f'<p class="note">{meta["note"]}</p>' if meta.get("note") else ""
    return f"""<div class="wrap article-wrap">
<nav class="crumb"><a href="/">홈</a> › <a href="/column/">원장 칼럼</a></nav>
<article class="article">
<p class="label">DOCTOR'S COLUMN · {date}</p>
<h1>{meta["h1"]}</h1>
<p class="byline">구소라 대표원장 · 후한의원 천안점</p>
{body}
{note}
</article>
<div class="links-box">
  <p><a href="/cost/">편평사마귀·쥐젖·잡티 제거 비용 보기 ›</a></p>
  <p><a href="{SITE['events']}" target="_blank" rel="noopener">후한의원 천안점 이벤트 · 상담 신청 ›</a></p>
</div>
<p class="disclaimer">이 칼럼은 일반적인 건강 정보를 위한 글이며, 진단과 치료는 개인 상태에 따라 달라질 수 있습니다.</p>
</div>"""


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copytree(ASSETS, OUT / "assets")
    (OUT / ".nojekyll").write_text("")
    # static/ 폴더의 파일(검색엔진 확인 파일 등)은 사이트 맨 위에 그대로 복사
    for f in (ROOT / "static").glob("*"):
        if f.is_file():
            shutil.copy(f, OUT / f.name)
    if SITE["domain"]:
        (OUT / "CNAME").write_text(SITE["domain"] + "\n")

    urls = []
    cta = (SRC / "cta.html").read_text(encoding="utf-8")
    meta, body = parse(SRC / "index.html")
    urls.append(write("", meta, body + cta, 0, [clinic_ld()]))

    # 메뉴별 페이지 (content/pages/*.html)
    for f in sorted((SRC / "pages").glob("*.html")):
        m, b = parse(f)
        urls.append(write(m["path"], m, page_head(m) + b + cta, m["path"].count("/"), []))

    cols = []
    for f in sorted((SRC / "column").glob("*.html"), reverse=True):
        m, b = parse(f)
        slug = m["path"]
        ld = [{"@context": "https://schema.org", "@type": "Article", "headline": m["h1"],
               "datePublished": m["date"], "author": {"@type": "Person", "name": SITE["doctor"], "jobTitle": SITE["role"]},
               "publisher": {"@type": "MedicalClinic", "name": SITE["clinic"]}, "description": m["description"]}]
        urls.append(write(slug, m, column_page(m, b), slug.count("/"), ld))
        cols.append(m)

    if cols:
        items = "".join(
            f'<li><a href="/{c["path"]}"><span class="date">{c["date"]}</span><b>{html.escape(c["h1"])}</b>'
            f'<span class="sum">{html.escape(c.get("summary", c["description"]))}</span></a></li>' for c in cols)
        lst = f'<ul class="col-list">{items}</ul>'
    else:
        lst = '<p class="empty">첫 칼럼을 준비하고 있습니다. 궁금한 점은 상담 채널로 편하게 물어봐 주세요.</p>'
    list_meta = {"title": "원장 칼럼 | 후한의원 천안점 편평사마귀·쥐젖·검버섯",
                 "description": "후한의원 천안점 구소라 대표원장이 진료실에서 자주 받는 편평사마귀·쥐젖·비립종·검버섯 질문에 답하는 칼럼입니다. 원인, 감별, 레이저 치료, 치료 후 관리를 다룹니다."}
    doctor = (SRC / "doctor.html").read_text(encoding="utf-8")
    list_body = f"""<div class="wrap article-wrap">
<nav class="crumb"><a href="/">홈</a> › 원장 칼럼</nav>
<p class="label">DOCTOR'S COLUMN</p>
<h1>원장 칼럼</h1>
<p>진료실에서 자주 받는 질문을 편평사마귀·쥐젖·비립종·검버섯 중심으로 하나씩 정리합니다.</p>
</div>
{doctor}
<div class="wrap article-wrap">
{lst}
<p class="disclaimer">칼럼은 일반적인 건강 정보를 위한 글이며, 진단과 치료는 개인 상태에 따라 달라질 수 있습니다.</p>
</div>"""
    urls.append(write("column/", list_meta, list_body, 1, []))

    sm = "".join(f"<url><loc>{u}</loc></url>" for u in urls)
    (OUT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n', encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE['base_url']}/sitemap.xml\n", encoding="utf-8")


if __name__ == "__main__":
    main()
