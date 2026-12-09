
import pandas as pd
import ollama
import json
import time

# 1. Load evaluation dataset
df = pd.read_csv("evaluation_sample.csv")

# 2. Define allowed intents
INTENTS = [
    "payment_failed",
    "refund_request",
    "certificate_not_received",
    "login_issue",
    "course_access",
    "price_question",
    "job_guarantee_question",
    "stop_messages"
]

MODEL = "qwen2.5:3b"

# 3. Prompt V1: Basic classification
PROMPT_V1 = """
You are a customer support message classifier.

Classify the customer message into exactly one of these intents:
payment_failed, refund_request, certificate_not_received,
login_issue, course_access, price_question,
job_guarantee_question, stop_messages.

Return valid JSON in this format:
{"intent": "selected_intent"}

Do not create any new intent.
"""

# 4. Prompt V2: Context-aware classification
PROMPT_V2 = """
You are a customer support message classifier
for Pehla Kadam, an online learning platform.

Classify the message into exactly ONE of these intents:

1. payment_failed:
Payment failed, money deducted, transaction issues,
or payment is pending.

2. refund_request:
Customer asks for a refund or wants money back.

3. certificate_not_received:
Customer passed a test but has not received
their certificate, or reports a certificate delivery issue.

4. login_issue:
Cannot log in, OTP problems, password reset issues,
or account login problems.

5. course_access:
Problems accessing purchased courses, locked modules,
videos not loading, missing audio, or course navigation.

6. price_question:
Questions about course prices, discounts,
offers, or payment options.

7. job_guarantee_question:
Questions about job guarantees, placement guarantees,
or guaranteed internships.

8. stop_messages:
Requests to stop, unsubscribe, remove their number,
or stop receiving messages.

Classification rules:
- Select exactly one permitted intent.
- Understand English, Hindi, and Hinglish.
- Focus on the customer's main problem.
- If money was deducted and payment failed,
  prioritize payment_failed even if course access
  is also mentioned.
- If payment succeeded but course content is
  inaccessible, classify as course_access.
- Do not confuse login problems with course access.
- Never invent additional categories.

Return valid JSON in this format:
{"intent": "selected_intent"}
"""


# 5. Function to classify a message using Ollama
def classify_message(message, prompt):

    response = ollama.chat(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": prompt
            },
            {
                "role": "user",
                "content": str(message)
            }
        ],
        format="json",
        options={"temperature": 0}
    )

    raw_output = response["message"]["content"].strip()

    try:
        data = json.loads(raw_output)
        intent = data["intent"].strip()

        if intent not in INTENTS:
            return "INVALID_OUTPUT", raw_output

        return intent, raw_output

    except (json.JSONDecodeError, KeyError, TypeError):
        return "INVALID_OUTPUT", raw_output


# 6. Run both prompts on the same messages
results = []

for _, row in df.iterrows():

    message_id = row["message_id"]
    message = row["message"]
    expected = row["expected_intent"]

    print(f"\nTesting {message_id}...")

    try:
        v1_prediction, v1_raw = classify_message(
            message, PROMPT_V1
        )
    except Exception as e:
        v1_prediction = "ERROR"
        v1_raw = str(e)

    try:
        v2_prediction, v2_raw = classify_message(
            message, PROMPT_V2
        )
    except Exception as e:
        v2_prediction = "ERROR"
        v2_raw = str(e)

    print("V1:", v1_prediction)
    print("V2:", v2_prediction)

    results.append({
        "message_id": message_id,
        "message": message,
        "expected_intent": expected,
        "v1_prediction": v1_prediction,
        "v2_prediction": v2_prediction,
        "v1_raw_output": v1_raw,
        "v2_raw_output": v2_raw,
        "v1_correct": v1_prediction == expected,
        "v2_correct": v2_prediction == expected
    })

    # Small pause between messages
    time.sleep(0.5)


# 7. Save experiment results
results_df = pd.DataFrame(results)

results_df.to_csv(
    "prompt_comparison_results.csv",
    index=False
)


# 8. Calculate accuracy
v1_accuracy = results_df["v1_correct"].mean() * 100
v2_accuracy = results_df["v2_correct"].mean() * 100

print("\n========== EXPERIMENT RESULTS ==========")

print(f"Total messages tested: {len(results_df)}")
print(f"V1 accuracy: {v1_accuracy:.2f}%")
print(f"V2 accuracy: {v2_accuracy:.2f}%")

print("\nV1 incorrect predictions:")
print(
    results_df[~results_df["v1_correct"]][
        ["message_id", "expected_intent", "v1_prediction"]
    ].to_string(index=False)
)

print("\nV2 incorrect predictions:")
print(
    results_df[~results_df["v2_correct"]][
        ["message_id", "expected_intent", "v2_prediction"]
    ].to_string(index=False)
)

print("\nResults saved to prompt_comparison_results.csv")
