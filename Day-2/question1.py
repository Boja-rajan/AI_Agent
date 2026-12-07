# Question 1: Create and label five fictional support tickets

tickets = [
    ["TICKET-01", "I was charged twice for my subscription.", "billing"],
    ["TICKET-02", "The app crashes when I click the upload button.", "bug_report"],
    ["TICKET-03", "I forgot my password and cannot log in.", "account_access"],
    ["TICKET-04", "The website is very slow and shows a timeout.", "technical_support"],
    ["TICKET-05", "Please add a dark mode option.", "feature_request"]
]

print("FIVE SUPPORT TICKETS AND THEIR LABELS")
print("-------------------------------------")

for ticket in tickets:
    print("\nTicket ID:", ticket[0])
    print("Ticket:", ticket[1])
    print("Correct label:", ticket[2])
