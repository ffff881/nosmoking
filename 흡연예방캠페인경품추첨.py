import streamlit as st
import random

# 페이지 설정
st.set_page_config(page_title="🎉 행운의 추첨기", page_icon="🎁")

st.title("🎁 행운의 당첨자 추첨 프로그램")
st.write("참여자 명단을 입력하고 당첨 인원을 설정한 뒤, '추첨하기' 버튼을 눌러보세요!")

# 1. 사이드바 - 설정 영역
with st.sidebar:
    st.header("⚙️ 설정")
    # 당첨 인원 설정
    num_winners = st.number_input("당첨 인원을 선택하세요", min_value=1, value=1, step=1)

# 2. 메인 화면 - 명단 입력 영역
st.subheader("📝 참여자 명단 입력")
names_input = st.text_area("참여자 이름을 한 줄에 한 명씩 입력해주세요.", placeholder="홍길동\n김철수\n이영희...", height=300)

# 추첨 로직
if st.button("🎊 추첨하기"):
    # 입력된 텍스트를 줄바꿈 기준으로 나누고 공백 제거
    names_list = [name.strip() for name in names_input.split('\n') if name.strip()]
    
    if not names_list:
        st.error("참여자 명단을 먼저 입력해주세요!")
    elif len(names_list) < num_winners:
        st.warning(f"참여자 수({len(names_list)}명)가 당첨 인원({num_winners}명)보다 적습니다. 인원을 조정해주세요.")
    else:
        # 무작위 추첨
        winners = random.sample(names_list, num_winners)
        
        # 결과 발표 효과
        st.balloons()
        st.success(f"🎉 축하합니다! 총 {num_winners}명이 당첨되었습니다.")
        
        # 결과 화면 구성
        st.markdown("---")
        cols = st.columns(3) # 결과를 여러 열로 깔끔하게 배치
        for i, winner in enumerate(winners):
            with cols[i % 3]:
                st.markdown(f"### 🏆 {winner}")
        st.markdown("---")
        
        # 텍스트로도 복사 가능하게 제공
        st.info(f"결과 명단: {', '.join(winners)}")

# 하단 정보
st.caption("제작: Streamlit을 활용한 간단 추첨기")
