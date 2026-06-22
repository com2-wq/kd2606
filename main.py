import streamlit as st
import pandas as pd

# 1. 웹앱 페이지 기본 설정 (가장 위에 위치해야 합니다)
st.set_page_config(
    page_title="🎓 한국 대학교 등록금 & 취업률 대시보드 📊",
    page_icon="🎓",
    layout="wide"
)

# 2. 대학교 데이터셋 생성 (교육부 공시 지표 기반 재구성 데이터)
@st.cache_data
def load_university_data():
    data = {
        '대학교': [
            '서울대학교', '연세대학교', '고려대학교', '성균관대학교', '한양대학교', 
            '서강대학교', '이화여자대학교', '중앙대학교', '경희대학교', '한국외국어대학교',
            '부산대학교', '경북대학교', '전남대학교', '충남대학교', '강원대학교',
            '카이스트(KAIST)', '포항공과대학교', '울산과학기술원(UNIST)'
        ],
        '지역': [
            '서울', '서울', '서울', '서울', '서울', 
            '서울', '서울', '서울', '서울', '서울',
            '부산', '대구', '광주', '대전', '강원',
            '대전', '경북', '울산'
        ],
        '설립유형': [
            '국립', '사립', '사립', '사립', '사립',
            '사립', '사립', '사립', '사립', '사립',
            '국립', '국립', '국립', '국립', '국립',
            '특별법인', '사립', '특별법인'
        ],
        '연간 등록금 (만원)': [
            601, 915, 826, 839, 856,
            860, 869, 797, 793, 713,
            446, 450, 416, 436, 411,
            680, 558, 620
        ],
        '취업률 (%)': [
            71.1, 71.4, 71.6, 76.0, 73.8,
            72.4, 63.5, 69.4, 68.1, 65.2,
            62.3, 61.0, 59.8, 61.2, 57.5,
            85.3, 82.1, 81.4
        ]
    }
    return pd.DataFrame(data)

df = load_university_data()

# 3. 메인 헤더 타이틀
st.markdown("<h1 style='text-align: center; color: #1E3A8A;'>🎓 한국 대학교 등록금 & 취업률 탐색기 📊</h1>", unsafe_allow_html=True)
st.markdown("<h4 style='text-align: center; color: #10B981;'>✨ 우리들의 미래를 위한 현명한 대학교 데이터 비교 대시보드 ✨</h4>", unsafe_allow_html=True)
st.write("---")

# 4. 사이드바 필터 설정 (화려하고 직관적인 조건 검색)
st.sidebar.header("🔍 스마트 필터링 박스")

# 지역 필터
all_regions = ['전체 🌍'] + list(df['지역'].unique())
selected_region = st.sidebar.selectbox("📍 지역별 선택", all_regions)

# 설립유형 필터
all_types = ['전체 🏛️'] + list(df['설립유형'].unique())
selected_type = st.sidebar.selectbox("🏫 설립 유형별 선택", all_types)

# 등록금 범위 슬라이더
min_tuition = int(df['연간 등록금 (만원)'].min())
max_tuition = int(df['연간 등록금 (만원)'].max())
tuition_range = st.sidebar.slider(
    "💰 연간 등록금 범위 설정 (만원)", 
    min_tuition, max_tuition, (min_tuition, max_tuition)
)

# 필터 데이터 적용
filtered_df = df.copy()
if selected_region != '전체 🌍':
    filtered_df = filtered_df[filtered_df['지역'] == selected_region]
if selected_type != '전체 🏛️':
    filtered_df = filtered_df[filtered_df['설립유형'] == selected_type]
filtered_df = filtered_df[
    (filtered_df['연간 등록금 (만원)'] >= tuition_range[0]) & 
    (filtered_df['연간 등록금 (만원)'] <= tuition_range[1])
]

# 5. 핵심 지표 요약 (Metrics)
st.markdown("### 📈 선택한 조건의 대학교 핵심 지표")
col1, col2, col3 = st.columns(3)

if not filtered_df.empty:
    avg_tuition = filtered_df['연간 등록금 (만원)'].mean()
    avg_employment = filtered_df['취업률 (%)'].mean()
    univ_count = len(filtered_df)
    
    col1.metric(label="🏫 분석된 대학교 수", value=f"{univ_count} 개")
    col2.metric(label="💵 평균 연간 등록금", value=f"{avg_tuition:.1f} 만원")
    col3.metric(label="💼 평균 졸업 취업률", value=f"{avg_employment:.1f} %")
else:
    st.error("⚠️ 앗! 필터 조건에 맞는 대학교가 없습니다. 범위를 다시 넓혀보세요!")

st.write("---")

# 6. 메인 탭 레이아웃 (시각화 / 데이터표 / 대학 비교)
if not filtered_df.empty:
    tab1, tab2, tab3 = st.tabs(["📊 차트 시각화 분석", "📋 데이터 전체보기", "🔍 대학교 1:1 매치 비교"])
    
    with tab1:
        st.markdown("### 📉 등록금 대비 취업률 분포도 (산점도)")
        st.caption("💡 상단 및 좌측에 위치할수록 가성비(낮은 등록금)와 효율(높은 취업률)이 좋은 대학교입니다!")
        
        # 산점도 차트
        st.scatter_chart(
            filtered_df,
            x='연간 등록금 (만원)',
            y='취업률 (%)',
            color='설립유형',
            size=None
        )
        
        st.write("---")
        chart_col1, chart_col2 = st.columns(2)
        
        with chart_col1:
            st.markdown("#### 💵 대학교별 연간 등록금 비교")
            st.bar_chart(filtered_df.set_index('대학교')
