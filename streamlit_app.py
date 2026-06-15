import streamlit as st

# 1. 데이터 정의
animals = ["강아지", "고양이", "토끼"]
feed = ["사료", "참치", "건초"]

# 2. 웹 페이지 타이틀
st.title("🐾 동물 먹이 배급 시스템")
st.markdown("---")

# 3. 입력: 드롭다운 메뉴로 동물 선택 받기
selected_animal = st.selectbox("먹이를 줄 동물을 선택하세요 👇", animals)

# 4. 출력: 버튼을 누르면 핵심 로직 실행 후 결과 표시
if st.button("먹이 배급하기"):
    # 선택된 동물의 인덱스(위치)를 찾아 매칭되는 먹이 가져오기
    idx = animals.index(selected_animal)
    
    # st.success()를 활용해 웹 화면에 초록색 성공 알림창으로 깔끔하게 출력
    st.success(f"✨ {selected_animal}에게 **{feed[idx]}** 배급 완료!")