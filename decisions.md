## Edge Case Finding: Payment vs Course Access

M080:
"UPI se pay kiya, amount deducted, access nahi mila"

Initial prediction: payment_failed

Finding:
The message does not explicitly confirm that
the transaction failed or is pending.

Decision:
- Failed/pending payment with debit -> payment_failed
- Successful payment with missing access -> course_access
- Unclear transaction status -> human review

Reason:
Avoid assuming a payment failure solely because
course access was not received.