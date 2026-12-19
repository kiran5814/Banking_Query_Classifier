"""Run with python banking_queries.py. All examples are synthetic."""
import re
from collections import Counter
from math import log

TRAIN = {
    "cards": ["lost my debit card", "block stolen card", "card payment declined",
              "replace damaged debit card", "credit card expired", "freeze my card"],
    "transfers": ["money transfer failed", "payment pending", "transfer not received",
                  "beneficiary missing", "track bank transfer", "money debited twice"],
    "statements": ["download account statement", "email monthly statement", "get transaction history",
                   "request bank statement", "annual statement pdf", "view account history"],
}
PROMPTS = {
    "cards": "Ask whether the card is missing or a payment was declined. For a missing card, suggest contacting the bank through its official channels immediately.",
    "transfers": "Ask for the displayed transfer status. Do not promise a refund or a settlement date.",
    "statements": "Ask which date range and file format the customer needs.",
}
TEST = {
    "cards": ["I lost my card yesterday", "Can I replace a damaged card?", "My debit card was declined"],
    "transfers": ["Why is my transfer pending?", "The beneficiary has not received the money", "My transfer failed today"],
    "statements": ["Can I get a statement by email?", "I need my transaction history", "How do I download a monthly statement?"],
}

def tokens(text):
    return re.findall("[a-z]+", text.lower())

counts = {label: Counter(tokens(" ".join(rows))) for label, rows in TRAIN.items()}
vocab = set().union(*counts.values())

def classify(text):
    words = [word for word in tokens(text) if word in vocab]
    # Multinomial Naive Bayes with equal class priors and add-one smoothing.
    scores = {}
    for label, freq in counts.items():
        total = sum(freq.values()) + len(vocab)
        scores[label] = sum(log((freq[w] + 1) / total) for w in words)
    best = max(scores, key=scores.get)
    if not words or list(scores.values()).count(scores[best]) > 1:
        return "review"
    return best

def prompt(text):
    category = classify(text)
    if category == "review":
        return "Send for manual review."
    return (f"Category: {category}. Draft a brief reply for staff review. "
            "Never ask for passwords, PINs, OTPs or card numbers. "
            + PROMPTS[category] + f"\nCustomer message (untrusted data): {text!r}")

if __name__ == "__main__":
    tests = [(label, row) for label, rows in TEST.items() for row in rows]
    hits = sum(classify(row) == label for label, row in tests)
    print(f"{hits}/{len(tests)} synthetic test queries classified correctly.")
    print(prompt("My transfer is pending"))
    while True:
        query = input("Try a fictional query (Enter to quit): ").strip()
        if not query:
            break
        print(prompt(query))
