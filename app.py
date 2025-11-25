import streamlit as st
import time

# 1. 기본 설정 (페이지 설정은 가장 먼저 와야 합니다)
st.set_page_config(
    page_title="디알테크 - 최고의 알루미늄 솔루션",
    page_icon="🏭",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. 디자인 컨셉 및 CSS 스타일링
# 메탈릭 실버(#E8E8E8, #F0F2F6)와 딥 블루(#003366, #0F4C81) 테마 적용
st.markdown("""
    <style>
    /* 전체 폰트 및 배경 설정 */
    @import url('https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Noto Sans KR', sans-serif;
        color: #333333; /* 기본 텍스트 색상 */
    }

    /* Streamlit 메인 콘텐츠 영역 배경색 */
    .stApp {
        background-color: #F8F9FA; /* 밝은 실버 배경 */
    }

    /* 헤더 스타일 (세련된 딥 블루) */
    .main-header {
        font-size: 2.8rem; /* 약간 더 크게 */
        font-weight: 700;
        color: #0F4C81; /* 더 세련된 딥 블루 */
        margin-bottom: 1.5rem; /* 여백 증가 */
        text-align: center; /* 중앙 정렬 */
        padding-top: 1rem;
        padding-bottom: 0.5rem;
        border-bottom: 3px solid #0F4C81; /* 강조된 밑줄 */
    }

    /* 서브 헤더 스타일 */
    .sub-header {
        font-size: 1.8rem; /* 약간 더 크게 */
        font-weight: 600;
        color: #003366; /* 기본 딥 블루 */
        border-bottom: 2px solid #E8E8E8;
        padding-bottom: 10px;
        margin-top: 25px; /* 여백 증가 */
        margin-bottom: 15px; /* 여백 증가 */
    }

    /* 사이드바 스타일 커스텀 */
    section[data-testid="stSidebar"] {
        background-color: #E8E8E8; /* 밝은 실버 */
        padding-top: 2rem;
        box-shadow: 2px 0px 5px rgba(0,0,0,0.1); /* 그림자 추가 */
    }

    /* 라디오 버튼 (사이드바 메뉴) 활성화 색상 */
    .stRadio > label > div[data-testid="stCheckableElement-header"] {
        color: #003366;
        font-weight: bold;
    }
    .stRadio > label:has(div[data-testid="stCheckableElement-header"]):active {
        background-color: #0F4C81 !important;
        color: white !important;
        border-radius: 5px;
    }

    /* 버튼 스타일 (세련된 딥 블루 배경, 흰색 글씨) */
    div.stButton > button {
        background-color: #0F4C81; /* 딥 블루 */
        color: white;
        border: none;
        padding: 12px 25px; /* 패딩 증가 */
        border-radius: 8px; /* 둥근 모서리 */
        font-size: 1.1rem; /* 폰트 크기 증가 */
        transition: all 0.3s ease-in-out; /* 부드러운 전환 효과 */
        box-shadow: 0px 4px 8px rgba(0,0,0,0.15); /* 그림자 추가 */
    }
    div.stButton > button:hover {
        background-color: #003366; /* 호버 시 더 진한 블루 */
        color: #FFFFFF; /* 호버 시 흰색 글씨 */
        transform: translateY(-2px); /* 약간 위로 이동 */
        box-shadow: 0px 6px 12px rgba(0,0,0,0.2); /* 그림자 강조 */
    }

    /* 링크 버튼 스타일 */
    a.st-emotion-cache-1f06xja { /* Streamlit Link Button 클래스 */
        background-color: #F0F2F6;
        color: #003366;
        border: 1px solid #003366;
        padding: 10px 20px;
        border-radius: 5px;
        text-decoration: none;
        transition: all 0.3s ease-in-out;
        display: inline-block;
        margin-right: 10px;
        margin-bottom: 10px;
    }
    a.st-emotion-cache-1f06xja:hover {
        background-color: #003366;
        color: white;
        border-color: white;
    }

    /* Streamlit 기본 메뉴 및 푸터 숨기기 (기업용 느낌) */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* 탭 스타일 */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px; /* 탭 간 간격 증가 */
        margin-bottom: 1rem;
    }
    .stTabs [data-baseweb="tab"] {
        height: 55px; /* 높이 증가 */
        white-space: pre-wrap;
        background-color: #F0F2F6; /* 밝은 배경 */
        border-radius: 8px 8px 0px 0px; /* 둥근 상단 모서리 */
        color: #555; /* 부드러운 글씨색 */
        font-weight: bold;
        font-size: 1.05rem;
        padding: 0 20px;
        display: flex;
        align-items: center;
        justify-content: center;
        transition: all 0.3s ease-in-out;
        box-shadow: 0px 2px 4px rgba(0,0,0,0.05); /* 은은한 그림자 */
    }
    .stTabs [aria-selected="true"] {
        background-color: #0F4C81; /* 선택된 탭 딥 블루 */
        color: white;
        border-bottom: 3px solid #003366; /* 하단 강조선 */
        transform: translateY(-2px); /* 약간 위로 */
        box-shadow: 0px 4px 8px rgba(0,0,0,0.1); /* 그림자 강조 */
    }
    .stTabs [data-baseweb="tab"]:hover:not([aria-selected="true"]) {
        background-color: #E0E0E0; /* 호버 시 밝은 회색 */
        color: #003366;
        cursor: pointer;
    }

    /* 이미지 스타일 */
    .stImage > img {
        border-radius: 10px;
        box-shadow: 0px 5px 15px rgba(0,0,0,0.1);
    }
    
    /* 컬럼 박스 스타일 (핵심 가치) */
    .st-emotion-cache-nahz7x { /* st.columns 내부 요소의 고유 클래스 */
        background-color: #FFFFFF; /* 흰색 배경 */
        border-radius: 12px; /* 둥근 모서리 */
        padding: 25px; /* 패딩 증가 */
        box-shadow: 0px 8px 20px rgba(0,0,0,0.08); /* 부드러운 그림자 */
        transition: transform 0.3s ease-in-out;
    }
    .st-emotion-cache-nahz7x:hover {
        transform: translateY(-5px); /* 호버 시 약간 위로 이동 */
        box-shadow: 0px 12px 25px rgba(0,0,0,0.12); /* 그림자 강조 */
    }

    /* 정보 박스 (st.info) */
    .stAlert {
        border-radius: 10px;
        border: 1px solid #0F4C81;
        background-color: #E8F0F7; /* 밝은 블루 배경 */
        color: #003366;
    }
    </style>
    """, unsafe_allow_html=True)

# 사이드바 네비게이션
from streamlit_option_menu import option_menu

with st.sidebar:
    st.image("https://placehold.co/200x80/003366/ffffff?text=DR+Tech", use_container_width=True)
    st.markdown("---")
    
    # 모던한 옵션 메뉴 적용
    menu = option_menu(
        menu_title=None,  # 메뉴 제목 숨김
        options=["홈", "회사소개", "제품소개", "오시는 길"],
        icons=["house-fill", "building-fill", "box-seam-fill", "telephone-fill"], # Bootstrap 아이콘 사용
        menu_icon="cast", 
        default_index=0,
        styles={
            "container": {"padding": "0!important", "background-color": "#fafafa"},
            "icon": {"color": "#003366", "font-size": "18px"}, 
            "nav-link": {
                "font-size": "16px", 
                "text-align": "left", 
                "margin": "5px", 
                "--hover-color": "#e8e8e8",
                "color": "#333333"
            },
            "nav-link-selected": {
                "background-color": "#0F4C81", 
                "color": "white",
                "font-weight": "bold",
            },
        }
    )
    
    st.markdown("---")
    st.info(
        "📞 **문의 전화**\n\n"
        "031-355-2017"
    )

# ==========================================
# 1. 홈 (Home)
# ==========================================
if menu == "홈":
    st.markdown('<div class="main-header">알루미늄 가공의 혁신, 디알테크</div>', unsafe_allow_html=True)
    
    # 메인 히어로 이미지
    st.image("https://placehold.co/1200x400/E8E8E8/003366?text=Innovative+Aluminum+Solutions", use_container_width=True)
    
    st.markdown("""
    <div style='text-align: center; padding: 30px; font-size: 1.2rem; color: #444;'>
        <b>디알테크</b>에 오신 것을 환영합니다.<br>
        우리는 최첨단 기술과 장인정신으로 고객에게 최고의 알루미늄 제품을 제공합니다.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # 핵심 가치 3가지
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="st-emotion-cache-nahz7x">
            <h1 style="font-size: 60px; text-align: center;">💎</h1>
            <h3 style="color: #003366; text-align: center;">최고의 품질</h3>
            <p style="text-align: center;">엄격한 품질 관리 시스템을 통해<br>무결점 제품을 생산합니다.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="st-emotion-cache-nahz7x">
            <h1 style="font-size: 60px; text-align: center;">🚚</h1>
            <h3 style="color: #003366; text-align: center;">신속한 납기</h3>
            <p style="text-align: center;">체계적인 공정 관리로<br>고객과의 약속을 철저히 지킵니다.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="st-emotion-cache-nahz7x">
            <h1 style="font-size: 60px; text-align: center;">📐</h1>
            <h3 style="color: #003366; text-align: center;">정밀한 가공</h3>
            <p style="text-align: center;">마이크로 단위의 오차도 허용하지 않는<br>초정밀 가공 기술을 보유하고 있습니다.</p>
        </div>
        """, unsafe_allow_html=True)


# ==========================================
# 2. 회사소개 (About Us)
# ==========================================
elif menu == "회사소개":
    st.markdown('<div class="main-header">회사소개</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.image("https://placehold.co/400x500/cccccc/333333?text=CEO+Image", caption="대표이사", use_container_width=True)
    
    with col2:
        st.markdown('<div class="sub-header">인사말</div>', unsafe_allow_html=True)
        st.write("""
        안녕하십니까? 디알테크 홈페이지를 방문해 주셔서 감사합니다.
        
        저희 디알테크는 창립 이래 **'알루미늄 가공의 새로운 기준'**이라는 슬로건 아래 
        지속적인 기술 개발과 설비 투자를 아끼지 않았습니다.
        
        급변하는 산업 환경 속에서도 고객 여러분의 신뢰 덕분에 성장할 수 있었습니다.
        앞으로도 끊임없는 혁신을 통해 고객 여러분께 최고의 가치를 전달하는 파트너가 되겠습니다.
        
        감사합니다.
        """)
        
        st.markdown('<div class="sub-header">기업 개요</div>', unsafe_allow_html=True)
        
        overview_data = {
            "항목": ["기업명", "대표자", "설립일", "주요사업", "소재지"],
            "내용": [
                "디알테크 (DR Tech)", 
                "홍길동", 
                "2010년 5월 1일", 
                "알루미늄 압출, 가공, 표면처리", 
                "경기도 화성시 마도면 석교남길 29"
            ]
        }
        st.dataframe(
            overview_data, 
            hide_index=True, 
            use_container_width=True,
            column_config={
                "항목": st.column_config.TextColumn(width="small"),
                "내용": st.column_config.TextColumn(width="large"),
            }
        )

# ==========================================
# 3. 제품소개 (Products)
# ==========================================
elif menu == "제품소개":
    st.markdown('<div class="main-header">제품 소개</div>', unsafe_allow_html=True)
    
    tab1, tab2, tab3 = st.tabs(["🏭 산업용 알루미늄", "🏗️ 건축용 자재", "🔧 주문 제작"])
    
    with tab1:
        st.markdown('<div class="sub-header">산업용 알루미늄 프로파일</div>', unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        with c1:
            st.image("https://placehold.co/600x400/E0E0E0/003366?text=Industrial+Profile", use_container_width=True)
        with c2:
            st.write("### 고강도 프레임 및 구조물")
            st.write("""
            - 반도체 장비 프레임
            - 컨베이어 시스템 레일
            - 자동화 설비 구조물
            
            경량화와 내구성을 동시에 만족하는 고품질 합금을 사용합니다.
            """)

    with tab2:
        st.markdown('<div class="sub-header">건축용 내외장재</div>', unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        with c1:
            st.image("https://placehold.co/600x400/E0E0E0/003366?text=Architecture", use_container_width=True)
        with c2:
            st.write("### 커튼월 및 창호 시스템")
            st.write("""
            - 시스템 창호
            - 알루미늄 루버 (Louver)
            - 건물 외벽 패널
            
            미려한 외관과 우수한 단열 성능을 자랑하는 건축 자재입니다.
            """)

    with tab3:
        st.markdown('<div class="sub-header">고객 맞춤형 주문 제작 (Customizing)</div>', unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        with c1:
            st.image("https://placehold.co/600x400/E0E0E0/003366?text=Custom+Parts", use_container_width=True)
        with c2:
            st.write("### 정밀 가공 부품")
            st.write("""
            - CNC 정밀 가공
            - 다이캐스팅 및 후처리
            - 고객 도면 기반 맞춤 생산
            
            고객의 요구사항에 100% 부합하는 정밀 부품을 생산합니다.
            """)

# ==========================================
# 4. 오시는 길 (Contact)
# ==========================================
elif menu == "오시는 길":
    st.markdown('<div class="main-header">오시는 길 & 문의하기</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="sub-header">Contact Info</div>', unsafe_allow_html=True)
        st.markdown("""
        **📍 주소**  
        경기도 화성시 마도면 석교남길 29
        
        **📞 전화번호**  
        031-355-2017
        
        **📠 팩스**  
        031-355-2018
        
        **📧 이메일**  
        info@drtech_aluminum.com
        """)
        
        st.markdown("---")
        # 지도 링크 버튼
        st.link_button("🗺️ 네이버 지도로 보기", "https://map.naver.com/p/search/경기 화성시 마도면 석교남길 29")
        st.link_button("🗺️ 구글 지도로 보기", "https://www.google.com/maps/search/?api=1&query=경기 화성시 마도면 석교남길 29")

    with col2:
        st.markdown('<div class="sub-header">온라인 문의</div>', unsafe_allow_html=True)
        with st.form("contact_form"):
            name = st.text_input("담당자 성함")
            phone = st.text_input("연락처")
            email = st.text_input("이메일")
            message = st.text_area("문의 내용", height=150)
            
            submitted = st.form_submit_button("전송하기")
            
            if submitted:
                if name and phone and message:
                    # 실제 백엔드 전송 로직이 들어갈 자리
                    with st.spinner('전송 중입니다...'):
                        time.sleep(1) # 전송 흉내
                    st.success(f"감사합니다, {name}님! 문의가 성공적으로 접수되었습니다. 빠른 시일 내에 연락드리겠습니다.")
                else:
                    st.error("성함, 연락처, 내용을 모두 입력해 주세요.")
