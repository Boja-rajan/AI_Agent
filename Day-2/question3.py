# Question 3: Ask the model to return valid JSON for five tickets
# Requirements: Ollama installed, running, and llama3.2 downloaded.
# Run: ollama pull llama3.2
# Then: python question3.py

import json
import urllib.request

MODEL = "llama3.2"
URL = "http://localhost:11434/api/generate"

tickets = [
    ("TICKET-01", "I was charged twice for my subscription."),
    ("TICKET-02", "The app crashes when I click upload."),
    ("TICKET-03", "I forgot my password and cannot log in."),
    ("TICKET-04", "The website is slow and shows a timeout."),
    ("TICKET-05", "Please add a dark mode option.")
]

categories = [
    "billing", "bug_report", "account_access",
    "technical_support", "feature_request"
]

valid_count = 0
results = []

for ticket_id, ticket_text in tickets:
    prompt = f"""
Classify this support ticket.
Allowed categories: {", ".join(categories)}.
Return only one JSON object with these keys:
ticket_id, category, priority, summary.
Priority must be low, medium, or high.
Ticket ID: {ticket_id}
Ticket: {ticket_text}
"""

    data = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
        "format": "json",
        "options": {"temperature": 0}
    }

    request = urllib.request.Request(
        URL,
        data=json.dumps(data).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )

    with urllib.request.urlopen(request, timeout=180) as response:
        answer = json.loads(response.read().decode("utf-8"))["response"]

    try:
        item = json.loads(answer)
        valid = (
            isinstance(item, dict)
            and item.get("ticket_id") == ticket_id
            and item.get("category") in categories
            and item.get("priority") in ["low", "medium", "high"]
            and isinstance(item.get("summary"), str)
        )
    except json.JSONDecodeError:
        item = answer
        valid = False

    if valid:
        valid_count += 1

    results.append({
        "ticket_id": ticket_id,
        "valid_json": valid,
        "response": item
    })

    print(ticket_id, "| Valid JSON:", valid)
    print(answer)

print("\nValid JSON responses:", valid_count, "/ 5")

with open("question3_results.json", "w", encoding="utf-8") as file:
    json.dump(results, file, indent=4)

print("Saved results to question3_results.json")
