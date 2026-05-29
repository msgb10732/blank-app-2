import streamlit as st

# 웹 앱의 제목 설정
st.title("과일 반복문 앱 🍎🍌🍊")
st.write("원본 파이썬 코드의 로직을 그대로 화면에 출력합니다.")

# 구분선
st.markdown("---")

# [원본 코드 유지]
fruits = ['사과', '바나나', '오렌지']

# 스트림릿 화면에 반복문 결과 출력
for i in fruits:
    # 기존 print() 대신 st.write()를 사용합니다.
    st.write(f"**{i}** 순서: 반복문입니다.")