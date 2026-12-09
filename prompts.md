
# Beep GenAI Automation - Prompt Log

## Classification Prompt

Status: Not yet implemented

Objective:
Classify customer support messages into exactly
one of the eight permitted intents.

Requirements:
- Understand English and Hinglish.
- Use only the eight permitted labels.
- Do not invent categories.
- Handle ambiguous messages carefully.
- Return structured JSON.
- Include a short classification rationale.

## Reply Generation Prompt

Status: Not yet implemented

Objective:
Generate 10 customer support replies using
the supplied Pehla Kadam reply policy.

Requirements:
- Follow the policy strictly.
- Maximum 60 words.
- Hinglish when the customer uses Hinglish.
- No emojis.
- Never invent guarantees or refund promises.
