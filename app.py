import os
import json

from datetime import datetime
from services.social_score import (
    calculate_social_score
)

import pandas as pd
import streamlit as st
import google.generativeai as genai

from ui.styles import CUSTOM_CSS
from datetime import datetime
from dotenv import load_dotenv

from prompts.friend_prompt import SYSTEM_PROMPT

st.markdown(
    CUSTOM_CSS,
    unsafe_allow_html=True
)

# ======================
# Gemini 설정
# ======================

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-3.5-flash-lite"
)

# ======================
# Memory 설정
# ======================

MEMORY_FILE = "memory/user_memory.json"


def load_memory():

    if not os.path.exists(MEMORY_FILE):
        return {}

    with open(
        MEMORY_FILE,
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)


def save_memory(memory):

    os.makedirs(
        "memory",
        exist_ok=True
    )

    with open(
        MEMORY_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            memory,
            f,
            ensure_ascii=False,
            indent=4
        )

def extract_memory(user_input):

    prompt = f"""
사용자의 발화에서 개인정보를 추출해라.

반드시 JSON만 출력한다.

없는 정보는 null로 처리한다.

예시:

입력:
내 이름은 윤웅이고 컴퓨터공학과야.

출력:
{{
    "name": "윤웅",
    "major": "컴퓨터공학",
    "hobby": null,
    "mbti": null
}}

입력:
{user_input}
"""

    try:

        response = model.generate_content(
            prompt
        )

        return json.loads(
            response.text
        )

    except Exception:

        return {}

# ======================
# 로그 저장
# ======================

LOG_FILE = "chat_logs/chat_log.csv"


def save_chat_log(user_msg, ai_msg):

    os.makedirs(
        "chat_logs",
        exist_ok=True
    )

    row = {
        "timestamp": datetime.now(),
        "user_message": user_msg,
        "ai_message": ai_msg,
        "message_length": len(user_msg),
        "contains_question": "?" in user_msg
    }

    df = pd.DataFrame([row])

    if os.path.exists(LOG_FILE):

        df.to_csv(
            LOG_FILE,
            mode="a",
            header=False,
            index=False,
            encoding="utf-8-sig"
        )

    else:

        df.to_csv(
            LOG_FILE,
            index=False,
            encoding="utf-8-sig"
        )


# ======================
# Streamlit
# ======================

st.set_page_config(
    page_title="Campus Mate : Sori",
    page_icon="💬"
)

# ======================
# 타이틀
# ======================

st.title("☁️ Campus Mate : Sori")

st.write(
    "만나서 반가워요! 편하게 소리라고 불러줘요"
)

# ======================
# 사이드바
# ======================

memory = load_memory()
current_hour = datetime.now().hour
if current_hour < 6:

    status = "😴 취침 전"

elif current_hour < 12:

    status = "☀️ 등교 준비중"

elif current_hour < 18:

    status = "🎓 학교 생활중"

else:

    status = "🌙 하루 마무리중"

st.sidebar.markdown("### 소리")

analysis = calculate_social_score()

st.sidebar.write(
    f"현재 상태 : {status}"
)

st.sidebar.divider()

st.sidebar.header(
    "📊 사교성 점수"
)

st.sidebar.metric(
    "현재 점수",
    f"{analysis['score']}점"
)

st.sidebar.write(
    f"질문 비율 : {analysis['question_ratio']}%"
)

st.sidebar.write(
    f"평균 메시지 길이 : {analysis['avg_length']}자"
)

if analysis["score"] >= 80:

    st.sidebar.success(
        "대화를 적극적으로 잘 하고 있어!"
    )

elif analysis["score"] >= 60:

    st.sidebar.info(
        "좋은 편이지만 질문을 더 늘려보자!"
    )

else:

    st.sidebar.warning(
        "상대방에게 질문을 더 해보는 건 어때?"
    )


# 왠지 이거 하면 다 적어야 할 것같아서 뺐습니다...
# st.sidebar.header("📌 소리가 기억하는 정보")

# st.sidebar.write(
#    f"이름 : {memory.get('name','없음')}"
#    f"나이 : {memory.get('age','없음')}"
#)


if st.sidebar.button("☁️소리와 새 대화 시작하기"):

    st.session_state.messages = []

    st.rerun()

# ======================
# 세션
# ======================

if "messages" not in st.session_state:

    st.session_state.messages = []

# ======================
# 채팅 출력
# ======================

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):

        st.write(msg["content"])

# ======================
# 입력
# ======================

user_input = st.chat_input(
    "소리에게 이야기해보세요"
)

if user_input:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    # ------------------
    # 메모리 저장
    # ------------------

    memory = load_memory()

    extracted_info = extract_memory(
        user_input
    )

    for key, value in extracted_info.items():

        if value:

            memory[key] = value

    save_memory(memory)


    with st.chat_message("user"):
        st.write(user_input)

    # ------------------
    # 대화 이력 생성
    # ------------------

    conversation_history = ""

    for msg in st.session_state.messages:

        conversation_history += (
            f"{msg['role']}: {msg['content']}\n"
        )

#실시간 시간 반영(아침에 저녁먹었냐는 불상사 방지)
    current_hour = datetime.now().hour

    if 0 <= current_hour < 6:

        mood = """
        소리는 졸려한다.
        말이 조금 느리다.
        """

    elif 6 <= current_hour < 12:

        mood = """
        소리는 활발하다.
        아침 인사를 자주 한다.
        """

    elif 12 <= current_hour < 18:

        mood = """
        소리는 평소 상태다.
        """

    else:

        mood = """
        소리는 하루를 마무리하는 느낌이다.
        """


    # ------------------
    # Prompt 생성
    # ------------------

    prompt = f"""
    {SYSTEM_PROMPT}

    현재 상태:
    {mood}

    사용자 정보:
    {memory}

    이전 대화:
    {conversation_history}

    사용자:
    {user_input}
    """

    # ------------------
    # Gemini 응답
    # ------------------

    response = model.generate_content(
        prompt
    )

    ai_response = response.text

    # ------------------
    # 저장
    # ------------------

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": ai_response
        }
    )

    save_chat_log(
        user_input,
        ai_response
    )

    # ------------------
    # 출력
    # ------------------

    with st.chat_message("assistant"):

        st.write(ai_response)