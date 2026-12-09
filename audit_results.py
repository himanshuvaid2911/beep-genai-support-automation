
import pandas as pd

df = pd.read_csv("classified_messages_200.csv")

# 1. Inspect messages flagged for human review
flagged = df[df["needs_review"] == True]

print("MESSAGES REQUIRING HUMAN REVIEW:")
print(
    flagged[
        ["message_id", "message", "intent", "rationale"]
    ].to_string(index=False)
)

# 2. Check whether all eight intents are present
print("\nUNIQUE INTENTS:")
print(sorted(df["intent"].dropna().unique()))

# 3. Check for missing classifications
print("\nMISSING INTENTS:", df["intent"].isna().sum())

# 4. Check for invalid categories
allowed = {
    "payment_failed",
    "refund_request",
    "certificate_not_received",
    "login_issue",
    "course_access",
    "price_question",
    "job_guarantee_question",
    "stop_messages"
}

invalid = df[~df["intent"].isin(allowed)]

print("INVALID CLASSIFICATIONS:", len(invalid))
