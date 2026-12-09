
import ollama
import pandas as pd
import json

# Load original dataset
df = pd.read_csv("data/support_messages_200.csv")

# Four messages selected for edge-case testing
test_ids = ["M080", "M061", "M031", "M114"]

test_df = df[df["message_id"].isin(test_ids)].copy()

# V2 classification prompt
PROMPT = """
You are a customer support message classifier
for Pehla Kadam, an online learning platform.

Choose exactly ONE of these eight intents:

payment_failed:
Payment failed, money was deducted, transaction issues,
or payment is pending.

refund_request:
Customer asks for a refund or wants money back.

certificate_not_received:
Customer passed a test but has not received their
certificate, or reports a certificate delivery issue.

login_issue:
Cannot log in, OTP problems, password reset issues,
or account login problems.

course_access:
Problems accessing purchased courses, locked modules,
videos not loading, missing audio, or course navigation.

price_question:
Questions about course prices, discounts, offers,
or payment options.

job_guarantee_question:
Questions about job, internship or placement guarantees.

stop_messages:
Requests to stop, unsubscribe, remove their number,
or stop receiving messages.

Rules:
- Understand English, Hindi and Hinglish.
- Select exactly one permitted intent.
- If money was deducted and payment failed,
  prioritize payment_failed.
- If payment succeeded but course content is inaccessible,
  use course_access.
- Internship or placement guarantee questions
  belong to job_guarantee_question.
- Never invent additional categories.

Return JSON only:
{"intent": "selected_intent"}
"""

allowed_intents = [
    "payment_failed",
    "refund_request",
    "certificate_not_received",
    "login_issue",
    "course_access",
    "price_question",
    "job_guarantee_question",
    "stop_messages"
]

results = []

for _, row in test_df.iterrows():

    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[
            {"role": "system", "content": PROMPT},
            {"role": "user", "content": str(row["message"])}
        ],
        format="json",
        options={"temperature": 0}
    )

    raw = response["message"]["content"]

    try:
        prediction = json.loads(raw)["intent"].strip()

        if prediction not in allowed_intents:
            prediction = "INVALID_OUTPUT"

    except (json.JSONDecodeError, KeyError, TypeError):
        prediction = "INVALID_OUTPUT"

    results.append({
        "message_id": row["message_id"],
        "message": row["message"],
        "predicted_intent": prediction
    })

    print("\nMessage ID:", row["message_id"])
    print("Message:", row["message"])
    print("Prediction:", prediction)

# Save results
results_df = pd.DataFrame(results)
results_df.to_csv("edge_case_results.csv", index=False)

print("\nEdge-case testing complete!")
print("Results saved to edge_case_results.csv")
