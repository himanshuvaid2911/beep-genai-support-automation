
import pandas as pd
import ollama
import json
import time

# -----------------------------------
# 1. CONFIGURATION
# -----------------------------------

MODEL = "qwen2.5:3b"

INPUT_FILE = "data/support_messages_200.csv"
OUTPUT_FILE = "classified_messages_200.csv"

ALLOWED_INTENTS = [
    "payment_failed",
    "refund_request",
    "certificate_not_received",
    "login_issue",
    "course_access",
    "price_question",
    "job_guarantee_question",
    "stop_messages"
]

# -----------------------------------
# 2. FINAL CLASSIFICATION PROMPT
# -----------------------------------

PROMPT = """
You are a customer support intent classifier
for Pehla Kadam, an online learning platform.

Classify the customer's message into exactly ONE
of these eight intents:

1. payment_failed:
Payment explicitly failed, is pending, or a transaction
was unsuccessful, including cases where money was deducted.

2. refund_request:
Customer asks for a refund or wants their money back.

3. certificate_not_received:
Customer passed the final test but has not received
their certificate, or reports a certificate delivery issue.

4. login_issue:
Cannot log in, OTP problems, password reset issues,
or account login problems.

5. course_access:
Problems finding or accessing purchased courses,
locked modules, videos not loading, missing audio,
or course navigation.

6. price_question:
Questions about course prices, discounts, offers,
or payment options.

7. job_guarantee_question:
Questions about job, internship, or placement guarantees.

8. stop_messages:
Requests to stop messages, unsubscribe,
or remove their number.

IMPORTANT CLASSIFICATION RULES:

- Understand English, Hindi, and Hinglish.
- Select exactly one permitted intent.
- Focus on the customer's main issue.
- Questions about internships or placement guarantees
  belong to job_guarantee_question, not course_access.
- A refund request belongs to refund_request even if
  the customer explains that the course was not useful.
- A successful payment with inaccessible course content
  belongs to course_access.
- A payment explicitly failed or pending belongs
  to payment_failed.
- If money was deducted but payment status is unclear
  and course access is missing, use course_access
  as the provisional intent and set needs_review to true.
- Do not assume a payment failed just because access
  was not received.
- If the message is genuinely ambiguous, set
  needs_review to true.
- Do not invent additional intents.

OUTPUT FORMAT:

Return valid JSON only, with these three fields:

{
  "intent": "one permitted intent",
  "needs_review": false,
  "rationale": "short explanation"
}

needs_review must be a JSON boolean:
true or false.

Keep the rationale short and based only on the message.
"""

# -----------------------------------
# 3. CLASSIFICATION FUNCTION
# -----------------------------------

def classify_message(message):

    for attempt in range(2):

        try:
            response = ollama.chat(
                model=MODEL,
                messages=[
                    {
                        "role": "system",
                        "content": PROMPT
                    },
                    {
                        "role": "user",
                        "content": str(message)
                    }
                ],
                format="json",
                options={
    "temperature": 0,
    "num_predict": 100
}
            )

            raw_output = response["message"]["content"].strip()

            data = json.loads(raw_output)

            intent = data.get("intent")
            needs_review = data.get("needs_review")
            rationale = data.get("rationale", "")

            # Validate the predicted intent
            if intent not in ALLOWED_INTENTS:
                raise ValueError("Invalid intent returned")

            # Validate review flag
            if not isinstance(needs_review, bool):
                raise ValueError("Invalid needs_review value")

            return {
                "intent": intent,
                "needs_review": needs_review,
                "rationale": rationale,
                "raw_output": raw_output,
                "error": ""
            }

        except Exception as e:

            if attempt == 1:
                return {
                    "intent": "",
                    "needs_review": True,
                    "rationale": "Classification failed; manual review required.",
                    "raw_output": "",
                    "error": str(e)
                }

            time.sleep(1)


# -----------------------------------
# 4. LOAD DATASET AND EXISTING RESULTS
# -----------------------------------

import os

df = pd.read_csv(INPUT_FILE, dtype={"message_id": str})

print("Total messages:", len(df))

results_by_id = {}

# Load existing classifications if the output file exists
if os.path.exists(OUTPUT_FILE):

    existing_df = pd.read_csv(
        OUTPUT_FILE,
        dtype={"message_id": str}
    )

    for _, row in existing_df.iterrows():

        # Preserve only successfully classified records
        if (
            row["intent"] in ALLOWED_INTENTS
            and str(row.get("error", "")) in ["", "nan"]
        ):
            results_by_id[row["message_id"]] = row.to_dict()

    print("Already completed:", len(results_by_id))

else:
    print("No previous checkpoint found.")

# -----------------------------------
# 5. SAVE CHECKPOINT FUNCTION
# -----------------------------------

def save_results():

    ordered_results = []

    for _, row in df.iterrows():

        message_id = row["message_id"]

        if message_id in results_by_id:
            ordered_results.append(results_by_id[message_id])

    pd.DataFrame(ordered_results).to_csv(
        OUTPUT_FILE,
        index=False
    )

# -----------------------------------
# 6. CLASSIFY ONLY REMAINING MESSAGES
# -----------------------------------

newly_processed = 0

for index, row in df.iterrows():

    message_id = row["message_id"]
    message = row["message"]

    # Skip messages already classified successfully
    if message_id in results_by_id:
        continue

    print(
        f"Processing {len(results_by_id) + 1}/{len(df)}: {message_id}"
    )

    prediction = classify_message(message)

    results_by_id[message_id] = {
        "message_id": message_id,
        "message": message,
        "intent": prediction["intent"],
        "needs_review": prediction["needs_review"],
        "rationale": prediction["rationale"],
        "raw_output": prediction["raw_output"],
        "error": prediction["error"]
    }

    newly_processed += 1

    # Save after every newly processed message
save_results()

print("Checkpoint saved:", len(results_by_id))

# -----------------------------------
# 7. FINAL SAVE AND SUMMARY
# -----------------------------------

save_results()

results_df = pd.read_csv(
    OUTPUT_FILE,
    dtype={"message_id": str}
)

print("\n========== CLASSIFICATION SUMMARY ==========")

print("Total messages:", len(df))

print("Successfully classified:",
      results_df["intent"].isin(ALLOWED_INTENTS).sum())

print("Needs human review:",
      results_df["needs_review"].sum())

print("Classification errors:",
      (results_df["error"].fillna("") != "").sum())

print("\nIntent distribution:")

print(results_df["intent"].value_counts(dropna=False))

print("\nNew messages processed:", newly_processed)

print("Results saved to:", OUTPUT_FILE)
