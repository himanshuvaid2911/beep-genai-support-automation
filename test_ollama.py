
import ollama

response = ollama.chat(
    model="qwen2.5:3b",
    messages=[
        {
            "role": "user",
            "content": """
            Classify this customer support message into
            exactly one category:

            payment_failed, refund_request,
            certificate_not_received, login_issue,
            course_access, price_question,
            job_guarantee_question, stop_messages.

            Message:
            Bhai paise kat gaye account se,
            payment failed dikha raha hai.

            Return only the category.
            """
        }
    ]
)

print(response["message"]["content"])

