# Task 4: Rule-Based Terminal Chatbot

A rule-based customer support chatbot for the terminal. It uses keywords and regex to answer questions about business hours and FAQs, with a fallback for unknown queries.

## Features

- Regex and keyword intent matching
- FAQ answers loaded from `sample_faq.json`
- Input normalization and error handling
- Fallback reply for unrecognized queries
- Exit with `bye`, `exit` or `quit`

## Tech Stack

Python 3, `re`, `json`

## How to Run

Keep `chatbot.py` and `sample_faq.json` in the same folder, then run:

```
python chatbot.py
```

## Sample Conversation

```
You: hello
Assistant: Hello! How can I help you today?
You: what are your timings?
Assistant: We are open Monday to Friday, 9 AM to 6 PM, and Saturday, 10 AM to 4 PM.
You: bye
Assistant: Goodbye! Have a great day.
```
