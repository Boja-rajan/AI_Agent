# Day 2 Assignment – Four Questions Separately

Each question has its own beginner-friendly Python file and a separate output/example-output text file.

## Files

- `question1.py` – creates and labels five fictional tickets. Its output is fixed.
- `question2.py` – compares zero-shot and few-shot prompts using the same five tickets and Ollama model. Saves `question2_results.json`.
- `question3.py` – asks Ollama for JSON for all five tickets and checks each response. Saves `question3_results.json`.
- `question4.py` – combines the actual prompts and scores into `question4_final_report.txt`.

## Requirements for Questions 2 and 3

Install Ollama, then run:

```powershell
ollama pull llama3.2
```

Make sure Ollama is running. Python 3.9+ is recommended. No extra Python packages are required.

## Run each question

```powershell
python question1.py
python question2.py
python question3.py
python question4.py
```

Run Questions 2 and 3 before Question 4 because Question 4 reads their result files.

## Important about the example outputs

The `question2_example_output.txt` and `question3_example_output.txt` files show illustrative output only. Your actual predictions and scores can differ. Run the scripts and submit the real generated results, not the example scores.

## Suggested GitHub structure

```text
Day-02/
├── README.md
├── question1.py
├── question1_output.txt
├── question2.py
├── question2_example_output.txt
├── question2_results.json       # generated after running
├── question3.py
├── question3_example_output.txt
├── question3_results.json       # generated after running
├── question4.py
└── question4_final_report.txt   # generated after running
```
