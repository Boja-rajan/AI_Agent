AI Agent – Practical Assignments

Repository Structure

AI_Agent/
│
├── Day-01/
│   ├── groq/
│   │   ├── 1.groq_demo.py
│   │   ├── 1.groq_demo_output
│   │   ├── 2.groq_msg_response.py
│   │   ├── 2.groq_output
│   │   ├── 3.groq_chat.py
│   │   ├── 3.groqoutput.txt
│   │   ├── 4.groq.request_api.py
│   │   └── 4.groqoutput.txt
│   │
│   └── ollama/
│       ├── Screenshot
│       ├── ollama_output.txt
│       └── ollama_windows_powershell
│
├── Day-02/
│   ├── README.md
│   ├── test_tickets.csv
│   ├── prompts.md
│   ├── zero_shot_results.csv
│   ├── few_shot_results.csv
│   └── json_results.json
│
└── README.md

---

DAY-01: Environment Setup, Groq & Ollama

1. Python Environment Setup

Create a virtual environment:

python -m venv .venv

Activate the environment:

.venv\Scripts\Activate.ps1

Install required packages:

python -m pip install --upgrade pip
pip install groq requests

2. Groq API Setup

Create a Groq API key:

https://console.groq.com/

Configure the API key:

$env:GROQ_API_KEY="your_api_key"

Navigate to the Groq folder:

cd Day-01/groq

Run the programs:

python 1.groq_demo.py
python 2.groq_msg_response.py
python 3.groq_chat.py
python 4.groq.request_api.py

3. Ollama Setup

Download Ollama:

https://ollama.com/download

Download the Llama 3 model:

ollama pull llama3

Run the model:

ollama run llama3

Example prompt:

Explain Artificial Intelligence in simple words.

Exit Ollama:

/bye

---

DAY-02: Support Ticket Classification

1. Navigate to Day-02

cd Day-02

2. Install Required Package

pip install groq

Configure the API key:

$env:GROQ_API_KEY="your_api_key"

3. Input Dataset

File:

test_tickets.csv

4. Prompt Instructions

File:

prompts.md

5. Generated Results

Zero-Shot Classification

zero_shot_results.csv

Few-Shot Classification

few_shot_results.csv

JSON Classification

json_results.json

6. View Results

- CSV files – Microsoft Excel or VS Code.
- JSON file – VS Code or any text editor.
- Markdown file – GitHub or VS Code.
