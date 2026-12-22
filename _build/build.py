# 포트폴리오 사이트 생성 스크립트
# 사용법: python3 _build/build.py  (웹사이트_v2 폴더에서 실행)
# 내용을 고친 뒤 다시 실행하면 index.html, projects.html, projects/*.html, experience.html 이 새로 만들어집니다.
import os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = "송민지"
GITHUB = "https://github.com/MinJ-i"
EMAIL = "smg12328@gmail.com"

PROJECTS = [
    dict(slug="holo", color="var(--red)", title="HOLO in Seoul", ko="혼밥 지도", per="2026",
         type="공모전 제출작, 2명", thumb="holo-1.webp",
         summary="가게별 혼밥 정보를 지도에서 보여 주는 Android 앱",
         tags=["Kotlin", "Jetpack Compose", "Naver Maps", "Retrofit", "Firebase", "Gemini", "Python"]),
    dict(slug="waguwagu", color="var(--amber)", title="waguwagu", ko="와구와구", per="25.12 — 26.01",
         type="부트캠프 팀 프로젝트, 4명", thumb="wagu-1.webp",
         summary="최대 5명이 함께 즐기는 팩맨 기반 실시간 멀티플레이 웹 게임",
         tags=["NestJS", "Socket.IO", "Redis(Valkey)", "DynamoDB", "RDS MySQL", "CloudFormation", "Amazon EKS", "Kubernetes"]),
    dict(slug="memorise", color="var(--blue)", title="MEMORISE", ko="메모라이즈", per="25.03 — 25.06",
         type="졸업작품, 3명", thumb="mem-7.webp",
         summary="손글씨 수식을 인식하고 계산까지 해 주는 Android 필기 앱",
         tags=["Kotlin", "ML Kit", "Mathpix API", "SymPy", "Amazon S3", "Amazon Cognito"]),
    dict(slug="fridge", color="var(--green)", title="모바일 스마트 냉장고", ko="SmartFridge", per="24.09 — 24.12",
         type="캡스톤, 4명", thumb="fr-3.webp",
         summary="사진으로 식재료를 등록하고 가진 재료로 레시피를 추천하는 Android 앱",
         tags=["Kotlin", "TensorFlow Lite", "Firebase"]),
]

GH_ICON = '<svg width="16" height="16" viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/></svg>'


ICONS = {
 "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6"/>',
 "folder": '<path d="M3 6.5A1.5 1.5 0 0 1 4.5 5H9l2 2h8.5A1.5 1.5 0 0 1 21 8.5v9A1.5 1.5 0 0 1 19.5 19h-15A1.5 1.5 0 0 1 3 17.5z"/>',
 "case": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5h6v2"/>',
 "phone": '<rect x="7" y="2.5" width="10" height="19" rx="2"/><path d="M11 18h2"/>',
 "game": '<rect x="2.5" y="7" width="19" height="11" rx="4"/><path d="M7 11v3M5.5 12.5h3M15.5 12h.01M18 13.5h.01"/>',
}
def ic(name):
    return f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'
for p in PROJECTS:
    p["icon"] = "game" if p["slug"] == "waguwagu" else "phone"


def page(fname, title, body, side, desc, crumb, toc=None):
    depth = fname.count("/")
    r = "../" * depth
    def sl(href, label, key, icon, extra=""):
        on = ' class="on" aria-current="page"' if key == side else ""
        return f'<a href="{r}{href}"{on}>{ic(icon)}{label}{extra}</a>'
    def ml(href, label, key):
        on = ' class="on"' if key == side else ""
        return f'<a href="{r}{href}"{on}>{label}</a>'
    proj_links = "".join(sl(f"projects/{p['slug']}.html", p["title"], p["slug"], p["icon"]) for p in PROJECTS)
    mob = ml("index.html", "소개", "about") + ml("projects.html", "프로젝트", "projects") + ml("experience.html", "교육 및 활동", "exp") + \
          "".join(ml(f"projects/{p['slug']}.html", p["title"], p["slug"]) for p in PROJECTS)
    toc_html = ""
    if toc:
        items = "".join(f'<li><a href="#{sid}">{t}</a></li>' for sid, t in toc)
        toc_html = f'<nav class="toc" aria-label="목차"><b>목차</b><ol>{items}</ol><a class="up" href="#top">↑ 맨 위로</a></nav>'
    out = f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="robots" content="noindex, nofollow">
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="송민지 포트폴리오">
<meta property="og:image" content="https://minj-i.github.io/img/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://minj-i.github.io/img/og.png">
<link href="https://cdn.jsdelivr.net/npm/pretendard@1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css" rel="stylesheet">
<link href="{r}style.css" rel="stylesheet">
</head>
<body>
<div class="win">
<aside class="side"><div class="in">
  <div class="dots" aria-hidden="true"><i></i><i></i><i></i></div>
  <div class="prof">
    <div class="ava">{PHOTO(r)}</div>
    <div class="who"><h1>{NAME}</h1><p class="role">Android · 데이터 · AWS</p></div>
    <div class="pills"><a href="{GITHUB}" target="_blank" rel="noopener">GitHub</a><a href="mailto:{EMAIL}">Email</a></div>
  </div>
  <nav class="grp" aria-label="포트폴리오"><b>포트폴리오</b>
    {sl("index.html","소개","about","user")}
    {sl("projects.html","프로젝트","projects","folder",f"<small>{len(PROJECTS)}</small>")}
    {sl("experience.html","교육 및 활동","exp","case")}
  </nav>
  <nav class="grp" aria-label="프로젝트"><b>프로젝트</b>{proj_links}</nav>
  <nav class="mnav" aria-label="메뉴">{mob}</nav>
</div></aside>
<div class="page">
  <div class="bar"><button type="button" data-h="-1" aria-label="뒤로">‹</button><button type="button" data-h="1" aria-label="앞으로">›</button><span>{crumb}</span></div>
  <div class="body{'' if toc else ' one'}" id="top">
    <main class="main">
{body}
    <div class="foot">© 2026 {NAME}</div>
    </main>
    {toc_html}
  </div>
</div>
</div>
<dialog id="zoom"><button class="x" type="button" aria-label="닫기">×</button><img alt=""><p></p></dialog>
<script src="{r}site.js"></script>
</body>
</html>
"""
    path = os.path.join(ROOT, fname)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(out)
    print("wrote", fname)


def PHOTO(r):
    # 프로필 사진을 쓰려면 img/profile.jpg 를 넣으면 자동으로 표시됩니다.
    if os.path.exists(os.path.join(ROOT, "img", "profile.jpg")):
        return f'<img src="{r}img/profile.jpg" alt="{NAME} 프로필 사진">'
    return "MJ"


FEATURED = [
 ("holo", "holo-1.webp", "Android 앱 · 공공데이터 가공", "음식점 인허가 CSV를 Python으로 정제하고 좌표를 변환해 지도에 올렸고, 면적·지하철 혼잡도·카테고리로 혼밥 점수를 계산했습니다."),
 ("waguwagu", "wagu-4.webp", "Backend · Frontend · DB Migration", "Redis 락으로 여러 Pod의 중복 매칭을 막고, heartbeat와 watchdog으로 끊긴 플레이어 세션을 복구했습니다. 매칭 VPC·RDS·ElastiCache 등을 CloudFormation으로 작성했습니다."),
 ("memorise", "mem-7.webp", "Android 앱 구조 · S3·Cognito 연동", "Kotlin으로 앱 구조를 잡고 PDF 필기와 파일 관리를 만들었으며, S3 저장과 Cognito 로그인을 연동했습니다."),
]
def feat():
    out = []
    for slug, img, role, line in FEATURED:
        p = P[slug]
        out.append(f'''<a class="feat" href="projects/{slug}.html"><div class="fimg"><img src="img/{img}" alt="{p['title']} 화면" loading="lazy"></div><div><div class="per">{p['per']} · {p['type']}</div><h3>{p['title']}</h3><p class="frole">{role}</p><p>{line}</p></div></a>''')
    return '<div class="feats">' + "".join(out) + "</div>"


def tags(lst):
    return '<ul class="tags">' + "".join(f"<li>{html.escape(t)}</li>" for t in lst) + "</ul>"


def plist(items, r=""):
    rows = []
    for p in items:
        rows.append(f"""<li><a class="pitem" href="{r}projects/{p['slug']}.html">
  <div class="per">{p['per']}</div>
  <div><h3>{p['title']} ({p['ko']})<small>{p['type']}</small></h3><p>{p['summary']}</p>{tags(p['tags'])}</div>
</a></li>""")
    return '<ul class="plist">' + "".join(rows) + "</ul>"


def gal(items, h=360):
    figs = "".join(f'<figure><img src="../img/{src}" alt="{html.escape(cap)}" loading="lazy"><figcaption>{cap}</figcaption></figure>' for src, cap in items)
    return f'<div class="gal" style="--h:{h}px"><div class="nav"><button type="button" data-d="-1" aria-label="이전 화면">‹</button><button type="button" data-d="1" aria-label="다음 화면">›</button></div><div class="row">{figs}</div></div>'


def fig(src, cap):
    return f'<figure class="fig"><img src="../img/{src}" alt="{html.escape(cap)}" loading="lazy"><figcaption>{cap} · 누르면 크게 보기</figcaption></figure>'


def table(head, rows, cls="stack"):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    return f'<table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'


def kv(items):
    return '<dl class="kv">' + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in items) + "</dl>"


def case(title, items):
    return f"<h3>{title}</h3>" + kv(items)


def detail(p, team, links, mine, sections):
    ql = "".join(f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' for t, u in links)
    secs = "".join(f'<h2 id="{sid}"{" class=\"first\"" if i == 0 else ""}>{t}</h2>{c}' for i, (sid, t, c) in enumerate(sections))
    body = f"""<a class="back" href="../projects.html">← Projects</a>
<h1 class="t">{p['title']} ({p['ko']})</h1>
<p class="meta"><span>{team}</span><span>{p['per']}</span></p>
{tags(p['tags'])}
<hr style="margin:22px 0">
{f'<div class="go"><b>바로가기</b>{ql}</div>' if ql else ''}
<p class="mine"><strong>맡은 일:</strong> {mine}</p>
<hr>
{secs}"""
    page(f"projects/{p['slug']}.html", f"{p['title']} · {NAME} 포트폴리오", body, p["slug"], p["summary"], "프로젝트",
         toc=[(sid, t) for sid, t, _ in sections])


P = {p["slug"]: p for p in PROJECTS}

# ---------- 소개 ----------
page("index.html", f"{NAME} · 신입 개발자 포트폴리오", f"""
<p class="hello">안녕하세요,</p>
<h1 class="t">Android 앱을 만드는 신입 개발자 {NAME}입니다</h1>
<p class="intro">맡은 기능이 잘 동작하는지 끝까지 확인하고, 막히는 부분은 원인을 좁혀 가며 고칩니다. Kotlin으로 Android 앱 세 개를 팀과 함께 만들며 지도·공공데이터 연동, 손글씨 수식 인식, S3·Cognito 연동처럼 앱 화면 뒤의 데이터와 서버 연결까지 직접 다뤘습니다. 부트캠프에서는 실시간 게임 서버와 AWS 인프라 작업도 맡았습니다.</p>
<hr>
<p class="lbl">대표 프로젝트</p>
{feat()}
<hr>
<p class="lbl">자주 듣는 질문</p>
<div class="qa"><h3>어떤 개발을 해 왔나요?</h3><div class="a">
<p><strong>Android 앱 개발</strong>을 가장 많이 했습니다. Kotlin과 Jetpack Compose로 혼밥 지도 앱, 손글씨 수식 필기 앱, 식재료 인식 냉장고 앱을 만들었고, 부트캠프에서는 <strong>실시간 멀티플레이 웹 게임</strong>의 서버 연결과 랭킹, AWS 환경 작업을 맡았습니다.</p></div></div>
<div class="qa"><h3>문제가 생기면 어떻게 접근하나요?</h3><div class="a">
<p>먼저 <strong>로그를 읽고, 잘 동작하던 이전 코드와 지금 코드를 비교</strong>해 어디서 달라졌는지 찾습니다. 원인을 찾으면 어떤 문제였고 어떻게 고쳤는지 트러블슈팅으로 정리해 둡니다. 그래서 다른 프로젝트에서 같은 문제를 만나도 당황하지 않고 바로 대응할 수 있도록 하고 있습니다.</p></div></div>
<div class="qa"><h3>팀에서는 어떤 역할을 맡았나요?</h3><div class="a">
<p>MEMORISE에서는 <strong>앱 전체 구조</strong>를 잡고 S3·Cognito를 연동했고, HOLO in Seoul에서는 지도·검색 화면과 공공데이터 가공을 맡았습니다. waguwagu에서는 <strong>Backend · Frontend · DB Migration</strong>을 맡아 WebSocket 연결과 랭킹 기능을 개발했습니다.</p></div></div>
<div class="qa"><h3>클라우드는 어디까지 다뤄 봤나요?</h3><div class="a">
<p>waguwagu에서 매칭 VPC, 보안 그룹, ElastiCache, DynamoDB, ECR, RDS를 <strong>CloudFormation 템플릿으로 작성</strong>하고, EKS에 올릴 K8s 리소스를 구성했습니다. 매칭 서버 Pod가 여러 개일 때 생기는 중복 매칭은 Redis 락으로 막았습니다.</p></div></div>
<hr>
<p class="lbl">기술 스택</p>
{table(["분야","사용 기술","작업 경험"],[
 ["앱 개발","Kotlin, Jetpack Compose, Android Studio","앱 화면과 기능, 필기·문서 관리 구현"],
 ["데이터 처리","Python, csv, pyproj","음식점 CSV 가공·필터링, 좌표 변환"],
 ["외부 서비스 연동","Retrofit, Naver Maps SDK / API, Gemini API","지도, 검색, 역지오코딩, 챗봇 연결"],
 ["파일 저장·인증","Amazon S3, Amazon Cognito","파일 저장·불러오기, 로그인·인증 연동"],
 ["클라우드 환경","Amazon EKS, Kubernetes","클러스터 생성·삭제, 게임 서버 Pod 관리"],
 ["공동 개발","WebSocket, RDS / Aurora MySQL","서버 연결, 랭킹 기능 개발과 수정"]])}
""", "about", "Android 앱 개발을 중심으로 데이터 처리와 AWS 작업을 경험한 신입 개발자 송민지의 포트폴리오", "소개")

# ---------- 프로젝트 목록 ----------
page("projects.html", f"프로젝트 · {NAME} 포트폴리오", f"""
<p class="lbl">PROJECTS</p>
{plist(PROJECTS)}
""", "projects", "송민지의 프로젝트 목록", "프로젝트")

# ---------- 이력 ----------
page("experience.html", f"교육 및 활동 · {NAME} 포트폴리오", """
<p class="sec first">EDUCATION</p>
<div class="ent"><div class="per">25.07 — 26.01</div><div><h3>멋쟁이사자처럼 클라우드 엔지니어링 4기</h3><p>AWS 기반 클라우드 교육 · 2025.07.29 – 2026.01.14</p>
<ul><li>최종 프로젝트 <a href="projects/waguwagu.html">waguwagu</a>에서 Backend · Frontend · DB Migration 담당</li><li>EKS 클러스터 생성·삭제 자동화와 게임 서버 Pod 갱신 작업 수행</li></ul></div></div>
<div class="ent"><div class="per">22.03 — 26.02</div><div><h3>경동대학교 컴퓨터공학과</h3><p>4년제 · 2026년 2월 졸업</p>
<ul><li>졸업작품 <a href="projects/memorise.html">MEMORISE</a>, 캡스톤 <a href="projects/fridge.html">모바일 스마트 냉장고</a></li></ul></div></div>
<!-- 자격증을 취득하면 아래 주석을 풀고 내용을 바꾸세요
<p class="sec">CERTIFICATE</p>
<div class="ent"><div class="per">26.00</div><div><h3>자격증 이름</h3><p>발급 기관</p></div></div>
-->
<p class="sec">PROJECTS</p>
<div class="ent"><div class="per">2026</div><div><h3><a href="projects/holo.html">HOLO in Seoul</a></h3><p>서울 열린데이터광장 공모전 제출작 · 2인</p></div></div>
<div class="ent"><div class="per">25.12 — 26.01</div><div><h3><a href="projects/waguwagu.html">waguwagu</a></h3><p>멋쟁이사자처럼 클라우드 4기 최종 프로젝트 · 4인</p></div></div>
<div class="ent"><div class="per">25.03 — 25.06</div><div><h3><a href="projects/memorise.html">MEMORISE</a></h3><p>컴퓨터공학과 졸업작품 · 3인</p></div></div>
<div class="ent"><div class="per">24.09 — 24.12</div><div><h3><a href="projects/fridge.html">모바일 스마트 냉장고</a></h3><p>캡스톤 · 4인</p></div></div>
""", "exp", "송민지의 학력, 교육, 프로젝트 이력", "교육 및 활동")

# ---------- waguwagu ----------
detail(P["waguwagu"], "팀 프로젝트, 4명",
 [("GitHub 저장소", "https://github.com/orgs/ms-waguwagu/repositories")],
 "Backend · Frontend · DB Migration. WebSocket 게임 서버 연결, Redis 락 기반 매칭 중복 방지, 세션 복구 watchdog, 랭킹, CloudFormation·K8s 인프라 구성",
 [
 ("overview", "프로젝트 개요", '''<blockquote>팩맨을 바탕으로 최대 5명이 함께 즐기는 실시간 멀티플레이 웹 게임</blockquote>
<p>멋쟁이사자처럼 클라우드 엔지니어링 4기 최종 프로젝트입니다. 기존 공개 코드는 고칠 범위가 커서 팀에서 게임을 <strong>새로 구현</strong>했고, 매칭 서버와 게임 서버를 분리해 실시간 매칭, 게임 진행, 결과 저장과 랭킹을 <strong>AWS 위에</strong> 구성했습니다.</p>
<dl class="kv"><div><dt>기간</dt><dd>2025.12 ~ 2026.01 (6주)</dd></div><div><dt>인원</dt><dd>4명</dd></div><div><dt>역할</dt><dd>Backend · Frontend · DB Migration</dd></div></dl>''' +
  gal([("wagu-1.webp","메인 화면"),("wagu-4.webp","게임 플레이"),("wagu-5.webp","게임 진행과 실시간 점수판"),("wagu-6.webp","게임 종료 결과"),("wagu-8.webp","메인 화면 주간 랭킹"),("wagu-3.webp","매칭 대기")], 300)),
 ("role", "담당 작업", '''<h3>실시간 통신과 게임 서버</h3>
<dl class="kv">
<div><dt>WebSocket</dt><dd>프론트엔드와 NestJS 게임 서버를 WebSocket으로 연결하고, 게임 엔진·맵·렌더러 코드를 나눠 서버 상태를 화면에 그리는 구조를 만들었습니다.</dd></div>
<div><dt>매칭 → 게임</dt><dd>매칭 서버와 게임 서버 사이의 연결 흐름을 정리했습니다. 게임이 끝나면 게임 서버가 매칭 서버의 내부 API(<code>/internal/game-finished</code>)로 종료를 알리고, 같은 방의 종료 알림이 두 번 가지 않도록 막았습니다.</dd></div>
<div><dt>로그인 유지</dt><dd>OAuth 로그인 상태를 게임 화면까지 유지하고, 게임이 끝난 뒤 플레이어 상태가 다시 대기로 돌아오도록 수정했습니다.</dd></div>
<div><dt>랭킹</dt><dd>주간 랭킹 첫 버전을 DynamoDB로 만들고, 메인 화면에 주간 TOP 10을 보여 주는 화면을 구현했습니다.</dd></div>
<div><dt>DB 이전</dt><dd>운영 DB를 RDS MySQL로 옮기면서 RDS CloudFormation 템플릿을 작성하고, K8s의 DB 설정을 운영 환경에 맞게 정리했습니다. DB 비밀번호는 Secrets Manager에서 받도록 바꾸고, 팀원 설정과 충돌한 DB YAML을 합쳤습니다.</dd></div>
<div><dt>게임 화면</dt><dd>점수, 타이머, 팩맨 입 애니메이션을 추가했습니다.</dd></div>
</dl>
<h3>AWS 인프라 (IaC)</h3>
<dl class="kv">
<div><dt>CloudFormation</dt><dd>매칭 VPC, 게임 서버 보안 그룹, 매칭 대기열·락용 ElastiCache(Valkey), DynamoDB, ECR, 운영용 RDS MySQL 템플릿을 작성했습니다.</dd></div>
<div><dt>Kubernetes</dt><dd>EKS에 올릴 K8s 리소스와 운영 DB·SQS 설정을 구성하고, 매칭 서버용 내부 로드밸런서 서비스를 추가했습니다.</dd></div>
<div><dt>생성·삭제 자동화</dt><dd>자원을 한 번에 지우는 destroy 스크립트를 추가하고, DB 삭제 시 최종 스냅샷이 남지 않도록 설정했습니다. 자동화 명령어로 EKS 클러스터와 관련 자원을 만들고 지웠습니다.</dd></div>
<div><dt>배포 갱신</dt><dd>게임 서버 코드를 고친 뒤 해당 Pod를 삭제해 새 이미지로 다시 띄웠습니다.</dd></div>
</dl>'''),
 ("trouble", "문제 해결",
  case("매칭 서버가 여러 개일 때 같은 플레이어가 중복 매칭되는 문제",[
   ("상황","매칭 서버는 1초마다 대기열을 확인해 방을 만드는데, EKS에서 매칭 서버 Pod가 여러 개 뜨면 각 Pod가 같은 대기열을 동시에 처리할 수 있었습니다. 그러면 같은 플레이어가 두 방에 들어가거나 게임 서버가 중복으로 할당될 수 있었습니다."),
   ("해결","Redis의 <code>SET NX EX</code>로 클러스터 전체에서 하나만 잡을 수 있는 리더 락을 만들었습니다. 락을 잡은 Pod만 매칭을 실행하고, TTL을 2초로 둬서 그 Pod가 죽어도 다른 Pod가 이어받도록 했습니다."),
   ("결과","같은 시점에 여러 Pod가 매칭을 시작하지 않게 했습니다."),
   ("남은 과제","락을 작업이 끝날 때 풀지 않고 TTL로만 만료시켜서, 매칭 한 번이 2초를 넘기면 다른 Pod가 락을 잡아 동시에 실행될 수 있습니다. 작업 시간을 재고 락 연장이나 작업 후 해제를 넣는 것을 다음 개선으로 남겼습니다.")]) +
  case("게임이 비정상 종료되면 플레이어가 '게임 중' 상태에 묶이는 문제",[
   ("상황","브라우저를 닫거나 게임 서버가 끊기면 종료 알림이 오지 않아, 플레이어 상태가 IN_GAME으로 남아 다시 매칭을 할 수 없었습니다."),
   ("해결","게임 서버가 5초마다 매칭 서버로 heartbeat를 보내도록 하고, 매칭 서버에는 10초마다 세션을 훑는 watchdog을 추가했습니다. 30초 넘게 heartbeat가 없는 IN_GAME 세션은 IDLE로 되돌립니다. watchdog도 리더 락을 걸어 한 Pod에서만 돌게 했습니다."),
   ("결과","게임이 끊긴 플레이어도 잠시 뒤 다시 매칭할 수 있게 됐습니다.")]) +
  case("매칭은 끝났는데 일부 플레이어만 게임 화면으로 넘어가는 문제",[
   ("상황","서버에서는 매칭이 완료됐지만 브라우저가 게임 화면으로 전환되지 않았습니다. 처음에는 팀과 함께 소켓 ID를 지정해 <code>match_found</code> 이벤트를 보내도록 고쳤는데, 매칭 서버 Pod가 여러 개가 되자 다시 일부 플레이어에게만 알림이 갔습니다. 플레이어가 연결된 Pod와 매칭을 끝낸 Pod가 달라, 소켓 ID 목록이 Pod마다 따로 있었기 때문입니다."),
   ("해결","매칭 서버에 Socket.IO Redis Adapter를 붙여 Pod끼리 이벤트를 주고받게 하고, 소켓 ID 대신 사용자별 room(<code>user:{userId}</code>)으로 알림을 보내도록 바꿨습니다."),
   ("결과","플레이어가 어느 Pod에 연결돼 있어도 매칭 완료 알림을 받고 게임 화면으로 넘어가게 했습니다.")]) +
  case("새로고침·뒤로가기 한 번에 같은 방 플레이어들의 게임까지 끝나는 문제",[
   ("상황","게임 중 새로고침이나 뒤로가기를 누르면 사용자 정보가 바뀐 채로 방에 다시 들어가, 같은 방의 다른 플레이어들까지 게임이 비정상 종료됐습니다."),
   ("해결","게임 페이지에 들어올 때 방 정보가 없으면 홈으로 보내고, 방 정보 없이는 방 입장 요청(<code>join-room</code>)을 보내지 않게 막았습니다. 새로고침이나 탭 닫기는 게임 이탈로 처리해 서버에 알리고, 남아 있던 방 정보는 지웠습니다. 로그인 토큰은 httpOnly 쿠키에 저장해 새로고침해도 로그인이 유지되게 했습니다."),
   ("결과","한 명이 새로고침해도 다른 플레이어의 게임은 이어지게 했습니다.")])),
 ("arch", "인프라 1 · 아키텍처", '''<p>게임 서버와 매칭 서버를 서로 다른 VPC로 나누고, 서울 리전에 장애가 생길 때를 대비해 도쿄 리전에 같은 구조를 준비했습니다.</p>
<h3>서울 리전 (Primary)</h3>''' + fig("wagu-arch.webp","서울 리전(Primary) 아키텍처") + '''<dl class="kv">
<div><dt>요청 흐름</dt><dd>사용자 → Route 53 → CloudFront. 프론트엔드 정적 파일은 S3에서 내려줍니다.</dd></div>
<div><dt>매칭 VPC</dt><dd>ALB 뒤 EKS에서 NestJS 매칭 서버, ArgoCD, Prometheus·Grafana·Loki를 실행하고, 프라이빗 서브넷에 Aurora MySQL과 ElastiCache for Valkey를 둡니다.</dd></div>
<div><dt>게임 서버 VPC</dt><dd>NLB와 퍼블릭 서브넷의 게임 서버 노드에서 Agones로 게임 서버를 띄웁니다.</dd></div>
<div><dt>VPC 연결</dt><dd>두 VPC는 VPC Peering으로 잇고, SQS는 Interface Endpoint로 내부망에서 접근합니다.</dd></div>
<div><dt>보안·알림</dt><dd>ECR, Secrets Manager, ACM을 쓰고, CloudTrail → EventBridge → SNS로 변경 알림을, CloudWatch로 로그와 지표를 받습니다.</dd></div></dl>
<h3>도쿄 리전 (DR)</h3>''' + fig("wagu-dr.webp","도쿄 리전 DR 아키텍처") + '''<dl class="kv">
<div><dt>같은 구조</dt><dd>서울과 같은 VPC 두 개, EKS, Aurora, ElastiCache, SQS 구조를 도쿄 리전에 구성했습니다.</dd></div>
<div><dt>뺀 구성</dt><dd>Jenkins, ArgoCD, 모니터링 도구는 서울에만 두고, 서비스 운영에 꼭 필요한 구성만 옮겼습니다.</dd></div></dl>'''),
 ("ops", "인프라 2 · 배포와 운영", '''<p>코드를 올리면 Jenkins와 ArgoCD가 EKS까지 자동으로 배포하고, 게임과 매칭 클러스터의 상태를 Grafana 한 화면에서 확인합니다.</p>
<h3>CI/CD 파이프라인</h3>''' + fig("wagu-cicd.webp","Jenkins와 ArgoCD CI/CD 파이프라인") + '''<ol class="flow">
<li>GitHub에 코드를 올리면 Webhook이 Jenkins를 실행합니다.</li>
<li>Jenkins가 코드를 받아 어느 쪽이 바뀌었는지 감지합니다.</li>
<li><strong>게임·매칭 서버</strong>: Docker 이미지를 빌드해 ECR에 올리고, GitHub 매니페스트의 이미지 태그를 바꿉니다.</li>
<li>ArgoCD가 바뀐 매니페스트를 보고 EKS에 롤링 업데이트합니다.</li>
<li><strong>프론트엔드</strong>: S3에 동기화한 뒤 CloudFront 캐시를 무효화합니다.</li></ol>
<h3>모니터링</h3>''' + fig("wagu-mon.webp","Grafana 대시보드: 게임 / 매칭") + '''<dl class="kv">
<div><dt>메트릭</dt><dd>게임 클러스터와 매칭 클러스터에 Prometheus를 각각 두고, Grafana에 데이터 소스 두 개로 연결했습니다.</dd></div>
<div><dt>대시보드</dt><dd>클러스터 전체 CPU·메모리 사용률과 네임스페이스별(game, matching, agones-system, monitoring 등) 사용량을 30초마다 갱신해 봅니다.</dd></div>
<div><dt>로그·추적</dt><dd>로그는 Loki, AWS 쪽 지표와 추적은 CloudWatch와 X-Ray로 확인합니다.</dd></div></dl>'''),
 ("features", "주요 기능", table(["기능","설명"],[
  ["실시간 매칭","매칭 서버가 대기 중인 플레이어를 모아 게임 방을 만듭니다."],
  ["멀티플레이 게임","최대 5명이 같은 맵에서 동시에 플레이하고 점수판이 실시간으로 갱신됩니다."],
  ["결과 저장·랭킹","게임 결과를 DB에 저장하고 주간 랭킹을 보여 줍니다."]])),
 ("stack", "팀 전체 기술 스택", table(["분야","기술"],[
  ["프론트엔드","JavaScript, HTML5 Canvas"],["백엔드·실시간","NestJS, WebSocket / Socket.IO"],
  ["DB·캐시","Amazon Aurora MySQL, ElastiCache for Valkey"],["컨테이너","Docker, Amazon EKS, Agones"],
  ["인프라","CloudFormation, Terraform, S3, CloudFront, Route 53"],["배포 자동화","Jenkins, Amazon ECR, ArgoCD"],
  ["메시징","Amazon SQS"],["모니터링","Prometheus, Grafana, Loki, CloudWatch, X-Ray"]])),
 ("learned", "배운 점", '''<p>실시간 게임이라 점수는 게임 서버의 방 상태에서 바로 갱신해 화면에 보내고, DB에는 게임이 끝나는 순간 최종 점수만 저장하도록 나눴습니다. 화면에 즉시 보여야 하는 값과 기록으로 남길 값을 따로 다뤄야 한다는 것을 알게 됐습니다.</p>
<p>랭킹은 같은 계정이라도 판마다 닉네임을 새로 정하기 때문에, 계정 하나에 점수를 덮어쓰지 않고 플레이 시각과 점수로 한 판씩 기록을 남겼습니다. 주간 랭킹은 DynamoDB 테이블을 주 단위 키로 나누고 TTL로 지난 기록이 자동으로 지워지게 해서, 따로 초기화 작업을 돌리지 않아도 되게 했습니다. 이후 게임 결과는 SQS 대기열을 거쳐 DB에 저장하도록 바뀌었고, 대기열 인프라는 제가 CloudFormation으로 만들었습니다.</p>
<p>가장 어려웠던 건 WebSocket과 Redis 연결이었습니다. 매칭 서버 Pod가 여러 개가 되자, 플레이어가 연결된 Pod와 매칭을 끝낸 Pod가 달라 매칭 완료 알림이 일부 플레이어에게만 갔습니다. Socket.IO Redis Adapter를 붙이고, 소켓 ID 대신 사용자별 room으로 알림을 보내도록 바꿔서 어느 Pod에 연결돼 있어도 알림을 받게 했습니다.</p>
<p>인프라는 CloudFormation으로 만들고 지우면서 자원 사이의 의존 순서를 익혔습니다.</p>'''),
 ])

# ---------- HOLO ----------
detail(P["holo"], "공모전 제출작, 2명",
 [],  # 저장소를 공개하면 [("GitHub 저장소", "https://github.com/HOLO-in-Seoul/holo-seoul-project")] 로 되돌리기
 "지도 검색·카테고리 필터 등 주요 앱 기능, 음식점 공공데이터 가공, 혼밥 점수 로직, Gemini 챗봇 연결, Google Play 배포",
 [
 ("overview", "프로젝트 개요", '''<blockquote>혼자 밥 먹을 곳을 찾는 사람을 위한 혼밥 지도</blockquote>
<p>음식점 <strong>공공데이터</strong>와 지도 검색을 연결하고, 가게마다 <strong>혼밥 점수</strong>를 계산해 보여 주는 앱입니다. 서울 열린데이터광장 공모전에 제출하고 Google Play 내부 테스트 트랙으로 배포했습니다.</p>
<dl class="kv"><div><dt>기간</dt><dd>2026</dd></div><div><dt>인원</dt><dd>2명</dd></div><div><dt>배포</dt><dd>Google Play 내부 테스트</dd></div></dl>''' +
  gal([("holo-1.webp","혼밥 지도와 카테고리 필터"),("holo-2.webp","동네 기준 식당 검색"),("holo-3.webp","Gemini 메뉴 추천 챗봇"),("holo-5.webp","가게 상세: 혼밥 점수와 시간대별 혼잡도"),("holo-6.webp","혼밥 리뷰 남기기"),("holo-4.webp","지도에서 가게 정보 보기")], 420)),
 ("features", "주요 기능", table(["기능","설명"],[
  ["혼밥 지도","지도에서 식당을 혼밥 난이도별 마커로 보여 주고 카테고리로 거릅니다."],
  ["동네 검색","지도 위치의 구·동 이름으로 검색해 그 동네 식당을 찾습니다."],
  ["혼밥 점수","가게 면적, 지하철 혼잡도, 음식 카테고리로 점수를 계산합니다."],
  ["메뉴 추천 챗봇","Gemini로 상황에 맞는 메뉴를 추천합니다."],
  ["혼밥 리뷰","가게별 혼밥 경험을 별점과 글로 남깁니다."]])),
 ("stack", "기술 스택", table(["분야","기술"],[
  ["앱 개발","Kotlin, Jetpack Compose, Android Studio"],["지도·검색","Naver Maps SDK, Naver Local API, NCP Geocoding / Reverse Geocoding"],
  ["API 통신","Retrofit"],["인증·DB","Firebase Auth, Firestore"],["AI 챗봇","Gemini 2.5 Flash"],
  ["데이터 처리","Python, csv, pyproj"],["공공데이터","서울시 음식점 인허가 데이터, 서울교통공사 지하철 혼잡도 CSV"],["배포","Google Play 내부 테스트"]])),
 ("data", "음식점 데이터 처리", '''<p>Python으로 음식점 인허가 CSV를 정리하고 지도에서 쓸 수 있는 형태로 가공했습니다.</p>
<ol class="flow"><li>CSV 인코딩과 행 구조 확인</li><li>쉼표가 섞인 면적 값을 숫자로 변환</li><li>영업 상태와 좌표 유효성으로 필터링</li><li>pyproj로 TM 좌표를 WGS84 위도·경도로 변환</li><li>서울 범위를 벗어난 좌표 제외</li><li>가게명과 좌표로 검색 결과와 연결</li></ol>
<p class="note">오류 바이트를 건너뛰며 일부 정보가 빠졌을 수 있어, 원본 데이터와 대조하는 작업을 다음 과제로 남겼습니다.</p>'''),
 ("score", "혼밥 점수 계산", '''<p>가게 면적, 시간대별 지하철 혼잡도, 음식 카테고리를 각각 0~5점으로 환산해 가중 합산했습니다. 리뷰가 없을 때의 가중치는 다음과 같습니다.</p>
<div class="bars"><div class="bar"><span>공간 쾌적함</span><div><span style="width:45%"></span></div><b>45%</b></div>
<div class="bar"><span>교통 혼잡도</span><div><span style="width:35%"></span></div><b>35%</b></div>
<div class="bar"><span>음식 카테고리</span><div><span style="width:20%"></span></div><b>20%</b></div></div>
<p class="note">정해 둔 규칙으로 계산한 점수이며 실제 만족도를 검증한 값은 아닙니다. 리뷰 유무에 따라 가중치를 바꾸는 구조까지 설계했고, 리뷰 기반 점수 연동은 다음 과제로 남겼습니다.</p>'''),
 ("role", "담당 작업", '''<ul><li>지도 검색창, 카테고리 필터 등 주요 앱 기능 구현</li><li>DB 연동</li><li>음식점 인허가 데이터를 가공해 검색 결과와 연결</li><li>혼밥 점수 계산 로직 구현</li><li>Gemini 메뉴 추천 챗봇 화면과 API 연결</li><li>Google Play 내부 테스트 트랙으로 배포</li></ul>'''),
 ("trouble", "문제 해결",
  case("지도 중심으로 검색하면 다른 동네 식당이 나오는 문제",[
   ("문제","지도 중심 좌표만으로 검색하니 의도한 동네와 다른 결과가 나왔습니다."),
   ("해결","역지오코딩으로 구·동 이름을 얻어 ‘동네명 + 검색어’로 검색하고, 결과를 거리순으로 정리해 상위 5개를 인허가 데이터와 매칭했습니다."),
   ("확인","안정 버전 ViewModel로 되돌린 뒤 로그로 동네별 검색 결과를 확인했습니다.")]) +
  case("CSV 인코딩 오류와 좌표계 차이",[
   ("문제","CSV 인코딩 오류가 나고, <code>1,299.92</code>처럼 쉼표가 들어간 면적 값과 지도에서 쓸 수 없는 TM 좌표가 섞여 있었습니다."),
   ("해결","인코딩 오류를 처리하고 면적 값을 숫자로 바꿨습니다. 컬럼이 부족한 행은 제외하고 TM 좌표를 WGS84로 변환했습니다."),
   ("결과","서울 범위 안의 좌표만 남겨 지도에 올렸습니다.")]) +
  case("지도 마커 갱신과 NCP 인증 오류",[
   ("문제","마커 표시가 불안정했고, Geocoding 호출에서 NCP 인증 오류가 났습니다."),
   ("해결","마커 상태를 StateFlow로 관리하도록 바꾸고, Geocoding용 Retrofit 인터페이스를 분리해 Base URL을 고쳤습니다.")])), ("learned", "배운 점", '''<p>음식 키워드로 검색해도 롯데리아나 KFC 같은 패스트푸드점이 결과에 나오지 않는 문제가 있었습니다. 제출 기한 안에 고치지 못해 가장 아쉬움이 남는 부분입니다.</p>
<p>다시 한다면 검색 API가 돌려준 결과, 인허가 데이터와 매칭한 결과, 카테고리 필터를 거친 결과를 단계별로 로그에 남겨 어디에서 가게가 빠지는지부터 확인하겠습니다. 공공데이터와 외부 검색 결과를 이어 붙이는 구조에서는 두 데이터가 가게를 서로 다르게 부를 수 있다는 점도 함께 살펴보려 합니다.</p>'''),
 ])

# ---------- MEMORISE ----------
detail(P["memorise"], "졸업작품, 3명",
 [("GitHub 저장소", "https://github.com/MEMORISE-25-1/memorise")],
 "Kotlin 앱 전체 구조, 메모·필기 파일 관리, PDF 위 필기, Amazon S3·Cognito 연동, 수식 인식·계산 기능 통합과 테스트",
 [
 ("overview", "프로젝트 개요", '''<blockquote>손글씨 수식을 인식하고 계산까지 해 주는 필기 앱</blockquote>
<p>메모 작성, PDF 불러오기와 필기, 파일 저장에 <strong>손글씨 수식 인식·계산</strong> 기능을 하나로 묶은 졸업작품입니다.</p>
<dl class="kv"><div><dt>기간</dt><dd>2025.03 ~ 2025.06</dd></div><div><dt>인원</dt><dd>3명</dd></div></dl>''' +
  gal([("mem-1.webp","노트 목록"),("mem-3.webp","메모 형식 선택"),("mem-5.webp","필기 도구"),("mem-6.webp","텍스트 입력"),("mem-7.webp","수식 인식 결과"),("mem-8.webp","계산기: 방정식 풀이"),("mem-10.webp","계산기: 수식 기록"),("mem-11.webp","이름 수정, PDF 저장")], 420)),
 ("features", "주요 기능", table(["기능","설명"],[
  ["필기·메모","펜, 형광펜, 지우개와 색상으로 필기하고 텍스트를 함께 입력합니다."],
  ["PDF 필기","PDF를 불러와 문서 위에 바로 필기하고 PDF로 저장합니다."],
  ["수식 인식","손글씨 수식을 ML Kit과 Mathpix API로 인식합니다."],
  ["수식 계산","인식한 수식을 SymPy로 풀고 계산 기록을 남깁니다."],
  ["파일 저장·로그인","Amazon S3에 파일을 저장하고 Cognito로 로그인합니다."]])),
 ("stack", "기술 스택", table(["분야","기술"],[
  ["앱 개발","Kotlin, Android Studio"],["문자·수식 인식","ML Kit, Mathpix API"],["수식 계산","Python, SymPy"],
  ["파일 저장","Amazon S3"],["로그인·인증","Amazon Cognito"]])),
 ("role", "담당 작업", '''<ul><li>Kotlin으로 Android 앱 전체 구조 구성</li><li>메모와 필기 파일 관리 기능 구현</li><li>PDF 불러오기와 문서 위 필기 기능 구현</li><li>Amazon S3로 파일 저장·불러오기 연동</li><li>Amazon Cognito로 로그인·인증 연동</li><li>수식 인식·계산 기능을 앱에 통합하고 테스트</li></ul>'''),
 ("trouble", "문제 해결", case("다시 로그인하면 손글씨가 보이지 않는 문제",[
  ("문제","손글씨를 저장하고 다시 로그인하면 텍스트는 남아 있는데 손글씨만 보이지 않았습니다."),
  ("확인","저장된 JSON의 좌표를 출력해 손글씨 데이터가 남아 있음을 확인하고, 화면에 그리는 과정의 색상 처리를 점검했습니다."),
  ("해결","불러온 손글씨의 색상을 검정으로 고정하자 필기가 다시 표시됐습니다."),
  ("남은 과제","사용자가 고른 색상을 그대로 복원하는 부분을 개선 과제로 남겼습니다.")])),
 ])

# ---------- 스마트 냉장고 ----------
detail(P["fridge"], "캡스톤, 4명",
 [],
 "Firebase 식재료 저장·조회, 카테고리별 식재료 화면, 정적 레시피 데이터 연결과 재료별 레시피 조회",
 [
 ("overview", "프로젝트 개요", '''<blockquote>촬영한 식재료를 인식해 등록하고, 가진 재료로 레시피를 추천하는 앱</blockquote>
<dl class="kv"><div><dt>기간</dt><dd>2024년 2학기 (약 15주)</dd></div><div><dt>인원</dt><dd>4명</dd></div></dl>''' +
  gal([("fr-3.webp","메인 화면"),("fr-4.webp","식재료 등록: 사진 선택"),("fr-5.webp","인식 결과 확인 후 추가"),("fr-6.webp","저장된 식재료"),("fr-7.webp","레시피 검색"),("fr-8.webp","레시피 상세")], 420)),
 ("features", "주요 기능", table(["기능","설명"],[
  ["식재료 등록·관리","촬영하거나 불러온 사진에서 식재료를 인식하고, 사용자가 확인하면 저장합니다. 등록한 식재료는 카테고리별로 봅니다."],
  ["레시피 추천","보유 식재료를 고르면 정적 레시피 데이터셋에서 맞는 레시피를 찾아 카테고리별로 보여 줍니다."]])),
 ("stack", "기술 스택", table(["분야","기술"],[
  ["앱 개발","Kotlin, Android Studio"],["이미지 입력","Android 카메라 호출, 저장된 사진 불러오기"],
  ["식재료 인식","TensorFlow Lite"],["식재료 저장","Firebase Database"],["레시피 데이터","정적 레시피 데이터셋"]])),
 ("flow", "기능 흐름", '''<h3>식재료 등록</h3><ol class="flow"><li>사진 촬영·선택</li><li>TensorFlow Lite로 인식</li><li>사용자 확인</li><li>Firebase에 저장</li><li>카테고리별 조회</li></ol>
<h3>레시피 조회</h3><ol class="flow"><li>보유 식재료 선택</li><li>정적 레시피 데이터 조회</li><li>재료·카테고리에 맞는 레시피 표시</li></ol>'''),
 ("role", "담당 작업", '''<ul><li>Firebase와 앱을 연결해 식재료 데이터를 저장·조회하는 코드 구현</li><li>식재료를 카테고리별로 조회해 화면에 표시</li><li>정적 레시피 데이터를 앱에 연결</li><li>선택한 식재료와 카테고리에 맞는 레시피를 조회·표시하는 코드 구현</li></ul>'''),
 ])
