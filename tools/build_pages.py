#!/usr/bin/env python3
"""Generate all Korean and English pages of the pnu27 site.

Run from anywhere:  python3 tools/build_pages.py
Navigation, footer and page chrome are shared, so edit them here once instead of
in fourteen HTML files. Output is plain static HTML (no build step is needed to host it).
"""
import posixpath
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOMAIN = "https://pnu27.roboracer.or.kr"
DEADLINE_ISO = "2027-01-08T17:00:00+09:00"
EMAIL = "igot0824@pusan.ac.kr"
SUBJECT = "2027%20RoboRacer_%EC%B0%B8%EA%B0%80%EC%8B%A0%EC%B2%AD%20%EB%B0%8F%20%EC%A7%80%EC%9B%90%EC%84%9C_%EC%86%8C%EC%86%8D%EB%8C%80%ED%95%99_%ED%8C%80%EB%AA%85"
FILENAME_APP = "2027 RoboRacer_참가신청 및 지원서_소속대학_팀명"
FILENAME_DOC = "2027 RoboRacer_재학증명서_소속대학_팀명_성명"
HWP = "downloads/2027-roboracer-application.hwp"

FILES = {
    "home": "index.html", "about": "about.html", "timeline": "timeline.html",
    "prep": "getting-started.html", "reg": "registration.html",
    "resources": "race-resources.html", "results": "results-stream/index.html",
}
MENU = ["home", "about", "timeline", "prep", "resources", "results"]
SEQUENCE = ["home", "about", "timeline", "prep", "reg", "resources", "results"]

LABEL = {
    "ko": {"home": "홈", "about": "대회 소개", "timeline": "대회 일정", "prep": "참가 준비",
           "reg": "참가 신청", "resources": "경기 자료", "results": "결과·중계"},
    "en": {"home": "Home", "about": "About", "timeline": "Timeline", "prep": "Get Ready",
           "reg": "Register", "resources": "Race Resources", "results": "Results & Stream"},
}

UI = {
    "ko": {
        "title": "2027 RoboRacer PNU-HYUNSONG Championship",
        "desc": "2027 RoboRacer PNU-HYUNSONG Championship. 1월 17–20일 부산 BEXCO 제2전시장 5A홀. 참가 신청은 1월 8일 17시까지.",
        "skip": "본문으로 건너뛰기", "navlabel": "주 메뉴", "langlabel": "언어 선택", "menu": "메뉴",
        "series": "2027 ROBORACER KOREA RACE SERIES", "prev": "이전", "next": "다음",
        "bc": "경로", "sub": "PNU-HYUNSONG 2027",
        "contact_eyebrow": "문의처", "contact_title": "대회·참가 문의",
        "contact_org": "부산대학교 앵커사업단 미래모빌리티UIC", "tel": "전화",
        "f_event": "대회", "f_join": "참가", "f_more": "더 보기",
        "f_dl": "신청서 다운로드 (HWP)", "f_korea": "RoboRacer Korea", "f_2026": "2026 대회 아카이브",
        "f_tag": "RoboRacer Korea · 자율주행 레이싱", "f_copy": "© 2027 RoboRacer Korea. 일정 및 운영 내용은 추후 공지에 따라 변경될 수 있습니다.",
        "sitename": "2027 PNU-HYUNSONG Championship",
    },
    "en": {
        "title": "2027 RoboRacer PNU-HYUNSONG Championship",
        "desc": "2027 RoboRacer PNU-HYUNSONG Championship. January 17–20 at BEXCO Exhibition Center II, Hall 5A, Busan. Apply by 17:00 KST on January 8.",
        "skip": "Skip to main content", "navlabel": "Main navigation", "langlabel": "Select language", "menu": "Menu",
        "series": "2027 ROBORACER KOREA RACE SERIES", "prev": "Previous", "next": "Next",
        "bc": "Breadcrumb", "sub": "PNU-HYUNSONG 2027",
        "contact_eyebrow": "CONTACT", "contact_title": "Event & Registration Inquiries",
        "contact_org": "Future Mobility UIC, Pusan National University ANCHOR Project Group", "tel": "Tel.",
        "f_event": "Event", "f_join": "Join", "f_more": "More",
        "f_dl": "Application form (HWP)", "f_korea": "RoboRacer Korea", "f_2026": "2026 event archive",
        "f_tag": "RoboRacer Korea · Autonomous racing", "f_copy": "© 2027 RoboRacer Korea. Schedules and event operations may change in subsequent announcements.",
        "sitename": "2027 PNU-HYUNSONG Championship",
    },
}

# ───────────────────────── helpers ─────────────────────────

def page_path(lang, key):
    return ("en/" if lang == "en" else "") + FILES[key]


def rel(cur_path, target_path):
    start = posixpath.dirname(cur_path) or "."
    r = posixpath.relpath(target_path, start)
    if posixpath.basename(r) == "index.html" and r != "index.html":
        r = r[: -len("index.html")] or "./"
    return r


def canon(path):
    if path.endswith("index.html"):
        path = path[: -len("index.html")]
    return f"{DOMAIN}/{path}"


class Ctx:
    def __init__(self, lang, key):
        self.lang, self.key = lang, key
        self.path = page_path(lang, key)
        self.ui = UI[lang]
        self.label = LABEL[lang]

    def to(self, key):          # link to another page in the same language
        return rel(self.path, page_path(self.lang, key))

    def asset(self, p):          # link to a shared file at the site root
        return rel(self.path, p)

    def other(self):             # same page in the other language
        return rel(self.path, page_path("en" if self.lang == "ko" else "ko", self.key))


# ───────────────────────── shared chrome ─────────────────────────

def head(c, title, desc):
    ui = c.ui
    full = ui["title"] if c.key == "home" else f"{title} | {ui['sitename']}"
    og = f"{'Home' if c.lang == 'en' else '홈'} · {ui['title']}" if c.key == "home" else f"{title} · {ui['title']}"
    ko_p, en_p = page_path("ko", c.key), page_path("en", c.key)
    return f'''<!doctype html>
<html lang="{c.lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{full}</title>
  <meta name="description" content="{desc}">
  <meta name="theme-color" content="#0d2a31">
  <link rel="canonical" href="{canon(c.path)}">
  <meta property="og:title" content="{og}">
  <meta property="og:description" content="{desc}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{canon(c.path)}">
  <meta property="og:image" content="{DOMAIN}/assets/poster.png">
  <link rel="icon" href="{c.asset('assets/favicon.png')}" type="image/png">
  <link rel="stylesheet" href="{c.asset('assets/site.css')}">
  <script src="{c.asset('assets/site.js')}" defer></script>
  <link rel="alternate" hreflang="ko" href="{canon(ko_p)}">
  <link rel="alternate" hreflang="en" href="{canon(en_p)}">
  <link rel="alternate" hreflang="x-default" href="{canon(ko_p)}">
</head>
<body>
  <a class="skip-link" href="#main">{ui['skip']}</a>
'''


def nav(c):
    ui = c.ui
    cur = ' aria-current="page"'
    items = "".join(
        f'<a href="{c.to(k)}"{cur if k == c.key else ""}>{c.label[k]}</a>' for k in MENU
    )
    if c.lang == "ko":
        sw = f'<span lang="ko" aria-current="true">한국어</span><a href="{c.other()}" lang="en" hreflang="en">English</a>'
    else:
        sw = f'<a href="{c.other()}" lang="ko" hreflang="ko">한국어</a><span lang="en" aria-current="true">English</span>'
    cta_cur = ' aria-current="page"' if c.key == "reg" else ""
    items += f'<a class="menu-cta" href="{c.to("reg")}"{cta_cur}>{c.label["reg"]} →</a>'
    return f'''  <nav class="site-nav" aria-label="{ui['navlabel']}"><div class="nav-inner"><a class="brand" href="https://www.roboracer.or.kr/" aria-label="RoboRacer Korea"><span class="brand-wordmark"><b>ROBO</b>RACER<span class="brand-korea">KOREA</span></span><small>{ui['sub']}</small></a><div class="site-menu" id="site-menu">{items}</div><div class="nav-actions"><a class="nav-cta" href="{c.to('reg')}"{cta_cur}>{c.label['reg']} <span aria-hidden="true">→</span></a><div class="language-switch" role="group" aria-label="{ui['langlabel']}">{sw}</div><button class="menu-toggle" aria-expanded="false" aria-controls="site-menu" hidden>{ui['menu']} <span aria-hidden="true">☰</span></button></div></div></nav>
'''


def page_hero(c, subtitle, extra=""):
    ui = c.ui
    home = f'<a href="{c.to("home")}">{c.label["home"]}</a>'
    return f'''  <header class="hero page-hero"><div class="hero-inner"><nav class="breadcrumb" aria-label="{ui['bc']}">{home}<span aria-hidden="true">/</span><span>{c.label[c.key]}</span></nav><h1>{c.label[c.key]}</h1><p class="hero-subtitle">{subtitle}</p>{extra}</div></header>
'''


def contact_band(c):
    ui = c.ui
    return f'''<section class="contact-band" aria-labelledby="contact-title"><div><p class="eyebrow">{ui['contact_eyebrow']}</p><h2 id="contact-title">{ui['contact_title']}</h2><p>{ui['contact_org']}</p></div><div><a class="contact-email" href="mailto:{EMAIL}">{EMAIL}</a><p>{ui['tel']} <a href="tel:0515101422">051-510-1422</a> / <a href="tel:0515101322">1322</a> / <a href="tel:0515101461">1461</a></p></div></section>'''


def pager(c):
    i = SEQUENCE.index(c.key)
    parts = []
    if i > 0:
        k = SEQUENCE[i - 1]
        parts.append(f'<a class="prev" href="{c.to(k)}" rel="prev"><small>← {c.ui["prev"]}</small><strong>{c.label[k]}</strong></a>')
    if i < len(SEQUENCE) - 1:
        k = SEQUENCE[i + 1]
        parts.append(f'<a class="next" href="{c.to(k)}" rel="next"><small>{c.ui["next"]} →</small><strong>{c.label[k]}</strong></a>')
    return f'<section aria-label="Pagination"><div class="pager">{"".join(parts)}</div></section>'


def footer(c):
    ui = c.ui
    col1 = "".join(f'<a href="{c.to(k)}">{c.label[k]}</a>' for k in ["about", "timeline", "resources", "results"])
    col2 = (f'<a href="{c.to("prep")}">{c.label["prep"]}</a><a href="{c.to("reg")}">{c.label["reg"]}</a>'
            f'<a href="{c.asset(HWP)}" download>{ui["f_dl"]}</a>')
    col3 = (f'<a href="https://www.roboracer.or.kr/">{ui["f_korea"]} ↗</a><a href="https://pnu26.roboracer.or.kr/">{ui["f_2026"]} ↗</a>'
            f'<a href="mailto:{EMAIL}">{EMAIL}</a>')
    return f'''  <footer class="site-footer"><div class="footer-inner"><div><a class="footer-brand" href="https://www.roboracer.or.kr/" aria-label="RoboRacer Korea"><img src="{c.asset('assets/roboracer-wordmark.jpeg')}" alt="RoboRacer — Autonomous Racing Association" width="838" height="209" loading="lazy"></a><p><strong>{ui['sitename']}</strong></p><p>{ui['f_tag']}</p></div><div class="footer-cols"><div><h4>{ui['f_event']}</h4>{col1}</div><div><h4>{ui['f_join']}</h4>{col2}</div><div><h4>{ui['f_more']}</h4>{col3}</div></div></div><div class="footer-bottom">{ui['f_copy']}</div></footer>
'''


def poster_dialog(c, title, close, dl):
    return f'''  <dialog id="poster-dialog" aria-labelledby="poster-dialog-title"><div class="dialog-toolbar"><h2 id="poster-dialog-title">{title}</h2><form method="dialog"><button class="dialog-close" aria-label="{close}">{close} ×</button></form></div><img src="{c.asset('assets/poster.png')}" alt="{title}" width="2720" height="3840"><a href="{c.asset('assets/poster.png')}" download>{dl} ↗</a></dialog>
'''


def assemble(c, title, desc, body, hero, dialog=""):
    return head(c, title, desc) + nav(c) + hero + f'  <main id="main" class="container" tabindex="-1">{body}</main>\n' + footer(c) + dialog + "</body>\n</html>\n"


def stepper(c, current):
    L = {
        "ko": [("준비", "팀·차량·기술 점검", "prep"), ("신청", "서류 제출 · 1/8 마감", "reg"), ("대회", "1/17–20 · 부산 BEXCO", "timeline")],
        "en": [("Prepare", "Team, vehicle, tech", "prep"), ("Apply", "Submit by Jan 8", "reg"), ("Race", "Jan 17–20 · BEXCO", "timeline")],
    }[c.lang]
    lis = ""
    for n, (t, s, k) in enumerate(L, 1):
        cur = ' class="is-current" aria-current="step"' if k == current else ""
        lis += f'<li{cur}><a href="{c.to(k)}"><b>{n}</b><span><strong>{t}</strong><small>{s}</small></span></a></li>'
    return f'<div class="stepper-wrap"><ol class="stepper">{lis}</ol></div>'


def organizers(c, eyebrow, title, rows):
    dl = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in rows)
    return f'<section class="organizers" id="organizers"><div class="section-head"><p class="eyebrow">{eyebrow}</p><h2>{title}</h2></div><dl class="detail-list">{dl}</dl></section>'


# ───────────────────────── content ─────────────────────────

ORG = {
    "ko": ("주최·주관·후원", "함께 만드는 자율주행 레이스",
           [("공동 주최", "부산대학교 · 전북대학교"),
            ("공동 주관", "부산대학교 앵커사업단 · 전북대학교 앵커사업단 · UNIST · 경상국립대학교"),
            ("후원", "르노코리아")]),
    "en": ("ORGANIZERS & SPONSOR", "The people behind the race",
           [("Co-hosts", "Pusan National University · Jeonbuk National University"),
            ("Co-organizers", "Pusan National University ANCHOR Project Group · Jeonbuk National University ANCHOR Project Group · UNIST · Gyeongsang National University"),
            ("Sponsor", "Renault Korea")]),
}


def apply_banner(c, eyebrow, title, text, button):
    return f'<section><div class="apply-banner"><div><p class="eyebrow">{eyebrow}</p><h2>{title}</h2><p>{text}</p></div><a class="button" href="{c.to("reg")}">{button} <span aria-hidden="true">→</span></a></div></section>'


# ── home ──
def home(c):
    ko = c.lang == "ko"
    ui = c.ui
    T = {
        "eyebrow": ui["series"], "h1": "PNU-HYUNSONG<span>CHAMPIONSHIP</span>" if not ko else "PNU-HYUNSONG<span>챔피언십</span>",
        "date": "2027. 01. 17. (일) — 01. 20. (수)" if ko else "Sun, Jan 17 — Wed, Jan 20, 2027",
        "venue": "부산 BEXCO 제2전시장 5A홀 · 1/10 스케일 자율주행 레이싱" if ko else "BEXCO Exhibition Center II, Hall 5A, Busan · 1/10-scale autonomous racing",
        "dl": "신청서 다운로드" if ko else "Download Application", "guide": "참가 신청 안내" if ko else "Registration Guide",
        "f1": "접수 마감" if ko else "Registration closes", "f1v": "2027. 01. 08. (금) 17:00" if ko else "Jan 8, 2027 · 17:00 KST",
        "f2": "대회 기간" if ko else "Event dates", "f2v": "2027. 01. 17. — 01. 20." if ko else "Jan 17 — 20, 2027",
        "f3": "대회 장소" if ko else "Venue", "f3v": "부산 BEXCO 5A홀" if ko else "BEXCO Hall 5A, Busan",
    }
    hero = f'''  <header class="hero home-hero"><div class="hero-inner"><p class="eyebrow">{T['eyebrow']}</p><h1>{T['h1']}</h1><p class="hero-date">{T['date']}</p><p class="hero-venue">{T['venue']}</p><div class="actions"><a class="button primary" href="{c.asset(HWP)}" download>{T['dl']} <small>HWP</small></a><a class="button secondary" href="{c.to('reg')}">{T['guide']} <span aria-hidden="true">→</span></a></div></div><div class="hero-facts"><div><span>{T['f1']}</span><strong>{T['f1v']}<span class="dday" data-dday="{DEADLINE_ISO}" hidden></span></strong></div><div><span>{T['f2']}</span><strong>{T['f2v']}</strong></div><div><span>{T['f3']}</span><strong>{T['f3v']}</strong></div></div></header>
'''
    if ko:
        journey = f'''<section id="journey"><div class="section-head"><p class="eyebrow">HOW TO JOIN</p><h2>참가까지, 세 단계로.</h2><p>준비부터 대회 당일까지 흐름을 한눈에 확인하세요.</p></div><div class="card-grid cols-3 journey"><a class="card" href="{c.to('prep')}"><span class="num">STEP 01</span><h3>준비</h3><p>팀 구성, 1/10 자율주행 차량, 인지·계획·제어 기술을 점검합니다.</p><span class="go">참가 준비 보기 →</span></a><a class="card" href="{c.to('reg')}"><span class="chip coral">1/8 17:00 마감</span><span class="num">STEP 02</span><h3>신청</h3><p>신청서 작성 후 PDF와 필수 서류를 이메일로 제출합니다.</p><span class="go">참가 신청 안내 →</span></a><a class="card" href="{c.to('timeline')}"><span class="num">STEP 03</span><h3>대회</h3><p>1월 17–20일, 부산 BEXCO에서 트랙 위의 레이스를 펼칩니다.</p><span class="go">대회 일정 보기 →</span></a></div></section>'''
        intro = f'''<section class="split-section" id="intro"><div><p class="eyebrow">THE COMPETITION</p><h2>직접 만든 알고리즘으로,<br>트랙 위의 가능성을 넓히다.</h2></div><div><p class="lead">대학팀이 직접 준비한 1/10 스케일 자율주행 차량과 소프트웨어로 레이스에 도전합니다.</p><p>인지, 경로 계획, 제어 기술을 실제 주행 환경에서 경험하고, 함께 준비한 기술을 트랙 위에서 펼쳐 보세요.</p><a class="text-link" href="{c.to('about')}">대회 소개 자세히 보기 →</a></div><div style="grid-column:1/-1"><div class="stat-row"><div><b>1/10</b><span>스케일 자율주행 차량</span></div><div><b>2–6명</b><span>팀당 구성 인원</span></div><div><b>4일</b><span>1월 17일–20일</span></div><div><b>대학팀</b><span>참가 자격</span></div></div></div></section>'''
        pend = f'''<section id="status"><div class="section-head"><p class="eyebrow">ANNOUNCEMENTS</p><h2>확정 정보와 공지 예정</h2><p>확정되는 대로 해당 페이지에 게시합니다.</p></div><ul class="pending-list"><li><span>접수 마감 · 참가 서류 제출</span><span class="chip ok">확정 · 1/8 17:00</span></li><li><span>대회 기간 · 장소</span><span class="chip ok">확정 · 1/17–20 BEXCO</span></li><li><span><a href="{c.to('timeline')}">일별 세부 시간표</a></span><span class="chip neutral">추후 공지</span></li><li><span><a href="{c.to('resources')}">2027 경기·차량 규정</a></span><span class="chip neutral">추후 공지</span></li><li><span><a href="{c.to('results')}">실시간 중계 · 경기 결과</a></span><span class="chip neutral">추후 공지</span></li></ul></section>'''
        poster = f'''<section class="poster-section" id="poster"><div class="poster-copy"><p class="eyebrow">OFFICIAL POSTER</p><h2>2027 대회 포스터</h2><p>대회 개요와 참가 안내를<br>공식 포스터에서 확인하세요.</p><a class="text-link" href="{c.asset('assets/poster.png')}" data-poster>포스터 크게 보기 ↗</a><p class="caption">일정 및 운영 내용은 추후 공지에 따라 변경될 수 있습니다.</p></div><a class="poster-preview" href="{c.asset('assets/poster.png')}" data-poster aria-label="2027 대회 포스터 크게 보기"><img src="{c.asset('assets/poster.png')}" alt="2027 RoboRacer PNU-HYUNSONG Championship 공식 포스터. 1월 17–20일 부산 BEXCO 제2전시장 5A홀, 1월 8일 17시 접수 마감. 상세 정보는 이 사이트에 제공됩니다." loading="lazy" width="2720" height="3840"></a></section>'''
        comm = f'''<section><div class="community-identity"><a class="identity-emblem" href="https://www.roboracer.or.kr/" aria-label="RoboRacer Korea"><img src="{c.asset('assets/roboracer-emblem.png')}" alt="RoboRacer Korea" width="1024" height="1024" loading="lazy"></a><div><p class="eyebrow">BUILD. RACE. RESEARCH.</p><h2>RoboRacer와 함께하는 자율주행 레이스</h2><p>국내 대회, 제작·학습 자료와 연구 소식을 함께 만나보세요.</p><a class="text-link" href="https://www.roboracer.or.kr/">RoboRacer Korea 살펴보기 ↗</a></div></div></section>'''
        dlg = poster_dialog(c, "2027 공식 포스터", "닫기", "포스터 다운로드")
        desc = ui["desc"]
    else:
        journey = f'''<section id="journey"><div class="section-head"><p class="eyebrow">HOW TO JOIN</p><h2>Three steps to the track.</h2><p>See the whole path, from preparation to race day.</p></div><div class="card-grid cols-3 journey"><a class="card" href="{c.to('prep')}"><span class="num">STEP 01</span><h3>Prepare</h3><p>Check your team, your 1/10-scale autonomous vehicle, and your perception, planning and control stack.</p><span class="go">Get ready →</span></a><a class="card" href="{c.to('reg')}"><span class="chip coral">Closes Jan 8 · 17:00 KST</span><span class="num">STEP 02</span><h3>Apply</h3><p>Complete the form, then email the PDF and required documents.</p><span class="go">Registration guide →</span></a><a class="card" href="{c.to('timeline')}"><span class="num">STEP 03</span><h3>Race</h3><p>Race at BEXCO, Busan, on January 17–20.</p><span class="go">View timeline →</span></a></div></section>'''
        intro = f'''<section class="split-section" id="intro"><div><p class="eyebrow">THE COMPETITION</p><h2>Your algorithms.<br>New possibilities on the track.</h2></div><div><p class="lead">University teams race 1/10-scale autonomous vehicles running their own software.</p><p>Put perception, planning and control into practice in a real driving environment, and bring your team’s technology to the track.</p><a class="text-link" href="{c.to('about')}">Explore the competition →</a></div><div style="grid-column:1/-1"><div class="stat-row"><div><b>1/10</b><span>scale autonomous vehicle</span></div><div><b>2–6</b><span>members per team</span></div><div><b>4 days</b><span>January 17–20</span></div><div><b>University</b><span>teams only</span></div></div></div></section>'''
        pend = f'''<section id="status"><div class="section-head"><p class="eyebrow">ANNOUNCEMENTS</p><h2>Confirmed and upcoming</h2><p>Details are posted on the relevant page once confirmed.</p></div><ul class="pending-list"><li><span>Registration deadline · document submission</span><span class="chip ok">Confirmed · Jan 8, 17:00</span></li><li><span>Event dates · venue</span><span class="chip ok">Confirmed · Jan 17–20, BEXCO</span></li><li><span><a href="{c.to('timeline')}">Detailed daily timetable</a></span><span class="chip neutral">To be announced</span></li><li><span><a href="{c.to('resources')}">2027 race and vehicle rules</a></span><span class="chip neutral">To be announced</span></li><li><span><a href="{c.to('results')}">Live stream · race results</a></span><span class="chip neutral">To be announced</span></li></ul></section>'''
        poster = f'''<section class="poster-section" id="poster"><div class="poster-copy"><p class="eyebrow">OFFICIAL POSTER</p><h2>2027 Event Poster</h2><p>Explore the event overview and registration information<br>in the official poster (Korean).</p><a class="text-link" href="{c.asset('assets/poster.png')}" data-poster>View Full Poster (Korean) ↗</a><p class="caption">Schedules and event operations may change in subsequent announcements.</p></div><a class="poster-preview" href="{c.asset('assets/poster.png')}" data-poster aria-label="View full 2027 event poster (Korean)"><img src="{c.asset('assets/poster.png')}" alt="Official 2027 event poster in Korean. January 17–20 at BEXCO Hall 5A. Apply by January 8, 17:00 KST. Details are also provided on this website." loading="lazy" width="2720" height="3840"></a></section>'''
        comm = f'''<section><div class="community-identity"><a class="identity-emblem" href="https://www.roboracer.or.kr/" aria-label="RoboRacer Korea"><img src="{c.asset('assets/roboracer-emblem.png')}" alt="RoboRacer Korea" width="1024" height="1024" loading="lazy"></a><div><p class="eyebrow">BUILD. RACE. RESEARCH.</p><h2>Autonomous racing with RoboRacer</h2><p>Explore Korean races, build and learning resources, and research news.</p><a class="text-link" href="https://www.roboracer.or.kr/">Explore RoboRacer Korea ↗</a></div></div></section>'''
        dlg = poster_dialog(c, "2027 Official Poster (Korean)", "Close", "Download poster")
        desc = ui["desc"]
    e, t, rows = ORG[c.lang]
    body = journey + intro + pend + organizers(c, e, t, rows) + poster + f"<section>{contact_band(c)}</section>" + comm
    return assemble(c, c.label["home"], desc, body, hero, dlg)


# ── about ──
def about(c):
    ko = c.lang == "ko"
    sub = ("1/10 스케일 자율주행 레이싱 — 대회 개요, 참가 자격, 포상과 주최 기관을 한눈에 확인하세요." if ko else
           "A 1/10-scale autonomous racing championship. Overview, eligibility, awards and organizers at a glance.")
    hero = page_hero(c, sub)
    if ko:
        jump = '<nav class="jump" aria-label="이 페이지의 섹션"><a href="#overview">개요</a><a href="#race">레이스</a><a href="#awards">포상</a><a href="#organizers">주최·후원</a></nav>'
        ov = '''<section id="overview"><div class="section-head"><p class="eyebrow">OVERVIEW</p><h2>2027 RoboRacer<br>PNU-HYUNSONG Championship</h2><p>대학팀의 자율주행 기술을 실제 트랙에서 선보이는 1/10 스케일 자율주행 레이싱 대회입니다.</p></div><dl class="detail-list"><div><dt>대회 기간</dt><dd>2027년 1월 17일(일)–20일(수)</dd></div><div><dt>장소</dt><dd>부산 BEXCO 제2전시장 5A홀</dd></div><div><dt>참가 자격</dt><dd>1/10 자율주행 대회 규격에 맞는 차량 플랫폼을 보유한 대학팀</dd></div><div><dt>팀 구성</dt><dd>팀당 최소 2명, 최대 6명</dd></div><div><dt>접수 마감</dt><dd>2027년 1월 8일(금) 17:00 KST · 이메일 접수</dd></div></dl></section>'''
        race = f'''<section id="race"><div class="section-head"><p class="eyebrow">AUTONOMOUS RACING</p><h2>인지부터 제어까지, 하나의 레이스로.</h2><p>각 팀은 차량 플랫폼과 자율주행 소프트웨어를 준비합니다. 세 가지 핵심 기술이 하나의 주행으로 이어집니다.</p></div><div class="card-grid cols-3"><div class="card pillar"><div class="ico" aria-hidden="true">◎</div><h3>인지 Perception</h3><p>센서로 주변 환경과 트랙을 이해합니다.</p></div><div class="card pillar"><div class="ico" aria-hidden="true">⤳</div><h3>경로 계획 Planning</h3><p>가장 빠르고 안전한 주행 경로를 설계합니다.</p></div><div class="card pillar"><div class="ico" aria-hidden="true">◈</div><h3>제어 Control</h3><p>계획한 경로를 안정적으로 따라 달립니다.</p></div></div><p class="caption">2027 대회의 세부 경기 방식과 차량 규정은 확정 후 <a href="{c.to('resources')}">경기 자료</a>에서 안내합니다.</p></section>'''
        aw = '''<section id="awards"><div class="section-head"><p class="eyebrow">AWARDS</p><h2>포상 안내</h2></div><div class="award-grid"><div><strong>대상</strong><span>1팀</span></div><div><strong>최우수상</strong><span>2팀</span></div><div><strong>우수상</strong><span>2팀</span></div><div><strong>장려상</strong><span>2팀</span></div></div><p class="caption">대회 규모에 따라 변경될 수 있습니다. 포상금 규모는 추후 공지 예정입니다.</p></section>'''
        ban = apply_banner(c, "READY TO RACE?", "대회에 참가하고 싶으신가요?", "참가 조건을 확인하고 신청 절차를 시작하세요.", "참가 준비 보기").replace(c.to("reg"), c.to("prep"))
    else:
        jump = '<nav class="jump" aria-label="On this page"><a href="#overview">Overview</a><a href="#race">The race</a><a href="#awards">Awards</a><a href="#organizers">Organizers</a></nav>'
        ov = '''<section id="overview"><div class="section-head"><p class="eyebrow">OVERVIEW</p><h2>2027 RoboRacer<br>PNU-HYUNSONG Championship</h2><p>A 1/10-scale autonomous racing championship where university teams demonstrate their technology on a real track.</p></div><dl class="detail-list"><div><dt>Event Dates</dt><dd>January 17 (Sun)–20 (Wed), 2027</dd></div><div><dt>Venue</dt><dd>BEXCO Exhibition Center II, Hall 5A, Busan</dd></div><div><dt>Eligibility</dt><dd>University teams with a vehicle platform meeting the 1/10-scale autonomous racing specifications</dd></div><div><dt>Team Size</dt><dd>Minimum 2, maximum 6 members per team</dd></div><div><dt>Registration Deadline</dt><dd>January 8, 2027 (Fri), 17:00 KST · by email</dd></div></dl></section>'''
        race = f'''<section id="race"><div class="section-head"><p class="eyebrow">AUTONOMOUS RACING</p><h2>Perception to control. One complete race.</h2><p>Teams prepare their vehicle platforms and autonomous driving software. Three core capabilities come together in a single run.</p></div><div class="card-grid cols-3"><div class="card pillar"><div class="ico" aria-hidden="true">◎</div><h3>Perception</h3><p>Understand the surroundings and the track from sensor data.</p></div><div class="card pillar"><div class="ico" aria-hidden="true">⤳</div><h3>Planning</h3><p>Design the fastest, safest path around the track.</p></div><div class="card pillar"><div class="ico" aria-hidden="true">◈</div><h3>Control</h3><p>Follow the planned path with stable vehicle control.</p></div></div><p class="caption">The 2027 race format and vehicle regulations will be published in <a href="{c.to('resources')}">Race Resources</a> once confirmed.</p></section>'''
        aw = '''<section id="awards"><div class="section-head"><p class="eyebrow">AWARDS</p><h2>Awards</h2></div><div class="award-grid"><div><strong>Grand Prize</strong><span>1 team</span></div><div><strong>Outstanding Award</strong><span>2 teams</span></div><div><strong>Excellence Award</strong><span>2 teams</span></div><div><strong>Encouragement Award</strong><span>2 teams</span></div></div><p class="caption">Awards may change depending on the scale of the event. Prize amounts will be announced later.</p></section>'''
        ban = apply_banner(c, "READY TO RACE?", "Want to join the race?", "Check the requirements and start your application.", "Get ready").replace(c.to("reg"), c.to("prep"))
    e, t, rows = ORG[c.lang]
    body = jump + ov + race + aw + organizers(c, e, t, rows) + ban + pager(c)
    return assemble(c, c.label["about"], c.ui["desc"], body, hero)


# ── timeline ──
def timeline(c):
    ko = c.lang == "ko"
    sub = ("접수 마감부터 대회 기간까지. 확정된 일정과 공지 예정 항목을 구분해 안내합니다." if ko else
           "From the registration deadline to race week. Confirmed dates are separated from items still to be announced.")
    hero = page_hero(c, sub)
    if ko:
        tl = f'''<section><div class="section-head"><p class="eyebrow">KEY DATES</p><h2>준비부터 대회까지</h2></div><ol class="timeline"><li class="is-key"><div class="t-card"><div class="timeline-date"><time datetime="{DEADLINE_ISO}">01.08</time><small>금요일 · 17:00 한국시간<br><span class="dday" data-dday="{DEADLINE_ISO}" hidden></span></small></div><div><span class="chip coral">접수 마감</span><h3>참가신청서 및 지원서 제출</h3><p>신청서 PDF와 필수 서류를 준비해 이메일로 제출해 주세요.</p><a class="text-link" href="{c.to('reg')}">제출 방법 확인 →</a></div></div></li><li class="is-key"><div class="t-card"><div class="timeline-date"><time datetime="2027-01-17">01.17</time> – <time datetime="2027-01-20">20</time><small>일요일 — 수요일</small></div><div><span class="chip">대회 기간</span><h3>2027 PNU-HYUNSONG Championship</h3><p>부산 BEXCO 제2전시장 5A홀</p><p>일별 운영 시간과 등록·검차·연습·경기 등 세부 프로그램은 추후 공지합니다.</p></div></div></li></ol></section>'''
        pend = f'''<section><div class="section-head"><p class="eyebrow">COMING SOON</p><h2>공지 예정 항목</h2><p>세부 시간표는 준비 중입니다. 확정되는 대로 이 페이지와 관련 페이지에 게시합니다.</p></div><ul class="pending-list"><li><span>일별 운영 시간 · 등록·검차·연습·경기 프로그램</span><span class="chip neutral">추후 공지</span></li><li><span><a href="{c.to('resources')}">2027 경기 규정 · 차량 규정</a></span><span class="chip neutral">추후 공지</span></li><li><span><a href="{c.to('results')}">실시간 중계 · 경기 결과</a></span><span class="chip neutral">추후 공지</span></li></ul></section>'''
    else:
        tl = f'''<section><div class="section-head"><p class="eyebrow">KEY DATES</p><h2>From Preparation to Race Day</h2></div><ol class="timeline"><li class="is-key"><div class="t-card"><div class="timeline-date"><time datetime="{DEADLINE_ISO}">01.08</time><small>Friday · 17:00 KST<br><span class="dday" data-dday="{DEADLINE_ISO}" hidden></span></small></div><div><span class="chip coral">Registration Deadline</span><h3>Submit the application and supporting documents</h3><p>Prepare your application PDF and required documents, then submit them by email.</p><a class="text-link" href="{c.to('reg')}">View submission instructions →</a></div></div></li><li class="is-key"><div class="t-card"><div class="timeline-date"><time datetime="2027-01-17">01.17</time> – <time datetime="2027-01-20">20</time><small>Sunday — Wednesday</small></div><div><span class="chip">Event Dates</span><h3>2027 PNU-HYUNSONG Championship</h3><p>BEXCO Exhibition Center II, Hall 5A, Busan</p><p>Daily operating hours and details of check-in, vehicle inspection, practice and racing will be announced later.</p></div></div></li></ol></section>'''
        pend = f'''<section><div class="section-head"><p class="eyebrow">COMING SOON</p><h2>To be announced</h2><p>The detailed timetable is being prepared. Confirmed information will be posted here and on the related pages.</p></div><ul class="pending-list"><li><span>Daily hours · check-in, vehicle inspection, practice and racing</span><span class="chip neutral">To be announced</span></li><li><span><a href="{c.to('resources')}">2027 race and vehicle rules</a></span><span class="chip neutral">To be announced</span></li><li><span><a href="{c.to('results')}">Live stream · race results</a></span><span class="chip neutral">To be announced</span></li></ul></section>'''
    ban = apply_banner(c, "DON'T MISS THE DEADLINE" if not ko else "마감 안내", "Registration closes January 8 at 17:00 KST" if not ko else "1월 8일(금) 17:00까지 신청하세요.", "Download the form and submit by email." if not ko else "양식을 내려받아 이메일로 제출하세요.", "Registration guide" if not ko else "참가 신청 안내")
    return assemble(c, c.label["timeline"], c.ui["desc"], tl + pend + ban + pager(c), hero)


# ── prep ──
def prep(c):
    ko = c.lang == "ko"
    sub = ("팀 구성·차량·기술을 점검하세요. 신청서를 작성하기 전에 갖춰야 할 것들을 정리했습니다." if ko else
           "Check your team, vehicle and technology before you fill in the application form.")
    hero = page_hero(c, sub)
    if ko:
        cards = f'''<section><div class="section-head"><p class="eyebrow">CHECK FIRST</p><h2>신청 전, 세 가지를 확인하세요.</h2></div><div class="card-grid cols-3"><div class="card pillar"><div class="ico" aria-hidden="true">01</div><h3>팀 구성</h3><p>대학팀으로 참가하며 팀원은 최소 2명, 최대 6명입니다. 참가자 전원의 재학증명서가 필요합니다.</p></div><div class="card pillar"><div class="ico" aria-hidden="true">02</div><h3>차량 플랫폼</h3><p>1/10 자율주행 대회 규격에 맞는 차량을 보유해야 합니다. <a href="https://www.roboracer.or.kr/build/">차량 제작 가이드 ↗</a></p></div><div class="card pillar"><div class="ico" aria-hidden="true">03</div><h3>기술 준비</h3><p>인지·경로 계획·제어 역할을 나누고 주행을 준비하세요. <a href="https://www.roboracer.or.kr/learn/">학습 자료 ↗</a></p></div></div></section>'''
        steps = f'''<section id="steps"><div class="section-head"><p class="eyebrow">PREPARATION</p><h2>이렇게 준비하세요</h2><p>신청서 작성 전에 팀에서 함께 정리해 두면 좋은 내용입니다.</p></div><ol class="steps"><li><h3>팀원과 역할 정하기</h3><p>팀 대표를 정하고, 인지·경로 계획·제어 등 기술 역할을 나눕니다. 팀 대표의 연락처와 이메일이 신청서에 기재됩니다.</p></li><li><h3>차량과 주행 현황 점검</h3><p>차량이 대회 규격에 맞는지 확인하고, 현재 주행 수준과 보완할 점을 정리합니다. 2027 공식 규정은 <a href="{c.to('resources')}">경기 자료</a>에서 공지됩니다.</p></li><li><h3>신청서에 담을 내용 정리</h3><p>팀 소개, 참가 동기, 대회 준비 계획과 목표를 미리 작성해 두세요. 기존 활동·교육·수상 이력이 있다면 증빙 자료도 모아 둡니다.</p></li><li><h3>필요 서류 확인</h3><p>신청서(PDF), 팀원 전원이 서명한 개인정보 동의서, 팀원 전원의 재학증명서가 필요합니다. 자세한 서류와 파일명 형식은 <a href="{c.to('reg')}">참가 신청 안내</a>에서 확인하세요.</p></li></ol></section>'''
        ban = apply_banner(c, "STEP 02", "준비가 되었다면, 신청하세요.", "마감은 2027년 1월 8일(금) 17:00 KST입니다.", "참가 신청 안내")
    else:
        cards = f'''<section><div class="section-head"><p class="eyebrow">CHECK FIRST</p><h2>Check three things before applying.</h2></div><div class="card-grid cols-3"><div class="card pillar"><div class="ico" aria-hidden="true">01</div><h3>Your team</h3><p>University teams of 2 to 6 members. An enrollment certificate is required for every participant.</p></div><div class="card pillar"><div class="ico" aria-hidden="true">02</div><h3>Vehicle platform</h3><p>Your vehicle must meet the 1/10-scale autonomous racing specifications. <a href="https://www.roboracer.or.kr/build/">Vehicle Build Guide ↗</a></p></div><div class="card pillar"><div class="ico" aria-hidden="true">03</div><h3>Technical plan</h3><p>Assign perception, planning and control responsibilities. <a href="https://www.roboracer.or.kr/learn/">Learning Resources ↗</a></p></div></div></section>'''
        steps = f'''<section id="steps"><div class="section-head"><p class="eyebrow">PREPARATION</p><h2>How to prepare</h2><p>Things worth settling as a team before you write the application.</p></div><ol class="steps"><li><h3>Choose a team leader and roles</h3><p>Pick a team leader and split technical responsibilities across perception, planning and control. The leader’s phone number and email go on the application.</p></li><li><h3>Review your vehicle and driving status</h3><p>Confirm the vehicle meets the specifications, then note your current driving performance and what to improve. Official 2027 rules will be announced in <a href="{c.to('resources')}">Race Resources</a>.</p></li><li><h3>Draft your application content</h3><p>Write your team introduction, motivation, preparation plan and goals in advance. Gather evidence of any activities, training or awards you want to list.</p></li><li><h3>Confirm the documents you need</h3><p>You will need the application PDF, a personal information consent form signed by every member, and an enrollment certificate for every member. See the <a href="{c.to('reg')}">Registration Guide</a> for details and filename formats.</p></li></ol></section>'''
        ban = apply_banner(c, "STEP 02", "Ready? Submit your application.", "The deadline is 17:00 KST on Friday, January 8, 2027.", "Registration Guide")
    body = stepper(c, "prep") + cards + steps + ban + f"<section>{contact_band(c)}</section>" + pager(c)
    return assemble(c, c.label["prep"], c.ui["desc"], body, hero)


# ── registration ──
def registration(c):
    ko = c.lang == "ko"
    sub = ("신청서 작성부터 이메일 제출까지. 접수 마감은 2027년 1월 8일(금) 17:00입니다." if ko else
           "From the application form to email submission. The deadline is 17:00 KST on Friday, January 8, 2027.")
    hero = page_hero(c, sub)
    mail = f"mailto:{EMAIL}?subject={SUBJECT}"
    if ko:
        top = f'''{stepper(c, "reg")}<nav class="jump" aria-label="이 페이지의 섹션"><a href="#deadline">마감·양식</a><a href="#how">신청 절차</a><a href="#docs">제출서류</a><a href="#check">제출 전 확인</a></nav><section id="deadline" class="registration-intro"><div class="deadline"><div><span>접수 마감</span><strong>2027. 01. 08. (금) 17:00</strong><em>한국 표준시 · KST · 이메일 접수</em></div><div class="big"><small>남은 기간</small><span class="dday-plain" data-dday="{DEADLINE_ISO}" hidden></span></div></div><p class="lead" style="margin-top:28px">대학팀 · 팀당 2–6명 · 1/10 자율주행 차량 플랫폼 보유</p><div class="actions" style="margin-top:8px"><a class="button dark" href="{c.asset(HWP)}" download>신청서·지원서 다운로드 <small>HWP</small></a><a class="button outline" href="{mail}">이메일로 제출하기 ↗</a></div><p class="caption">이메일 앱이 열립니다. 소속대학·팀명을 수정하고 작성한 PDF와 필수 서류를 첨부한 후 직접 전송해 주세요. 이 홈페이지는 신청서를 수집하지 않습니다.</p></section>'''
        how = f'''<section id="how"><div class="section-head"><p class="eyebrow">HOW TO APPLY</p><h2>신청 절차</h2></div><ol class="steps"><li><h3>양식 다운로드 및 작성</h3><p>팀원과 함께 참가신청서 및 지원서를 팀별 1부 작성합니다. 팀 기본 정보와 참가자 명단, 팀 소개 및 참가 동기, 대회 준비 계획과 목표를 기입하세요. 작성 전 <a href="{c.to('prep')}">참가 준비</a>를 확인하면 도움이 됩니다.</p></li><li><h3>필수 서류 준비 및 PDF 저장</h3><p>팀 대표의 연락처·이메일과 팀원 전원의 기재 내용을 확인하고 PDF로 저장해 주세요. 아래 제출서류를 함께 준비하세요.</p></li><li><h3>이메일 접수</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a>로 제출합니다. 메일 제목과 신청서 PDF 파일명은 아래 형식으로 동일하게 작성하세요.</p><div class="filename"><span>메일 제목 · 신청서 PDF 파일명(확장자 제외)</span><code>{FILENAME_APP}</code><button type="button" class="copy-button" data-copy="{FILENAME_APP}">형식 복사</button><span class="copy-result" role="status" aria-live="polite"></span></div><p>‘소속대학’과 ‘팀명’을 실제 정보로 바꾸고 PDF 파일에는 <code>.pdf</code> 확장자를 붙여 주세요.</p></li></ol></section>'''
        docs = f'''<section id="docs"><div class="section-head"><p class="eyebrow">DOCUMENTS</p><h2>제출서류</h2></div><div class="table-scroll" role="region" aria-label="제출서류 표" tabindex="0"><table><thead><tr><th scope="col">구분</th><th scope="col">제출서류</th><th scope="col">제출 기준</th></tr></thead><tbody><tr><td><span class="chip coral">필수</span></td><th scope="row">참가신청서 및 지원서</th><td>팀별 1부 · 작성 후 PDF 제출</td></tr><tr><td><span class="chip coral">필수</span></td><th scope="row">개인정보 수집·이용 동의서</th><td>팀별 1부 · 양식 하단 첨부 · 팀원 전원 서명</td></tr><tr><td><span class="chip coral">필수</span></td><th scope="row">재학증명서</th><td>팀원 전원 각 1부</td></tr><tr><td><span class="chip neutral">해당 시</span></td><th scope="row">활동·교육·수상 증빙</th><td>기재 이력을 확인할 수 있는 참가증·수료증·상장 등</td></tr></tbody></table></div><div class="filename"><span>재학증명서 등 추가 제출서류 파일명 형식</span><code>{FILENAME_DOC}</code></div></section>'''
        chk = '''<section id="check"><div class="section-head"><p class="eyebrow">BEFORE YOU SEND</p><h2>제출 전 확인사항</h2></div><ul class="checklist"><li>참가자 명단에 팀원 전원을 기재했나요?</li><li>팀 대표의 연락처와 이메일이 정확한가요?</li><li>팀원 전원의 재학증명서를 첨부했나요?</li><li>팀원 전원이 서명한 개인정보 동의서를 첨부했나요?</li><li>메일 제목과 신청서 PDF 파일명이 동일한가요?</li></ul></section>'''
    else:
        top = f'''{stepper(c, "reg")}<nav class="jump" aria-label="On this page"><a href="#deadline">Deadline &amp; form</a><a href="#how">How to apply</a><a href="#docs">Documents</a><a href="#check">Before you send</a></nav><section id="deadline" class="registration-intro"><div class="deadline"><div><span>Registration Deadline</span><strong>Jan 8, 2027 (Fri) · 17:00</strong><em>Korea Standard Time · KST (UTC+9) · by email</em></div><div class="big"><small>TIME LEFT</small><span class="dday-plain" data-dday="{DEADLINE_ISO}" hidden></span></div></div><p class="lead" style="margin-top:28px">University teams · 2–6 members per team · Own 1/10-scale autonomous vehicle</p><div class="actions" style="margin-top:8px"><a class="button dark" href="{c.asset(HWP)}" download>Download Application Form <small>HWP</small></a><a class="button outline" href="{mail}">Submit by Email ↗</a></div><p class="caption">This opens your email app. Replace the university and team placeholders, attach your completed PDF and required documents, then send the email yourself. This website does not collect applications. The official application form is in Korean.</p></section>'''
        how = f'''<section id="how"><div class="section-head"><p class="eyebrow">HOW TO APPLY</p><h2>How to Apply</h2></div><ol class="steps"><li><h3>Download and complete the form</h3><p>Complete one application per team together. Include team details, all participants, an introduction, your motivation, preparation plan and goals. The <a href="{c.to('prep')}">Get Ready</a> page can help you plan.</p></li><li><h3>Prepare documents and save as PDF</h3><p>Check your team leader’s contact details and every member’s information, then save the completed application as a PDF. Prepare the documents listed below.</p></li><li><h3>Email Submission</h3><p>Send your documents to <a href="mailto:{EMAIL}">{EMAIL}</a>. Use the same format below for the email subject and application PDF filename.</p><div class="filename"><span>Email subject and application PDF filename (without extension)</span><p class="caption">Keep the official Korean filename format below. Replace the university and team placeholders with your details.</p><code lang="ko">{FILENAME_APP}</code><button type="button" class="copy-button" data-copy="{FILENAME_APP}">Copy Format</button><span class="copy-result" role="status" aria-live="polite"></span></div><p>Replace “소속대학” with your university and “팀명” with your team name. Save the application with the <code>.pdf</code> file extension.</p></li></ol></section>'''
        docs = f'''<section id="docs"><div class="section-head"><p class="eyebrow">DOCUMENTS</p><h2>Required Documents</h2></div><div class="table-scroll" role="region" aria-label="Required documents" tabindex="0"><table><thead><tr><th scope="col">Type</th><th scope="col">Document</th><th scope="col">Requirements</th></tr></thead><tbody><tr><td><span class="chip coral">Required</span></td><th scope="row">Application Form</th><td>One per team · Complete and submit as PDF</td></tr><tr><td><span class="chip coral">Required</span></td><th scope="row">Personal Information Collection and Use Consent</th><td>One per team · Included at the end of the form · Signed by all members</td></tr><tr><td><span class="chip coral">Required</span></td><th scope="row">Enrollment Certificate</th><td>One certificate for every team member</td></tr><tr><td><span class="chip neutral">If applicable</span></td><th scope="row">Evidence of Activities, Training and Awards</th><td>Participation certificates, training certificates, awards or other evidence supporting your listed experience</td></tr></tbody></table></div><div class="filename"><span>Filename format for enrollment certificates and additional documents</span><p class="caption">Keep the Korean format. Replace 소속대학 (university), 팀명 (team name) and 성명 (member name) with your details.</p><code lang="ko">{FILENAME_DOC}</code></div></section>'''
        chk = '''<section id="check"><div class="section-head"><p class="eyebrow">BEFORE YOU SEND</p><h2>Before You Send</h2></div><ul class="checklist"><li>Have you listed every team member?</li><li>Are the team leader’s phone number and email address correct?</li><li>Have you attached enrollment certificates for all members?</li><li>Have you attached the consent form signed by all members?</li><li>Do the email subject and application PDF filename match?</li></ul></section>'''
    body = top + how + docs + chk + f"<section>{contact_band(c)}</section>" + pager(c)
    return assemble(c, c.label["reg"], c.ui["desc"], body, hero)


# ── resources ──
def resources(c):
    ko = c.lang == "ko"
    sub = ("규정·제작·학습 자료를 한곳에. 2027 공식 규정은 확정 후 이 페이지에 게시합니다." if ko else
           "Rules, build and learning resources in one place. Official 2027 rules will be posted here once confirmed.")
    hero = page_hero(c, sub)
    if ko:
        body = f'''<aside class="notice-wrap"><div class="notice"><p class="eyebrow">2027 대회 안내</p><h2>2027 대회 세부 규정은 추후 공지합니다.</h2><p>아래 ‘참고 자료’는 준비를 돕는 일반 자료이며, 2027 대회의 공식 적용 규정과 동일한 것으로 간주하지 마세요.</p></div></aside>
<section><div class="section-head"><p class="eyebrow">OFFICIAL 2027</p><h2>2027 공식 자료</h2></div><div class="card-grid cols-2"><article class="card resource-card is-pending"><span class="chip neutral">추후 공지</span><h3>2027 경기·차량 규정</h3><p>공식 규정은 확정 후 이 페이지에 게시합니다.</p></article><article class="card resource-card is-pending"><span class="chip neutral">추후 공지</span><h3>세부 시간표</h3><p>일별 운영 시간과 프로그램은 <a href="{c.to('timeline')}">대회 일정</a>에서 안내합니다.</p></article></div></section>
<section><div class="section-head"><p class="eyebrow">REFERENCE</p><h2>참고 자료</h2><p>준비에 활용할 수 있는 RoboRacer Korea의 일반 자료입니다.</p></div><div class="card-grid cols-2"><article class="card resource-card"><span class="resource-number">01 · 규정</span><h3>이전 경기 규정</h3><p>이전 규정은 참고용으로 확인할 수 있습니다.</p><a class="text-link" href="https://www.roboracer.or.kr/race/rules/">RoboRacer Korea 규정 자료 ↗</a></article><article class="card resource-card"><span class="resource-number">02 · 차량 제작</span><h3>차량 제작 가이드</h3><p>차량 구성과 제작 흐름을 살펴보고, 팀의 차량 플랫폼 준비에 활용하세요.</p><a class="text-link" href="https://www.roboracer.or.kr/build/">차량 제작 가이드 ↗</a></article><article class="card resource-card"><span class="resource-number">03 · 학습</span><h3>자율주행 학습</h3><p>자율주행 기초와 교육 자료를 확인하고 팀의 준비 계획을 세워 보세요.</p><a class="text-link" href="https://www.roboracer.or.kr/learn/">학습 자료 ↗</a></article><article class="card resource-card"><span class="resource-number">04 · 지난 대회</span><h3>2026 대회 아카이브</h3><p>지난 대회의 구성과 운영 사례를 참고할 수 있습니다. 2026 자료는 이전 연도 참고자료입니다.</p><a class="text-link" href="https://pnu26.roboracer.or.kr/">2026 홈페이지 ↗</a></article></div></section>'''
    else:
        body = f'''<aside class="notice-wrap"><div class="notice"><p class="eyebrow">2027 RACE NOTICE</p><h2>Detailed rules for the 2027 event will be announced later.</h2><p>The “Reference” links below are general preparation resources. They are not the official rules for the 2027 event.</p></div></aside>
<section><div class="section-head"><p class="eyebrow">OFFICIAL 2027</p><h2>Official 2027 materials</h2></div><div class="card-grid cols-2"><article class="card resource-card is-pending"><span class="chip neutral">To be announced</span><h3>2027 race and vehicle rules</h3><p>Official rules will be published here once confirmed.</p></article><article class="card resource-card is-pending"><span class="chip neutral">To be announced</span><h3>Detailed timetable</h3><p>Daily hours and programs will appear on the <a href="{c.to('timeline')}">Timeline</a> page.</p></article></div></section>
<section><div class="section-head"><p class="eyebrow">REFERENCE</p><h2>Reference materials</h2><p>General resources from RoboRacer Korea to help your preparation.</p></div><div class="card-grid cols-2"><article class="card resource-card"><span class="resource-number">01 · Rules</span><h3>Previous race rules</h3><p>Previous rules are available for reference only.</p><a class="text-link" href="https://www.roboracer.or.kr/race/rules/">RoboRacer Korea Rules Reference ↗</a></article><article class="card resource-card"><span class="resource-number">02 · Hardware</span><h3>Vehicle Build Guide</h3><p>Explore vehicle components and the build process to prepare your team’s platform.</p><a class="text-link" href="https://www.roboracer.or.kr/build/">Vehicle Build Guide ↗</a></article><article class="card resource-card"><span class="resource-number">03 · Learning</span><h3>Autonomous Driving Learning</h3><p>Explore autonomous driving fundamentals and learning resources to plan your team’s preparation.</p><a class="text-link" href="https://www.roboracer.or.kr/learn/">Learning Resources ↗</a></article><article class="card resource-card"><span class="resource-number">04 · Archive</span><h3>2026 Event Archive</h3><p>Explore the previous event’s structure and operations. All 2026 materials are historical references only.</p><a class="text-link" href="https://pnu26.roboracer.or.kr/">2026 Event Website ↗</a></article></div></section>'''
    return assemble(c, c.label["resources"], c.ui["desc"], body + pager(c), hero)


# ── results ──
def results(c):
    ko = c.lang == "ko"
    sub = ("2027년 1월 17–20일, 부산 BEXCO. 중계 링크와 경기 결과는 확정되는 대로 이곳에 게시합니다." if ko else
           "January 17–20, 2027 at BEXCO, Busan. Streaming links and race results will be posted here once confirmed.")
    hero = page_hero(c, sub)
    if ko:
        body = f'''<section class="results-status"><div class="section-head"><p class="eyebrow">SEE YOU ON THE TRACK</p><h2>레이스 소식은 이곳에서.</h2></div><div class="card-grid cols-2"><article class="card resource-card is-pending"><span class="chip neutral">추후 공지</span><h3>실시간 중계</h3><p>중계 여부와 시청 링크는 확정 후 안내합니다.</p></article><article class="card resource-card is-pending"><span class="chip neutral">대회 진행 후 안내</span><h3>경기 결과</h3><p>2027 대회 경기 결과와 기록은 추후 이 페이지에 게시합니다.</p></article></div><p style="margin-top:28px"><a class="text-link" href="{c.to('timeline')}">대회 일정 확인 →</a></p></section>'''
    else:
        body = f'''<section class="results-status"><div class="section-head"><p class="eyebrow">SEE YOU ON THE TRACK</p><h2>Your place for race updates.</h2></div><div class="card-grid cols-2"><article class="card resource-card is-pending"><span class="chip neutral">To be announced</span><h3>Live Stream</h3><p>Streaming availability and viewing links will be announced once confirmed.</p></article><article class="card resource-card is-pending"><span class="chip neutral">Available after racing</span><h3>Race Results</h3><p>Results and race records for the 2027 event will be published here later.</p></article></div><p style="margin-top:28px"><a class="text-link" href="{c.to('timeline')}">View the event timeline →</a></p></section>'''
    return assemble(c, c.label["results"], c.ui["desc"], body + pager(c), hero)


BUILDERS = {"home": home, "about": about, "timeline": timeline, "prep": prep, "reg": registration, "resources": resources, "results": results}

if __name__ == "__main__":
    for lang in ("ko", "en"):
        for key, fn in BUILDERS.items():
            c = Ctx(lang, key)
            out = ROOT / c.path
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(fn(c), encoding="utf-8")
            print("wrote", c.path)
