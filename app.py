"""임은결 Lim Eungyeol — 졸업작품전 홍보 사이트 (Streamlit)

실행: streamlit run app.py
"""

import base64
from pathlib import Path

import streamlit as st

from content import (
    ARTIST, HERO_DESC, HERO_IMAGE, HERO_QUOTE,
    INTRO_BODY, INTRO_POEM, OUTRO, WORKS,
)

BASE_DIR = Path(__file__).parent
IMG_DIR = BASE_DIR / "assets" / "images"

st.set_page_config(
    page_title=f"{ARTIST['name_ko']} {ARTIST['name_en']} | 졸업작품전",
    page_icon="🕯️",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ---------------------------------------------------------------- 도우미 함수
def html(markup: str) -> None:
    """HTML 출력. 들여쓰기·빈 줄을 제거해 마크다운 코드블록으로 오인되지 않게 함."""
    clean = "\n".join(line.strip() for line in markup.splitlines() if line.strip())
    st.markdown(clean, unsafe_allow_html=True)


def nl2br(text: str) -> str:
    return text.strip().replace("\n", "<br>")


@st.cache_data
def img_data_uri(filename: str) -> str | None:
    """이미지를 base64 data URI로 변환 (HTML/CSS 안에서 쓰기 위함)."""
    path = IMG_DIR / filename
    if not path.exists():
        return None
    mime = "image/png" if path.suffix.lower() == ".png" else "image/jpeg"
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode()}"


def load_css() -> None:
    css = (BASE_DIR / "assets" / "style.css").read_text(encoding="utf-8")
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


# ---------------------------------------------------------------- 섹션
def render_nav() -> None:
    html(f"""
    <div class="topnav">
      <span class="logo">{ARTIST['name_ko']}</span>
      <span class="menu">
        <a href="#about" target="_self">About</a>
        <a href="#works" target="_self">Works</a>
        <a href="#contact" target="_self">Contact</a>
      </span>
    </div>
    """)


def render_hero() -> None:
    bg = img_data_uri(HERO_IMAGE)
    overlay = "linear-gradient(rgba(20,29,41,.72), rgba(20,29,41,.88))"
    if bg:
        style = f"background-image: {overlay}, url('{bg}');"
    else:
        style = ("background: radial-gradient(ellipse at 50% 35%, "
                 "rgba(232,184,109,.22), transparent 55%), #141D29;")
    insta = ARTIST["instagram"]
    html(f"""
    <section class="hero" id="home" style="{style}">
      <h1 class="hero-name fade-in">{ARTIST['name_ko']}</h1>
      <div class="hero-name-en fade-in delay-1">{ARTIST['name_en'].upper()}</div>
      <div class="hero-contact fade-in delay-1">
        <a href="mailto:{ARTIST['email']}">✉ {ARTIST['email']}</a>
        <a href="https://instagram.com/{insta}" target="_blank">@{insta}</a>
      </div>
      <div class="hero-quote fade-in delay-2">{HERO_QUOTE}</div>
      <div class="hero-desc fade-in delay-3">{nl2br(HERO_DESC)}</div>
      <div class="scroll-hint">SCROLL ↓</div>
    </section>
    """)


def render_intro() -> None:
    body = "".join(f"<p>{p}</p>" for p in INTRO_BODY)
    body = body.replace("‘향유’", "<strong>‘향유’</strong>")
    html(f"""
    <section class="section" id="about">
      <div class="section-label">02 · ABOUT</div>
      <div class="section-title">작업 소개</div>
      <div class="intro-poem">{nl2br(INTRO_POEM)}</div>
      <div class="intro-body">{body}</div>
    </section>
    """)


@st.dialog("작품 보기", width="large")
def show_work(work: dict) -> None:
    path = IMG_DIR / work["image"]
    if path.exists():
        st.image(str(path), width="stretch")
    html(f"""
    <div class="work-title">{work['title']}</div>
    {f'<div class="work-info">{work["info"]}</div>' if work.get("info") else ''}
    <div class="work-desc">{work['desc']}</div>
    """)


def render_work_card(idx: int, work: dict) -> None:
    path = IMG_DIR / work["image"]
    if path.exists():
        st.image(str(path), width="stretch")
    else:
        html(f'<div class="placeholder">assets/images/{work["image"]}<br>파일을 넣어주세요</div>')
    html(f"""
    <div class="work-title">{work['title']}</div>
    {f'<div class="work-info">{work["info"]}</div>' if work.get("info") else ''}
    <div class="work-desc">{work['desc']}</div>
    """)
    if path.exists() and st.button("크게 보기", key=f"view_{idx}"):
        show_work(work)


def render_gallery() -> None:
    html("""
    <section class="section" id="works" style="padding-bottom:20px">
      <div class="section-label">03 · WORKS</div>
      <div class="section-title">작품 갤러리</div>
    </section>
    """)
    for row_start in range(0, len(WORKS), 2):
        cols = st.columns(2, gap="large")
        for offset, col in enumerate(cols):
            i = row_start + offset
            if i < len(WORKS):
                with col:
                    render_work_card(i, WORKS[i])
        st.write("")
        st.write("")


def render_outro() -> None:
    lines = "".join(
        f'<p class="fade-in{" highlight" if i == len(OUTRO) - 1 else ""}">{line}</p>'
        for i, line in enumerate(OUTRO)
    )
    insta = ARTIST["instagram"]
    html(f"""
    <section class="outro" id="contact">
      {lines}
      <div class="outro-name">{ARTIST['name_ko']} {ARTIST['name_en']}</div>
      <div class="hero-contact">
        <a href="mailto:{ARTIST['email']}">✉ {ARTIST['email']}</a>
        <a href="https://instagram.com/{insta}" target="_blank">@{insta}</a>
      </div>
    </section>
    <div class="footer">
      © {ARTIST['year']} {ARTIST['name_ko']} · {ARTIST['exhibition']}
    </div>
    """)


# ---------------------------------------------------------------- 실행
load_css()
render_nav()
render_hero()
render_intro()
render_gallery()
render_outro()
