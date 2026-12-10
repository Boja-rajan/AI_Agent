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
├── Day-2/
│   ├── README.md
│   ├── question1.py
│   ├── question1_output.txt
│   ├── question2.py
│   ├── question2_example_output.txt
│   ├── question3.py
│   ├── question3_example_output.txt
│   ├── question4.py
│   └── question4_example_output.txt
│
├── Day-3/
│   └── R-A-G.ipynb
│
├── Day-4/
│   └── Tool-calling--MCP.ipynb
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

1. Create a Groq API key from "Groq Console" (https://console.groq.com/).
2. Configure the API key in PowerShell:

$env:GROQ_API_KEY="your_api_key"

3. Navigate to the Groq folder:

cd Day-01/groq

4. Run the Python programs individually:

python 1.groq_demo.py
python 2.groq_msg_response.py
python 3.groq_chat.py
python 4.groq.request_api.py

3. Ollama Setup

1. Download and install Ollama from "Ollama Official Website" (https://ollama.com/download).
2. Download the Llama 3 model:

ollama pull llama3

3. Run the model:

ollama run llama3

4. Example prompt:

Explain Artificial Intelligence in simple words.

5. Exit Ollama:

/bye

---

DAY-02: Support Ticket Classification

1. Python Environment Setup

Navigate to the repository root if you are currently inside the Day-01 folder:

cd ../..

Navigate to Day-2:

cd Day-2

Activate the existing virtual environment:

..\.venv\Scripts\Activate.ps1

2. Install Required Package & Configure API Key

Install the Groq package if it is not already installed:

pip install groq

Configure the API key:

$env:GROQ_API_KEY="your_api_key"

3. Run Python Programs

Execute the four Python programs individually:

python question1.py
python question2.py
python question3.py
python question4.py

4. Programs and Output Files

Python Script| Description| Output File
question1.py| Creates and labels five fictional support tickets| question1_output.txt
question2.py| Performs Zero-Shot support ticket classification| question2_example_output.txt
question3.py| Performs Few-Shot support ticket classification| question3_example_output.txt
question4.py| Generates structured JSON support ticket classification| question4_example_output.txt

5. View Results

- ".txt" files – View using VS Code or any text editor.
- ".py" files – View and execute using Python.
- "README.md" – View directly on GitHub or VS Code.

---

DAY-03: Retrieval-Augmented Generation (RAG)

1. Notebook Environment

Day-03 uses a Jupyter Notebook ("R-A-G.ipynb") executed using Kaggle Notebooks.

2. Platform

"Kaggle Notebooks" (https://www.kaggle.com/code)

3. Run the Notebook

1. Open Kaggle Notebooks.
2. Upload or import "R-A-G.ipynb".
3. Open the notebook.
4. Execute the notebook cells.
5. Save the completed notebook.

4. Notebook File

Notebook| Description
R-A-G.ipynb| Retrieval-Augmented Generation (RAG) practical assignment

5. View Results

- ".ipynb" file – View directly on GitHub or execute using Kaggle Notebooks.
- Notebook outputs – View the executed cells and their results in Kaggle.

---

DAY-04: Tool Calling & Model Context Protocol (MCP)

1. Notebook Environment

Day-04 uses a Jupyter Notebook ("Tool-calling--MCP.ipynb") executed using Kaggle Notebooks.

2. Platform

"Kaggle Notebooks" (https://www.kaggle.com/code)

3. Run the Notebook

1. Open Kaggle Notebooks.
2. Upload or import "Tool-calling--MCP.ipynb".
3. Open the notebook.
4. Execute the notebook cells.
5. Save the completed notebook.

4. Notebook File

Notebook| Description
Tool-calling--MCP.ipynb| Tool Calling and Model Context Protocol (MCP) practical assignment

5. View Results

- ".ipynb" file – View directly on GitHub or execute using Kaggle Notebooks.
- Notebook outputs – View the executed cells and their results in Kaggle.

---

Tools & Platforms

- Python
- Groq API
- Ollama
- Llama 3
- Retrieval-Augmented Generation (RAG)
- Tool Calling
- Model Context Protocol (MCP)
- Kaggle Notebooks
- VS Code
- GitHub
