"""Rule-Based Interactive Terminal Assistant / Chatbot (Datheon Task 4)."""

import json
import re

FAQ_FILE = "sample_faq.json"
EXIT_WORDS = {"bye", "exit", "quit"}

# ---------- Step 1: built-in intents (keyword/regex -> response) ----------
INTENTS = {
    "greeting": {
        "pattern": r"\b(hi|hello|hey|salam|assalam)\b",
        "response": "Hello! How can I help you today?",
    },
    "hours": {
        "pattern": r"\b(hours?|timings?|open|close|closing|opening|schedule)\b",
        "response": "We are open Monday to Friday, 9 AM to 6 PM, and Saturday, 10 AM to 4 PM.",
    },
    "contact": {
        "pattern": r"\b(contact|phone|email|call|reach)\b",
        "response": "You can reach us at support@example.com or call +92-000-0000000.",
    },
    "thanks": {
        "pattern": r"\b(thanks?|thank you|shukriya)\b",
        "response": "You're welcome! Anything else I can help with?",
    },
}


# ---------- Step 2: load FAQ dataset from JSON (safe loading) ----------
def load_faqs(path):
    """Return a list of (question, answer) pairs. Handles missing/bad files."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        print(f"[Warning] '{path}' not found. Using built-in answers only.")
        return []
    except json.JSONDecodeError:
        print(f"[Warning] '{path}' is not valid JSON. Using built-in answers only.")
        return []

    # Dataset may be a list of dicts, or a dict wrapping a list, or {question: answer}
    if isinstance(data, dict):
        for value in data.values():
            if isinstance(value, list):
                data = value
                break
        else:
            return [(str(q), str(a)) for q, a in data.items()]

    faqs = []
    for item in data:
        if isinstance(item, dict):
            q = item.get("question") or item.get("q") or item.get("keywords")
            a = item.get("answer") or item.get("a") or item.get("response")
            if isinstance(q, list):
                q = " ".join(map(str, q))
            if q and a:
                faqs.append((str(q), str(a)))
    return faqs


# ---------- Step 3: normalize input ----------
def normalize(text):
    text = text.lower().strip()
    text = re.sub(r"[^\w\s]", " ", text)      # remove punctuation
    return re.sub(r"\s+", " ", text).strip()  # collapse extra spaces


STOP_WORDS = {"the", "a", "an", "is", "are", "do", "does", "you", "your", "i",
              "what", "how", "can", "to", "of", "for", "and", "my", "me", "we", "it"}


def keywords(text):
    return {w for w in normalize(text).split() if w not in STOP_WORDS}


# ---------- Step 4: intent identification ----------
def match_faq(user_text, faqs):
    """Pick FAQ with most keyword overlap. Return answer or None if confidence low."""
    user_words = keywords(user_text)
    best_answer, best_score = None, 0
    for question, answer in faqs:
        q_words = keywords(question)
        if not q_words:
            continue
        score = len(user_words & q_words) / len(q_words)
        if score > best_score:
            best_answer, best_score = answer, score
    return best_answer if best_score >= 0.5 else None


def get_response(user_text, faqs):
    clean = normalize(user_text)

    for intent in INTENTS.values():            # 1) regex intents
        if re.search(intent["pattern"], clean):
            return intent["response"]

    answer = match_faq(user_text, faqs)        # 2) FAQ dataset
    if answer:
        return answer

    # 3) Fallback (Step 5)
    return ("Sorry, I didn't understand that. You can ask about business hours, "
            "contact details, or our products. Type 'bye' to exit.")


# ---------- Step 5: main conversation loop ----------
def main():
    faqs = load_faqs(FAQ_FILE)
    print("Assistant: Hi! I'm your support assistant. Ask me anything (type 'bye' to exit).")

    while True:
        try:
            user_text = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print("\nAssistant: Goodbye!")
            break

        if not user_text.strip():
            print("Assistant: Please type something.")
            continue

        if normalize(user_text) in EXIT_WORDS:
            print("Assistant: Goodbye! Have a great day.")
            break

        print("Assistant:", get_response(user_text, faqs))


if __name__ == "__main__":
    main()