import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

# 페이지 설정
st.set_page_config(
    page_title="합동과 선대칭도형",
    page_icon="📐",
    layout="wide"
)

# 제목
st.title("📐 합동과 선대칭도형 학습")
st.write("기하학의 기본 개념인 합동과 선대칭도형에 대해 학습합니다.")

# 사이드바 네비게이션
st.sidebar.title("📚 학습 메뉴")
menu = st.sidebar.radio(
    "학습할 주제를 선택하세요:",
    ["소개", "합동(Congruence)", "선대칭도형(Line Symmetry)", "연습 문제"]
)

# 소개 페이지
if menu == "소개":
    st.header("🎯 이 페이지에 대해")
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("✨ 합동(Congruence)")
        st.write("""
        두 도형이 합동이라는 것은 한 도형을 회전, 평행이동, 대칭이동으로 
        다른 도형과 정확히 일치시킬 수 있다는 의미입니다.
        """)
    
    with col2:
        st.subheader("🪞 선대칭도형(Line Symmetry)")
        st.write("""
        선대칭도형은 한 직선을 기준으로 양쪽이 대칭인 도형입니다.
        이 직선을 대칭축이라고 합니다.
        """)

# 합동 학습 페이지
elif menu == "합동(Congruence)":
    st.header("합동(Congruence) 이해하기")
    
    st.subheader("📌 합동의 정의")
    st.info("""
    두 도형 A와 B가 합동이라는 것은 다음 중 하나의 변환으로 
    A를 B에 일치시킬 수 있다는 의미입니다:
    - 평행이동(Translation)
    - 회전(Rotation)
    - 대칭이동(Reflection)
    """)
    
    st.subheader("🔍 합동의 성질")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.write("✓ 대응하는 변의 길이가 같다")
    
    with col2:
        st.write("✓ 대응하는 각의 크기가 같다")
    
    with col3:
        st.write("✓ 도형의 넓이가 같다")
    
    st.subheader("📊 시각화")
    # 기본 구조만 작성
    st.write("여기에 합동 도형의 예시가 표시됩니다.")

# 선대칭도형 학습 페이지
elif menu == "선대칭도형(Line Symmetry)":
    st.header("선대칭도형(Line Symmetry) 이해하기")
    
    st.subheader("📌 선대칭도형의 정의")
    st.info("""
    한 직선을 기준으로 양쪽이 정확히 같은 모양인 도형을 선대칭도형이라고 합니다.
    이 기준이 되는 직선을 '대칭축'이라고 부릅니다.
    """)
    
    st.subheader("🔍 선대칭도형의 성질")
    properties = [
        "대칭축을 기준으로 양쪽이 같다",
        "대칭축 위의 점은 변하지 않는다",
        "대칭축에 수직인 직선으로 대칭 이동한다"
    ]
    
    for i, prop in enumerate(properties, 1):
        st.write(f"{i}. ✓ {prop}")
    
    st.subheader("📊 시각화")
    st.write("여기에 선대칭도형의 예시가 표시됩니다.")

# 연습 문제 페이지
elif menu == "연습 문제":
    st.header("✏️ 연습 문제")
    
    st.subheader("문제 1: 합동")
    st.write("아래 두 도형이 합동인지 판단하고 이유를 설명하세요.")
    st.write("(연습 문제 내용이 여기에 추가됩니다)")
    
    st.subheader("문제 2: 선대칭도형")
    st.write("아래 도형의 대칭축의 개수를 찾으세요.")
    st.write("(연습 문제 내용이 여기에 추가됩니다)")
