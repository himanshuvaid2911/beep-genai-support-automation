# Beep GenAI Support Automation

## Project Overview

This project automates the classification of customer support messages and generates policy-aligned draft replies for Pehla Kadam, an online learning platform.

It processes 200 WhatsApp-style customer support messages using a locally hosted Large Language Model (LLM), reducing the need for manual categorisation.

The workflow supports eight predefined customer support intents and generates draft replies for 10 selected messages.

## Objectives

- Classify 200 customer messages into exactly eight predefined intents.
- Understand English, Hindi and Hinglish messages.
- Generate 10 concise, policy-aligned customer support replies.
- Identify ambiguous messages for human review.
- Estimate operational cost per 1,000 messages.
- Build a reproducible, locally executable workflow.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Workflow implementation |
| Ollama | Local LLM execution |
| Qwen 2.5 3B | Message classification |
| Pandas | Dataset processing and CSV operations |
| JSON | Structured model output |
| PowerShell | Execution environment |

## Supported Intents

1. `payment_failed`
2. `refund_request`
3. `certificate_not_received`
4. `login_issue`
5. `course_access`
6. `price_question`
7. `job_guarantee_question`
8. `stop_messages`

## Workflow Architecture

1. Load the 200-message CSV dataset.
2. Send each message to the locally hosted Qwen model.
3. Use a context-aware prompt to classify the message.
4. Request structured JSON containing the intent, review flag and rationale.
5. Validate the predicted intent against the permitted categories.
6. Retry once if model output is invalid or an error occurs.
7. Save classification progress to CSV.
8. Flag ambiguous messages for human review.
9. Generate 10 policy-aligned customer support replies.
10. Run final validation checks.

## Installation and Setup

### Prerequisites

- Python 3.12
- Ollama
- Qwen 2.5 3B model

### Step 1: Install Python dependencies

```bash
pip install pandas ollama
```

### Step 2: Install and start Ollama

Download Ollama from:

https://ollama.com/

Pull the model:

```bash
ollama pull qwen2.5:3b
```

### Step 3: Run classification

```bash
python classify_all.py
```

The script processes messages and saves results to:

`classified_messages_200.csv`

It supports resuming from previously saved classifications and saves progress after each newly processed message.

### Step 4: Generate customer replies

```bash
python generate_replies.py
```

The final output is:

`final_submission.csv`

### Step 5: Run quality checks

```bash
python audit_results.py
python final_quality_check.py
```

## Output Files

| File | Description |
|---|---|
| `classified_messages_200.csv` | Classification results for all 200 messages |
| `final_submission.csv` | Final 10 customer reply drafts |
| `evaluation_sample.csv` | Manually labelled evaluation sample |
| `edge_case_results.csv` | Results from edge-case testing |
| `prompts.md` | Prompt experiments and final prompt |
| `decisions.md` | Design decisions and assumptions |
| `error_log.md` | Errors and troubleshooting notes |

## Prompt Engineering and Evaluation

Two prompt versions were tested on a manually labelled sample of 16 messages.

- Version 1 achieved 15/16 matches (93.75%).
- Version 2 achieved 16/16 matches (100%).

Version 2 was selected as the working classification prompt.

These results are based on a small, manually labelled sample and are not official company ground truth or a statistically conclusive accuracy measurement.

## Human Review and Limitations

The workflow flags ambiguous messages using a `needs_review` field.

One message, M195, was flagged because it described a payment as pending. Its classification should be checked before applying the failed-payment support policy.

Other limitations:

- The evaluation sample contains only 16 manually labelled examples.
- Intent definitions were operationalised from the supplied intent list and dataset.
- The local model runs on CPU, which affects processing speed.
- Model predictions still require human review for ambiguous cases.
- Classification results have not been independently validated against official ground-truth labels.

## Cost Estimation

The workflow uses local inference through Ollama rather than a paid inference API.

Observed processing benchmark:

- Approximately 110 messages in 10 minutes.
- Approximately 11 messages per minute.
- Estimated processing time for 1,000 messages: 91 minutes.

Estimated electricity cost: ₹0.32–₹0.91 per 1,000 messages, assuming 30–60W power consumption and an electricity tariff of ₹7–₹10/kWh.

API inference cost: ₹0.

Actual operating cost depends on hardware power consumption and electricity tariffs.

## Key Features

- Local LLM inference without paid API usage.
- Multilingual English/Hindi/Hinglish classification.
- Structured JSON output.
- Intent validation.
- Retry handling.
- Resumable classification.
- Checkpoint-based saving.
- Human-review flags.
- Policy-aligned reply generation.
- Automated output validation.

## Conclusion

This project demonstrates how a lightweight locally hosted LLM can be used to automate customer support message classification and draft generation.

It combines prompt engineering, structured outputs, Python automation, validation and human-in-the-loop review into a reproducible workflow.