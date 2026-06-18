import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(page_title="연습 문제", page_icon="✏️")

st.title("✏️ 4. 연습 문제 및 결과 확인")
st.write("연습 문제를 풀고 제출 버튼을 눌러 즉시 점수와 해설을 확인하세요.")

st.header("문제 1: 합동 판단")
q1 = st.radio(
	"다음 두 도형이 합동인지 고르세요:",
	("합동이다", "합동이 아니다")
)


def figure_to_image(fig):
	fig.canvas.draw()
	buf = fig.canvas.buffer_rgba()
	img = np.frombuffer(buf, dtype=np.uint8)
	img = img.reshape(fig.canvas.get_width_height()[::-1] + (4,))
	img = img[:, :, :3]
	plt.close(fig)
	return img


def create_q1_image():
	fig, ax = plt.subplots(figsize=(4, 3))
	# 도형 A (원본 삼각형)
	tri1 = plt.Polygon([[1, 1], [3, 1], [2, 3]], closed=True, fill=True, color="#5B8FF9", edgecolor="black")
	ax.add_patch(tri1)
	ax.text(2, 1.4, "A", ha='center')
	# 도형 B (회전된 삼각형, 합동인 예)
	tri2 = plt.Polygon([[5, 1.5], [6.5, 1], [6, 3]], closed=True, fill=True, color="#FF7A45", edgecolor="black")
	ax.add_patch(tri2)
	ax.text(6, 1.6, "B", ha='center')
	ax.set_xlim(0, 8)
	ax.set_ylim(0, 4)
	ax.axis('off')
	fig.tight_layout()
	return figure_to_image(fig)


st.image(create_q1_image(), caption="문제1 예시 도형 (A와 B)")

st.header("문제 2: 선대칭 축의 개수")
q2 = st.selectbox(
	"다음 도형의 대칭축 개수는?",
	("0", "1", "2", "4")
)


def create_q2_image():
	fig, ax = plt.subplots(figsize=(4, 3))
	# 이등변 삼각형 (대칭축 1개)
	tri = plt.Polygon([[4, 0.5], [2, 3], [6, 3]], closed=True, fill=True, color="#B07AFA", edgecolor="black")
	ax.add_patch(tri)
	# 대칭축 (점선)
	ax.axvline(x=4, color='red', linestyle='--')
	ax.text(4, 2.9, '대칭축', color='red', ha='center')
	ax.set_xlim(0, 8)
	ax.set_ylim(0, 4)
	ax.axis('off')
	fig.tight_layout()
	return figure_to_image(fig)


st.image(create_q2_image(), caption="문제2 예시 도형")

st.header("문제 3: 개념 선택형")
q3 = st.radio(
	"합동이 성립하려면 어떤 성질이 필요한가요?",
	("대응하는 변의 길이와 각이 모두 같다", "색깔이 같다", "위치가 같다")
)

if st.button("제출하고 결과 확인"):
	score = 0
	total = 3
	# 정답 체크 및 해설
	if q1 == "합동이다":
		score += 1
		st.success("문제1 정답: 합동입니다. 해설: 회전이나 이동으로 일치하면 합동입니다.")
	else:
		st.error("문제1 오답: 두 도형이 회전/이동으로 일치하면 합동입니다.")

	if q2 == "1":
		score += 1
		st.success("문제2 정답: 대칭축은 1개입니다. 해설: 도형을 접었을 때 한 번만 겹칩니다.")
	else:
		st.error("문제2 오답: 정답은 1개입니다. 대칭축을 찾아보세요.")

	if q3 == "대응하는 변의 길이와 각이 모두 같다":
		score += 1
		st.success("문제3 정답: 합동의 정의에 해당합니다.")
	else:
		st.error("문제3 오답: 색깔이나 위치와 무관합니다. 크기와 모양이 같아야 합니다.")

	st.markdown(f"**점수: {score} / {total}**")

	if score == total:
		st.balloons()
	else:
		st.info("틀린 문제의 해설을 다시 보고 개념을 정리해 보세요.")

