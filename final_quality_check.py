
import pandas as pd

df = pd.read_csv("final_submission.csv")

required_columns = [
    "message_id",
    "intent",
    "draft_reply"
]

allowed_intents = {
    "payment_failed",
    "refund_request",
    "certificate_not_received",
    "login_issue",
    "course_access",
    "price_question",
    "job_guarantee_question",
    "stop_messages"
}

print("Rows:", len(df))
print("Columns correct:", list(df.columns) == required_columns)
print("Missing values:", df.isnull().sum().sum())
print("Duplicate message IDs:", df["message_id"].duplicated().sum())
print("All intents valid:", df["intent"].isin(allowed_intents).all())

df["word_count"] = df["draft_reply"].astype(str).str.split().str.len()

print("Replies exceeding 60 words:", (df["word_count"] >= 60).sum())
print("\nIntent coverage:")
print(df["intent"].value_counts())

print("\nFINAL QUALITY CHECK COMPLETE")
