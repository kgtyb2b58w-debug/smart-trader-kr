
import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go

st.set_page_config(
    page_title="SMART TRADER KR",
    page_icon="📈",
    layout="wide"
)

st.title("📈 SMART TRADER KR")
st.caption("국내 주식 종합매매 시스템")

if "cash" not in st.session_state:
    st.session_state.cash = 10000000
if "holdings" not in st.session_state:
    st.session_state.holdings = {}

st.sidebar.header("메뉴")
menu = st.sidebar.radio(
    "기능 선택",
    ["종합 현황", "종목 분석", "모의 매매", "보유 종목"]
)

if menu == "종합 현황":
    st.subheader("계좌 종합 현황")
    c1, c2, c3 = st.columns(3)
    c1.metric("모의 예수금", f"{st.session_state.cash:,.0f}원")
    c2.metric("보유 종목", f"{len(st.session_state.holdings)}개")
    c3.metric("거래 방식", "모의 투자")

    st.info("현재는 모의 투자 환경입니다. 실제 증권계좌와 연결되지 않았습니다.")
    st.subheader("관심 종목")
    st.dataframe(pd.DataFrame({
        "종목": ["삼성전자", "SK하이닉스", "브이엠", "화이자"],
        "시장": ["KOSPI", "KOSPI", "KOSDAQ", "NYSE"],
        "상태": ["관찰", "관찰", "관찰", "관찰"]
    }), use_container_width=True)

elif menu == "종목 분석":
    st.subheader("종목 분석")
    symbol = st.text_input("종목코드 또는 종목명", "005930")
    st.write("입력 종목:", symbol)
    st.info("실시간 시세 및 차트 API 연결은 다음 단계에서 진행합니다.")

    dates = pd.date_range(end=pd.Timestamp.today(), periods=60)
    prices = 70000 + np.cumsum(np.random.randn(60) * 500)
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=dates, y=prices, mode="lines", name="예시 주가"
    ))
    fig.update_layout(title="예시 주가 차트", xaxis_title="날짜",
                      yaxis_title="가격(원)")
    st.plotly_chart(fig, use_container_width=True)

elif menu == "모의 매매":
    st.subheader("모의 매수 / 매도")
    name = st.text_input("종목명", "삼성전자")
    price = st.number_input("현재가(원)", min_value=1, value=100000)
    quantity = st.number_input("수량", min_value=1, value=1)

    total = price * quantity
    st.write(f"주문 금액: {total:,.0f}원")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("모의 매수", use_container_width=True):
            if total <= st.session_state.cash:
                st.session_state.cash -= total
                st.session_state.holdings[name] = (
                    st.session_state.holdings.get(name, 0) + quantity
                )
                st.success("모의 매수 완료")
            else:
                st.error("예수금이 부족합니다.")

    with col2:
        if st.button("모의 매도", use_container_width=True):
            held = st.session_state.holdings.get(name, 0)
            if held >= quantity:
                st.session_state.holdings[name] -= quantity
                st.session_state.cash += total
                st.success("모의 매도 완료")
            else:
                st.error("보유 수량이 부족합니다.")

elif menu == "보유 종목":
    st.subheader("보유 종목 현황")
    if st.session_state.holdings:
        data = [
            {"종목": k, "수량": v}
            for k, v in st.session_state.holdings.items() if v > 0
        ]
        st.dataframe(pd.DataFrame(data), use_container_width=True)
    else:
        st.info("현재 보유 종목이 없습니다.")
