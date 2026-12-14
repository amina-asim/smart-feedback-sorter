# Smart Feedback Sorter

An AI-powered feedback classification system built using n8n, Groq and Streamlit. It automatically analyzes customer feedback, identifies sentiment, category and urgency, stores results in Google Sheets, and sends email alerts for high-priority feedback.

## Features
- AI classification: sentiment, category, urgency and summary.
- n8n webhook-based automation.
- Google Sheets feedback storage.
- Gmail alerts for high-urgency feedback.
- Error handling and developer notifications.
- Streamlit interface for submitting feedback and viewing results.
- Prompt-injection-resistant classification instructions.

## Tech Stack
- n8n
- Groq LLM
- Google Sheets
- Gmail
- Python
- Streamlit
- Requests

## Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the application:

```bash
streamlit run app.py
```

Ensure the n8n workflow is running and the webhook URL in `app.py` is configured correctly.

## Testing
Completed 10 test cases covering positive, negative and neutral feedback, bugs, complaints, feature requests, two high-urgency scenarios and prompt injection.

Results: 9 passed and 1 partially correct. One neutral feedback case was classified as positive.

## Project Structure

```text
smart-feedback-sorter/
├── app.py
├── requirements.txt
└── n8n/
    ├── README.md
    └── workflow.json
```

## Links
- Google Sheets: https://docs.google.com/spreadsheets/d/181dwbhdpDfxPt5QDYF3-S3B-YevDYZNCjuzW4V-dDOk/edit?usp=sharing
- Demo video: [Add video link]

