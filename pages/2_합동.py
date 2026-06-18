import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(page_title="합동 학습", page_icon="📐")

st.title("📐 2. 합동 학습")
st.write("이 페이지는 합동 개념을 배우고, 도형 예시를 관찰하며 합동 여부를 확인하는 학습 단계입니다.")

st.header("학습 목표")
st.write("""
- 두 도형이 합동인지 확인할 수 있다.
- 합동 도형의 특징을 이미지로 이해한다.
- 회전이나 이동으로 같은 모양이 되는 과정을 본다.
""")


def figure_to_image(fig):
    fig.canvas.draw()
    buf = fig.canvas.buffer_rgba()
    image = np.frombuffer(buf, dtype="uint8")
    image = image.reshape(fig.canvas.get_width_height()[::-1] + (4,))
    image = image[:, :, :3]
    plt.close(fig)
    return image


def create_congruent_triangle_image():
    fig, ax = plt.subplots(figsize=(4, 3))
    triangle1 = plt.Polygon([[1, 1], [3, 1], [2, 3]], closed=True, fill=True, color="#5B8FF9", edgecolor="black")
    triangle2 = plt.Polygon([[5, 1], [7, 1], [6, 3]], closed=True, fill=True, color="#5AD8A6", edgecolor="black")
    ax.add_patch(triangle1)
    ax.add_patch(triangle2)
    ax.text(2, 1.4, "A", fontsize=14, ha="center", weight="bold")
    ax.text(6, 1.4, "B", fontsize=14, ha="center", weight="bold")
    ax.set_xlim(0, 8)
    ax.set_ylim(0, 4)
    ax.axis("off")
    fig.tight_layout()

    return figure_to_image(fig)


def create_congruent_move_image():
    fig, ax = plt.subplots(figsize=(4, 3))
    triangle = plt.Polygon([[1, 1], [3, 1], [2, 3]], closed=True, fill=True, color="#F6BD16", edgecolor="black")
    shifted_triangle = plt.Polygon([[4, 1], [6, 1], [5, 3]], closed=True, fill=True, color="#B07AFA", edgecolor="black")
    ax.add_patch(triangle)
    ax.add_patch(shifted_triangle)
    ax.arrow(3.2, 2, 0.9, 0, head_width=0.12, head_length=0.12, fc="black", ec="black")
    ax.text(2, 1.4, "A", fontsize=14, ha="center", weight="bold")
    ax.text(5, 1.4, "B", fontsize=14, ha="center", weight="bold")
    ax.set_xlim(0, 7)
    ax.set_ylim(0, 4)
    ax.axis("off")
    fig.tight_layout()

    return figure_to_image(fig)


st.subheader("합동 예시 도형 관찰")
col1, col2 = st.columns(2)

with col1:
    st.write("**도형 A와 도형 B는 크기와 모양이 같습니다.**")
    st.image(create_congruent_triangle_image(), caption="합동 삼각형 예시", use_column_width=True)

with col2:
    st.write("**도형 A를 이동하면 도형 B와 일치합니다.**")
    st.image(create_congruent_move_image(), caption="평행이동으로 합동 확인", use_column_width=True)

st.write("합동 도형은 대응하는 변의 길이와 각의 크기가 모두 같아서 서로 겹쳐질 수 있습니다.")

st.subheader("합동 탐구")
st.write("도형을 회전하거나 이동시켜서 합동을 직접 탐구해 보세요.")

col1, col2 = st.columns([2, 1])
with col1:
    angle = st.slider("회전 각도(°)", 0, 360, 0, step=15)
    shift = st.slider("좌우 이동 거리", -3.0, 3.0, 0.0, step=0.5)
with col2:
    st.write("**힌트**")
    st.write("- 도형 B를 회전하고 이동시키면 도형 A와 겹칠 수 있습니다.")
    st.write("- 합동은 도형의 크기와 모양이 같다는 뜻입니다.")


def create_interactive_congruent_image(angle, shift):
    fig, ax = plt.subplots(figsize=(4, 3))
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
    ax.axis("off")
    fig.tight_layout()
    return fig

interactive_fig = create_interactive_congruent_image(angle, shift)
st.image(figure_to_image(interactive_fig), caption=f"회전 {angle}° 및 이동 {shift} 단위", use_column_width=True)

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

if quiz:
    if quiz == "도형 A와 B는 회전이나 이동으로 일치할 수 있으므로 합동이다.":
        st.success("정답입니다! 합동은 회전 또는 이동으로 서로 겹칠 수 있는 도형을 말합니다.")
    else:
        st.error("오답입니다. 합동은 도형의 크기와 모양이 같아야 합니다.")
