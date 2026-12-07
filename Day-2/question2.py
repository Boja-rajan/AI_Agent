# Question 2: Compare zero-shot and few-shot prompts
# Requirements: Ollama installed, running, and llama3.2 downloaded.
# Run: ollama pull llama3.2
# Then: python question2.py

import json
import urllib.request

MODEL = "llama3.2"
URL = "http://localhost:11434/api/generate"

tickets = [
    ("TICKET-01", "I was charged twice for my subscription.", "billing"),
    ("TICKET-02", "The app crashes when I click upload.", "bug_report"),
    ("TICKET-03", "I forgot my password and cannot log in.", "account_access"),
    ("TICKET-04", "The website is slow and shows a timeout.", "technical_support"),
    ("TICKET-05", "Please add a dark mode option.", "feature_request")
]

zero_shot = """Choose one category: billing, bug_report, account_access,
technical_support, feature_request.
Return only the category name.
Ticket: {ticket}
Category:"""

few_shot = """Choose one category: billing, bug_report, account_access,
technical_support, feature_request.

Examples:
Ticket: I paid twice. Category: billing
Ticket: The app crashes. Category: bug_report
Ticket: I cannot log in. Category: account_access
Ticket: The website is slow. Category: technical_support
Ticket: Please add dark mode. Category: feature_request

Now classify this ticket. Return only the category name.
Ticket: {ticket}
Category:"""


def ask_ollama(prompt):
    data = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": 0}
    }
    request = urllib.request.Request(
        URL,
        data=json.dumps(data).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(request, timeout=180) as response:
        result = json.loads(response.read().decode("utf-8"))
    return result["response"].strip().lower().replace("category:", "").strip(" .\n")


def test_prompt(prompt_template):
    correct = 0
    rows = []

    for ticket_id, ticket_text, expected in tickets:
        answer = ask_ollama(prompt_template.format(ticket=ticket_text))
        is_correct = answer == expected
        if is_correct:
            correct += 1

        rows.append({
            "ticket_id": ticket_id,
            "expected": expected,
            "predicted": answer,
            "correct": is_correct
        })

        print(ticket_id, "| Expected:", expected,
              "| Predicted:", answer, "| Correct:", is_correct)

    return rows, correct


print("ZERO-SHOT RESULTS")
zero_rows, zero_score = test_prompt(zero_shot)

print("\nFEW-SHOT RESULTS")
few_rows, few_score = test_prompt(few_shot)

print("\nROUTING SCORES")
print("Zero-shot:", zero_score, "/ 5")
print("Few-shot:", few_score, "/ 5")

results = {
    "model": MODEL,
    "temperature": 0,
    "zero_shot_prompt": zero_shot,
    "few_shot_prompt": few_shot,
    "zero_shot_results": zero_rows,
    "zero_shot_score": str(zero_score) + "/5",
    "few_shot_results": few_rows,
    "few_shot_score": str(few_score) + "/5"
}

with open("question2_results.json", "w", encoding="utf-8") as file:
    json.dump(results, file, indent=4)

print("\nSaved results to question2_results.json")
