# 임은결 Lim Eungyeol — 졸업작품전 홍보 사이트

Streamlit 한 페이지 사이트입니다. 01 첫 화면, 02 작업 소개, 03 작품 갤러리, 04 마지막 화면 순서로 스크롤됩니다.

## 폴더 구조

```
eungyeol-exhibition/
├─ app.py                # 화면 구성 (섹션별 함수)
├─ content.py            # 모든 문구·작품 정보 ← 문구 수정은 여기서
├─ requirements.txt
├─ .streamlit/config.toml  # 테마 색상
└─ assets/
    ├─ style.css         # 디자인 (색상·폰트·애니메이션·모바일)
    └─ images/           # ← 이미지 넣는 곳
```

## 1. 이미지 넣기

`assets/images/` 폴더에 아래 파일명으로 넣습니다. 긴 변은 1600~2000px, 한 장에 1MB 안팎을 권장합니다.

| 파일명 | 용도 |
|---|---|
| `hero.jpg` | 첫 화면 배경 (어둡게 처리됨, 없으면 그라데이션) |
| `work01.jpg` | 수로와 불빛이 있는 겨울 도시 |
| `work02.jpg` | 갈색 건물의 크리스마스 |
| `work03.jpg` | 초록색 건물의 크리스마스 |
| `work04.jpg` | 창가에 나란히 앉은 두 강아지 |

이미지가 없으면 해당 자리에 안내 박스가 표시됩니다.
재료, 크기, 연도 같은 캡션은 `content.py`의 `info` 칸에 적으면 됩니다. 예: `"캔버스에 유채, 72.7×60.6cm, 2026"`

## 2. 로컬 실행

```bash
pip install -r requirements.txt
streamlit run app.py
```

## 3. 배포 (Streamlit Community Cloud)

1. GitHub에 새 저장소(Public)를 만들고 이 폴더 전체를 올립니다. `.streamlit` 폴더도 포함해야 합니다.
2. https://share.streamlit.io 에서 **Create app**을 누르고 저장소, 브랜치, `app.py`를 선택합니다.
3. App URL을 `eungyeol.streamlit.app`처럼 정하고 **Deploy**를 누릅니다.
4. 완성된 URL로 QR 코드를 만들어 리플릿이나 캡션에 넣습니다.

> 접속이 한동안 없으면 앱이 잠자기 상태가 됩니다. 전시 기간에는 매일 아침 한 번 접속해서 깨워 두세요.

## 4. ChatGPT Codex로 수정할 때 쓰는 프롬프트 예시

이 저장소를 Codex에 연결한 뒤 아래처럼 요청하면 됩니다.

```
이 저장소는 Streamlit 기반 졸업전시 홍보 사이트야.
- 문구는 content.py, 디자인은 assets/style.css, 화면 구성은 app.py에 있어.
- 기존 색상(#1E2A3A 남색, #E8B86D 앰버, #F5EFE6 크림)과 폰트(Gowun Batang, Pretendard)는 유지해줘.
- 모바일(768px 이하)에서도 깨지지 않게 해줘.

요청: [여기에 원하는 수정 사항]
```

요청 예시:
- "content.py에 전시 기간·장소 정보를 추가하고, 첫 화면 연락처 아래에 작게 보여줘."
- "갤러리 이미지에 마우스를 올리면 살짝 밝아지는 효과를 넣어줘."
- "마지막 화면 문장이 스크롤할 때 하나씩 나타나게 바꿔줘."
