import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(page_title="선대칭 탐구", page_icon="🪞")

st.title("🪞 3. 선대칭 탐구")
st.write("대칭축을 움직이며 대응점과 거리, 수직 관계를 스스로 확인해 보세요.")

st.header("학습 목표")
st.write("""
- 대칭축의 위치를 바꿔 대응점의 좌표 변화를 관찰한다.
- 대칭축과 대응점 사이의 관계(수직, 거리)를 이해한다.
""")


def figure_to_image(fig):
    fig.canvas.draw()
    buf = fig.canvas.buffer_rgba()
    img = np.frombuffer(buf, dtype=np.uint8)
    img = img.reshape(fig.canvas.get_width_height()[::-1] + (4,))
    img = img[:, :, :3]
    plt.close(fig)
    return img


def reflect_points(points, axis_x):
    pts = np.array(points, dtype=float)
    reflected = pts.copy()
    reflected[:, 0] = 2 * axis_x - pts[:, 0]
    return reflected


st.subheader("대칭축 위치 조절")
axis_x = st.slider("대칭축 X 좌표", 0.0, 10.0, 5.0, step=0.1)
axis_x = float(st.number_input("정밀한 대칭축 X 좌표 입력", value=axis_x, format="%.2f"))

st.write(f"현재 대칭축 X = {axis_x:.2f}")

# 예시 점들과 도형
points = np.array([[2, 1.5], [3.5, 2.8], [4.5, 1.2], [3.0, 0.5]])
labels = [f"P{i+1}" for i in range(len(points))]

sel = st.selectbox("강조할 점 선택", options=list(range(len(points))), format_func=lambda i: labels[i])

reflected = reflect_points(points, axis_x)

def draw_symmetry(points, reflected, axis_x, highlight_idx=None):
    fig, ax = plt.subplots(figsize=(8, 4))
    # 원래 점과 연결된 다각형
    poly = plt.Polygon(points, closed=False, fill=None, edgecolor="#5B8FF9", linewidth=2)
    ax.add_patch(poly)
    ax.scatter(points[:, 0], points[:, 1], color="#5B8FF9", s=80)
    for i, p in enumerate(points):
        ax.text(p[0], p[1]+0.12, labels[i], ha='center')

    # 반사된 점과 다각형
    poly2 = plt.Polygon(reflected, closed=False, fill=None, edgecolor="#FF7A45", linewidth=2, linestyle='--')
    ax.add_patch(poly2)
    ax.scatter(reflected[:, 0], reflected[:, 1], color="#FF7A45", s=80)
    for i, p in enumerate(reflected):
        ax.text(p[0], p[1]-0.18, labels[i]+"'", ha='center')

    # 대칭축
    ax.axvline(x=axis_x, color='red', linestyle='--', linewidth=2)
    ax.text(axis_x, ax.get_ylim()[1]-0.2, '대칭축', color='red', ha='center')

    # 강조: 선택한 점과 그 대응점, 수선과 거리
    if highlight_idx is not None:
        p = points[highlight_idx]
        q = reflected[highlight_idx]
        # 직선(수직)을 그림 (원래 점과 대응점 연결선)
        ax.plot([p[0], q[0]], [p[1], q[1]], color='green', linewidth=2)
        # 대칭축과 점 사이 수직선 표시
        ax.plot([p[0], axis_x], [p[1], p[1]], color='gray', linestyle=':', linewidth=1)
        ax.plot([q[0], axis_x], [q[1], q[1]], color='gray', linestyle=':', linewidth=1)
        # 거리 표시
        dist_to_axis = abs(p[0] - axis_x)
        ax.text((p[0]+axis_x)/2, p[1]+0.2, f"d={dist_to_axis:.2f}", color='black', ha='center')
        ax.text((q[0]+axis_x)/2, q[1]-0.3, f"d'={dist_to_axis:.2f}", color='black', ha='center')

    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4)
    ax.set_aspect('equal')
    ax.axis('off')
    fig.tight_layout()
    return fig


fig = draw_symmetry(points, reflected, axis_x, highlight_idx=sel)
st.image(figure_to_image(fig), use_column_width=True)

st.subheader("관찰 포인트")
st.write("- 선택한 점과 그 대응점은 대칭축을 기준으로 같은 수평 거리를 가집니다.")
st.write("- 대응점과 원래 점을 연결하는 선분은 대칭축에 수직이며, 두 점의 X좌표는 대칭축을 기준으로 대칭입니다.")
