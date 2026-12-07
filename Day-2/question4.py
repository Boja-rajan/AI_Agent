# Question 4: Create the final assignment report
# First run question2.py and question3.py.
# Then run: python question4.py

import json

with open("question2_results.json", "r", encoding="utf-8") as file:
    routing = json.load(file)

with open("question3_results.json", "r", encoding="utf-8") as file:
    json_results = json.load(file)

valid_json_count = sum(1 for row in json_results if row["valid_json"])

report = f"""
DAY 2 ASSIGNMENT - FINAL REPORT

1. ZERO-SHOT PROMPT
{routing['zero_shot_prompt']}

2. FEW-SHOT PROMPT
{routing['few_shot_prompt']}

3. ROUTING SCORES
Zero-shot score: {routing['zero_shot_score']}
Few-shot score: {routing['few_shot_score']}

4. JSON VALIDITY SCORE
Valid JSON responses: {valid_json_count}/5

5. LIMITATION
The model may misunderstand unclear tickets or choose the wrong category.
The test uses only five fictional tickets, so it may not represent real
customer support performance.
"""

print(report)

with open("question4_final_report.txt", "w", encoding="utf-8") as file:
    file.write(report)

print("Saved final report to question4_final_report.txt")
