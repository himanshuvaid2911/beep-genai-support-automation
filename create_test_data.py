
import pandas as pd

# Load original dataset
df = pd.read_csv("data/support_messages_200.csv")

# Manually reviewed reference labels
test_labels = {
    "M001": "price_question",
    "M024": "price_question",

    "M002": "job_guarantee_question",
    "M033": "job_guarantee_question",

    "M004": "stop_messages",
    "M058": "stop_messages",

    "M005": "certificate_not_received",
    "M049": "certificate_not_received",

    "M006": "login_issue",
    "M041": "login_issue",

    "M042": "course_access",
    "M144": "course_access",

    "M023": "refund_request",
    "M097": "refund_request",

    "M017": "payment_failed",
    "M018": "payment_failed"
}

# Select the messages
test_df = df[df["message_id"].isin(test_labels)].copy()

# Add expected labels
test_df["expected_intent"] = test_df["message_id"].map(test_labels)

# Keep only relevant columns
test_df = test_df[
    ["message_id", "message", "expected_intent"]
]

# Save evaluation dataset
test_df.to_csv("evaluation_sample.csv", index=False)

print("Evaluation dataset created!")
print("Total test messages:", len(test_df))
print(test_df.to_string(index=False))
