# ======================
# UI 디자인
# ======================

CUSTOM_CSS = """
<style>

/* 전체 배경 */
.stApp {
    background-color: #F0F9FF;
}

/* 제목 */
h1 {
    color: #0288D1;
}

/* 채팅 입력창 */
[data-testid="stChatInput"] {
    border: 2px solid #4FC3F7 !important;
    border-radius: 15px;
    background-color: white;
}

/* 입력창 선택 */
[data-testid="stChatInput"]:focus-within {
    border: 2px solid #0288D1 !important;
    box-shadow: 0 0 10px rgba(79,195,247,0.4);
}

/* 전송 버튼 */
[data-testid="stChatInput"] button {
    color: #0288D1 !important;
}

/* 사이드바 */
section[data-testid="stSidebar"] {
    background-color: #E3F2FD;

/* 사이드바 버튼 */
section[data-testid="stSidebar"] .stButton button {

    width: 100%;

    background: linear-gradient(
        135deg,
        #4FC3F7,
        #29B6F6
    );

    color: white;

    border: none;

    border-radius: 12px;

    padding: 12px;

    font-weight: bold;

    transition: all 0.3s ease;
}

/* 마우스 올렸을 때 */
section[data-testid="stSidebar"] .stButton button:hover {

    background: linear-gradient(
        135deg,
        #29B6F6,
        #0288D1
    );

    transform: translateY(-2px);

    box-shadow: 0 4px 10px rgba(
        2,
        136,
        209,
        0.3
    );
}

}

</style>
"""