import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
import runpy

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
    ["소개", "합동(Congruence)", "합동 탐구", "선대칭도형(Line Symmetry)", "선대칭 탐구", "연습 문제"]
)

# 합동 도형 시각화 함수
def draw_congruent_shapes():
    fig, ax = plt.subplots(1, 1, figsize=(10, 5))
    
    # 첫 번째 삼각형
    triangle1 = plt.Polygon([[1, 1], [3, 1], [2, 3]], 
                           fill=True, alpha=0.6, color='blue', 
                           edgecolor='black', linewidth=2)
    ax.add_patch(triangle1)
    ax.text(2, 1.5, '도형 A', fontsize=12, ha='center', weight='bold')
    
    # 두 번째 삼각형 (회전된)
    triangle2 = plt.Polygon([[5, 2], [7, 2], [6, 4]], 
                           fill=True, alpha=0.6, color='red', 
                           edgecolor='black', linewidth=2)
    ax.add_patch(triangle2)
    ax.text(6, 2.5, '도형 B', fontsize=12, ha='center', weight='bold')
    
    # 화살표로 변환 표시
    ax.annotate('', xy=(4.5, 2.5), xytext=(3.5, 2.5),
                arrowprops=dict(arrowstyle='->', lw=2, color='green'))
    ax.text(4, 2.9, '회전', fontsize=11, ha='center', color='green', weight='bold')
    
    ax.set_xlim(0, 8)
    ax.set_ylim(0, 5)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title('합동: 두 도형은 크기와 모양이 같습니다', fontsize=14, weight='bold', pad=20)
    
    return fig

# 선대칭도형 시각화 함수
def draw_line_symmetry():
    fig, ax = plt.subplots(1, 1, figsize=(10, 5))
    
    # 대칭축
    ax.axvline(x=5, color='red', linestyle='--', linewidth=2, label='대칭축')
    
    # 왼쪽 도형
    left_shape = plt.Polygon([[2, 1], [4, 1], [4, 3], [2, 3]], 
                            fill=True, alpha=0.6, color='purple', 
                            edgecolor='black', linewidth=2)
    ax.add_patch(left_shape)
    ax.text(3, 2, '원본', fontsize=11, ha='center', weight='bold')
    
    # 오른쪽 도형 (대칭)
    right_shape = plt.Polygon([[6, 1], [8, 1], [8, 3], [6, 3]], 
                             fill=True, alpha=0.6, color='cyan', 
                             edgecolor='black', linewidth=2)
    ax.add_patch(right_shape)
    ax.text(7, 2, '대칭상', fontsize=11, ha='center', weight='bold')
    
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title('선대칭: 대칭축을 기준으로 양쪽이 정확히 같습니다', fontsize=14, weight='bold', pad=20)
    
    return fig


def figure_to_image(fig):
    fig.canvas.draw()
    buf = fig.canvas.buffer_rgba()
    img = np.frombuffer(buf, dtype=np.uint8)
    img = img.reshape(fig.canvas.get_width_height()[::-1] + (4,))
    img = img[:, :, :3]
    plt.close(fig)
    return img


def create_interactive_congruent_image(angle, shift):
    fig, ax = plt.subplots(figsize=(10, 5))
    triangle1 = plt.Polygon([[1, 1], [3, 1], [2, 3]], closed=True, fill=True, color="#5B8FF9", edgecolor="black")
    ax.add_patch(triangle1)
    ax.text(2, 1.4, "A", fontsize=14, ha="center", weight="bold")

    points = np.array([[5, 1], [7, 1], [6, 3]], dtype=float)
    center = points.mean(axis=0)
    theta = np.deg2rad(angle)
    rotation = np.array([[np.cos(theta), -np.sin(theta)], [np.sin(theta), np.cos(theta)]])
    transformed = (points - center) @ rotation.T + center + np.array([shift, 0.0])
    triangle2 = plt.Polygon(transformed, closed=True, fill=True, color="#FF7A45", edgecolor="black", alpha=0.7)
    ax.add_patch(triangle2)
    ax.text(transformed[:, 0].mean(), transformed[:, 1].mean(), "B", fontsize=14, ha="center", weight="bold")

    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4)
    ax.set_aspect('equal')
    ax.axis("off")
    ax.set_title("합동 탐구: 도형을 회전하고 이동하여 겹쳐보세요", fontsize=14, weight='bold', pad=20)
    fig.tight_layout()
    return fig

# 소개 페이지
if menu == "소개":
    st.header("🎯 이 페이지에 대해")
    st.write("합동과 선대칭도형의 개념을 시각적으로 학습합니다.")
    
    st.subheader("✨ 학습 목표")
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("📌 **합동(Congruence)**")
        st.write("""
        - 두 도형이 정확히 같은 크기와 모양
        - 평행이동, 회전, 대칭이동으로 일치 가능
        - 대응하는 변의 길이와 각이 모두 같음
        """)
    
    with col2:
        st.write("🪞 **선대칭도형(Line Symmetry)**")
        st.write("""
        - 한 직선을 중심으로 양쪽이 같은 도형
        - 대칭축을 기준으로 접으면 완전히 겹침
        - 많은 도형과 문자가 선대칭 성질을 가짐
        """)
    
    st.divider()
    
    st.subheader("📊 예시로 배워보기")
    
    # 합동 예시
    st.write("**합동의 예시:**")
    fig_congruent = draw_congruent_shapes()
    st.pyplot(fig_congruent)
    st.info("💡 도형 A를 회전하면 도형 B와 완전히 일치합니다. 이것이 합동입니다!")
    
    # 선대칭 예시
    st.write("**선대칭도형의 예시:**")
    fig_symmetry = draw_line_symmetry()
    st.pyplot(fig_symmetry)
    st.info("💡 빨간 점선(대칭축)을 기준으로 양쪽이 정확히 같은 모양입니다.")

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
    st.write("**학습 시작**: 아래 도형을 보고 합동 개념을 떠올려보세요.")
    
    cong_fig = draw_congruent_shapes()
    cong_img = figure_to_image(cong_fig)
    st.image(cong_img, caption="합동 도형 예시", use_column_width=True)
    st.write("도형 A와 도형 B는 길이와 각이 같아서 합동입니다.")
    st.write("두 도형 사이의 변환을 생각해 보세요: 회전 또는 이동을 통해 서로 겹칠 수 있습니다.")

elif menu == "합동 탐구":
    st.header("🔍 합동 탐구")
    st.write("도형을 직접 회전하고 이동시켜 합동 여부를 탐구해 보세요.")

    col1, col2 = st.columns([2, 1])
    with col1:
        angle = st.slider("회전 각도(°)", 0, 360, 0, step=15)
        shift = st.slider("좌우 이동 거리", -3.0, 3.0, 0.5, step=0.5)
    with col2:
        st.write("**힌트**")
        st.write("- 도형 B를 회전하고 이동시키면 도형 A와 겹쳐질 수 있습니다.")
        st.write("- 합동은 도형의 크기와 모양이 같다는 의미입니다.")

    interactive_fig = create_interactive_congruent_image(angle, shift)
    st.image(figure_to_image(interactive_fig), caption=f"회전 {angle}° / 이동 {shift}", use_column_width=True)

    st.subheader("합동 퀴즈")
    quiz = st.radio(
        "다음 중 합동에 대한 올바른 설명은 무엇일까요?",
        (
            "도형 A와 B는 회전이나 이동으로 일치할 수 있으므로 합동이다.",
            "도형 A와 B는 위치만 다를 뿐 모두 같은 도형이다.",
            "도형 A와 B는 색깔이 다르기 때문에 합동이 아니다.",
            "도형 A와 B는 대칭축이 있어야만 합동이다."
        )
    )
    
    if quiz == "도형 A와 B는 회전이나 이동으로 일치할 수 있으므로 합동이다.":
        st.success("정답입니다! 합동은 도형의 크기와 모양이 같아서 회전 또는 이동으로 겹쳐질 수 있습니다.")
    else:
        st.error("오답입니다. 합동은 색깔과 위치와 상관없이 크기와 모양이 같아야 합니다.")

# 선대칭도형 학습 페이지
elif menu == "선대칭 탐구":
    # 실행할 페이지 스크립트가 workspace의 pages 폴더에 있습니다.
    try:
        runpy.run_path("pages/3_선대칭도형.py", run_name="__main__")
    except Exception as e:
        st.error(f"선대칭 탐구 페이지 로드 중 오류가 발생했습니다: {e}")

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
    try:
        runpy.run_path("pages/4_퀴즈.py", run_name="__main__")
    except Exception as e:
        st.error(f"연습 문제 페이지 로드 중 오류가 발생했습니다: {e}")
