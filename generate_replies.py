
import pandas as pd

# Load the selected 10 messages
df = pd.read_csv("reply_sample_10.csv")

# Draft replies
replies = {
    "M084": "Sorry for the inconvenience. Please share your registered email ID and a screenshot of the certificate download issue so our support team can check it.",

    "M042": "Sorry for the inconvenience. Please share the course name and a screenshot of the video loading issue so we can help you.",

    "M168": "Bhai, hum job ya internship guarantee nahi karte. Course mein aapko practical skills, learning practice aur certificate milta hai, jo aapki career preparation mein help kar sakte hain.",

    "M014": "OTP nahi aa raha hai toh please apna registered mobile number share karein. Hum login issue check karne mein help karenge.",

    "M017": "Sorry for the inconvenience. If your payment failed but money was deducted, the amount is automatically reversed within 5–7 working days. Please share your UPI transaction ID for verification.",

    "M135": "Our regular courses cost Rs 249 each, while Data Analytics Pro costs Rs 1,499. There are currently no discount codes or EMI options. Please confirm which course you're referring to.",

    "M060": "A full refund is available within 7 days of purchase if less than 30% of the course has been watched. Please confirm your purchase date and course completion percentage so we can check your eligibility.",

    "M110": "You have been unsubscribed and will no longer receive our messages.",

    "M010": "Sir, please share your UPI transaction ID so we can verify the payment status and help restore your course access. We don't want to assume the payment failed before checking it.",

    "M097": "Since you purchased yesterday, you may be eligible for a full refund if less than 30% of the course has been watched. Please confirm how much of the course you've completed."
}

# Attach replies
df["draft_reply"] = df["message_id"].map(replies)

# Check for missing replies
if df["draft_reply"].isna().any():
    raise ValueError("Some messages are missing draft replies.")

# Create final submission file
submission = df[["message_id", "intent", "draft_reply"]]

submission.to_csv("final_submission.csv", index=False)

print("Total replies:", len(submission))
print("Missing replies:", submission["draft_reply"].isna().sum())
print("\nFinal submission preview:")
print(submission.to_string(index=False))

print("\nSaved as final_submission.csv")
