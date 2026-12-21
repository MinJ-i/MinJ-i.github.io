# 송민지 포트폴리오 사이트

GitHub Pages로 배포하는 정적 웹사이트입니다. 서버나 별도 설치 없이 HTML, CSS, JS 파일만으로 동작합니다.

## 폴더 구성

| 파일·폴더 | 하는 일 |
|---|---|
| `index.html` | 소개 페이지 (첫 화면) |
| `projects.html` | 프로젝트 목록 |
| `projects/*.html` | 프로젝트 상세 4개 (holo, waguwagu, memorise, fridge) |
| `experience.html` | 경력 및 교육 |
| `style.css` | 디자인 전체 (색, 글꼴, 배치) |
| `site.js` | 이미지 넘기기·크게 보기, 오른쪽 목차 표시 |
| `img/` | 사진과 캡처 |
| `_build/build.py` | 위 html 파일들을 만드는 스크립트. **글 내용은 여기서 고칩니다** |

`_build` 폴더는 GitHub Pages가 사이트에 노출하지 않으니 저장소에 함께 올려 두세요.

---

## 1. 처음 배포하기

1. https://github.com 에 로그인합니다.
2. 오른쪽 위 **+ → New repository**를 누릅니다.
3. Repository name에 **`MinJ-i.github.io`** 를 정확히 입력합니다. (아이디가 바뀌면 `아이디.github.io`)
4. **Public**을 고르고 **Create repository**를 누릅니다.
5. 새 저장소 화면에서 **uploading an existing file** 링크를 누릅니다.
6. 이 폴더 안의 파일과 폴더를 **전부** 끌어다 놓습니다. (`index.html`이 저장소 맨 위에 있어야 합니다. 폴더째 한 번 더 감싸서 올리면 안 됩니다.)
7. 아래 **Commit changes**를 누릅니다.
8. 저장소의 **Settings → Pages**에서 Source가 **Deploy from a branch**, Branch가 **`main` / `(root)`** 인지 확인하고 Save를 누릅니다.
9. 1~3분 뒤 **https://minj-i.github.io** 에 접속하면 사이트가 보입니다. 상태는 저장소의 **Actions** 탭에서 확인할 수 있습니다.

> 안 열리면: 저장소 이름 철자, `index.html` 위치(맨 위인지), Settings → Pages 설정을 다시 확인하세요. 브라우저 새로고침은 Ctrl+F5.

---

## 2. 내용 고치기 (유지보수)

### 간단한 방법: 웹에서 바로 고치기
오타나 문장 몇 개를 고칠 때 좋습니다.

1. GitHub 저장소에서 고칠 html 파일(예: `projects/holo.html`)을 엽니다.
2. 오른쪽 위 연필 아이콘을 누르고 글을 고친 뒤 **Commit changes**를 누릅니다.
3. 1~2분 뒤 사이트에 반영됩니다.

⚠️ 이렇게 고친 내용은 `_build/build.py`에는 반영되지 않습니다. 나중에 build.py로 다시 만들면 덮어써지니, **같은 내용을 build.py에도 고쳐 두세요.**

### 권장 방법: build.py에서 고치고 다시 만들기
여러 페이지에 걸친 수정, 프로젝트 추가, 사이드바 메뉴 변경은 이 방법을 쓰세요. 컴퓨터에 Python 3만 있으면 됩니다.

1. 저장소를 내 컴퓨터로 받습니다. (GitHub Desktop 사용 추천: **Code → Open with GitHub Desktop**)
2. `_build/build.py`를 메모장이나 VS Code로 열어 내용을 고칩니다.
   - 프로젝트 목록 정보(이름, 기간, 한 줄 소개, 태그): 파일 위쪽 `PROJECTS = [...]`
   - 소개 페이지: `# ---------- 소개 ----------` 아래
   - 경력 및 교육: `# ---------- 이력 ----------` 아래
   - 프로젝트 상세: `# ---------- waguwagu ----------` 처럼 프로젝트 이름 아래
3. 저장소 폴더에서 터미널을 열고 실행합니다.
   ```
   python _build/build.py
   ```
   html 파일들이 새로 만들어집니다.
4. `index.html`을 더블클릭해 브라우저에서 확인합니다.
5. GitHub Desktop에서 **Commit → Push** 하면 사이트에 반영됩니다.

---

## 3. 자주 하는 수정

**프로필 사진 넣기**
사진을 `img/profile.jpg` 이름으로 넣고 `python _build/build.py`를 실행하면 MJ 이니셜 대신 사진이 나옵니다. (정사각형에 가까운 사진 추천)

**자격증 추가**
build.py에서 `자격증을 취득하면`을 검색해 주석(`<!--`, `-->`)을 지우고 내용을 바꾼 뒤 다시 실행합니다.

**프로젝트 추가**
1. `PROJECTS = [...]` 맨 앞에 새 항목을 추가합니다 (최근 것이 위로).
2. 파일 아래쪽의 `detail(P["holo"], ...)` 블록 하나를 복사해 새 프로젝트 내용으로 바꿉니다.
3. 캡처는 `img/`에 넣고, 다시 실행합니다.

**이미지 교체**
`img/` 안의 같은 이름 파일을 바꿔 끼우면 됩니다. 용량이 큰 사진은 가로 1200px 정도로 줄이고 `.webp`나 `.jpg`로 저장하세요.

**테마 색 바꾸기**
`style.css` 맨 위의 `--acc`(강조색), `--accbg`(선택 배경), `--back`(바깥 배경), `--side`(사이드바)를 바꿉니다. 괄호 안 앞 값이 밝은 화면, 뒤 값이 어두운 화면용입니다.

---

## 4. 나중에 내 도메인 연결하기 (선택)

1. 가비아, Namecheap 등에서 도메인을 삽니다.
2. 저장소 **Settings → Pages → Custom domain**에 도메인을 입력하고 Save.
3. 도메인 업체의 DNS 설정에 GitHub 안내대로 레코드를 추가합니다.
   - `www.내도메인` → CNAME → `minj-i.github.io`
   - 루트 도메인 → A 레코드 4개: `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
4. 연결되면 **Enforce HTTPS**를 켭니다.

최신 안내: https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site

## 넣지 않은 파일
`google-services.json` 같은 키 파일, 계약서 등 개인 문서는 이 저장소에 절대 올리지 마세요. 저장소가 Public이면 누구나 볼 수 있습니다.
