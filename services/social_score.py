import pandas as pd


def calculate_social_score():

    try:

        df = pd.read_csv(
            "chat_logs/chat_log.csv"
        )

    except Exception:

        return {
            "score": 0,
            "question_ratio": 0,
            "avg_length": 0
        }

    total_messages = len(df)

    if total_messages == 0:

        return {
            "score": 0,
            "question_ratio": 0,
            "avg_length": 0
        }

    if "contains_question" not in df.columns:

        return {
            "score": 0,
            "question_ratio": 0,
            "avg_length": 0
        }

    question_ratio = (
        df["contains_question"].sum()
        / total_messages
    )

    avg_length = (
        df["message_length"].mean()
    )

    question_score = min(
        question_ratio * 100,
        50
    )

    length_score = min(
        avg_length * 3,
        50
    )

    total_score = round(
    question_score +
    length_score
)

    return {
        "score": total_score,
        "question_ratio": round(
            question_ratio * 100,
            1
        ),
        "avg_length": round(
            avg_length,
            1
        )
}