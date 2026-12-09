
import pandas as pd

df = pd.read_csv("classified_messages_200.csv")

# Exclude messages flagged for human review
df = df[df["needs_review"] == False].copy()

# Select one message from each intent
sample = (
    df.groupby("intent", group_keys=False)
      .sample(n=1, random_state=42)
)

# Select two additional messages:
# one payment_failed and one refund_request
selected_ids = set(sample["message_id"])

extras = []

for intent in ["payment_failed", "refund_request"]:

    candidates = df[
        (df["intent"] == intent) &
        (~df["message_id"].isin(selected_ids))
    ]

    extra = candidates.sample(n=1, random_state=42)

    extras.append(extra)

# Combine all 10 messages
final_sample = pd.concat([sample] + extras)

final_sample = final_sample[
    ["message_id", "message", "intent", "needs_review"]
]

final_sample.to_csv("reply_sample_10.csv", index=False)

print("Selected messages:", len(final_sample))
print("\nSelected messages for reply drafting:")
print(final_sample.to_string(index=False))

print("\nSaved to reply_sample_10.csv")
