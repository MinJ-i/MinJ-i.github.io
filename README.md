# minj-i.github.io

신입 개발자 송민지의 포트폴리오 사이트입니다.

**https://minj-i.github.io**

## Pages

| 경로 | 내용 |
|---|---|
| `/` | 소개, 자주 듣는 질문, 기술 스택 |
| `/projects.html` | 프로젝트 목록 |
| `/projects/*.html` | 프로젝트 상세 (HOLO in Seoul, waguwagu, MEMORISE, 모바일 스마트 냉장고) |
| `/experience.html` | 경력 및 교육 |

## Stack

- HTML, CSS, Vanilla JavaScript (프레임워크 없는 정적 사이트)
- Python으로 공통 레이아웃과 페이지를 생성 (`_build/build.py`)
- GitHub Pages 배포

## Build

```bash
python _build/build.py
```

페이지 내용은 `_build/build.py`에서 관리하며, 실행하면 루트의 HTML 파일이 다시 생성됩니다.
