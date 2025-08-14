# LangChain + OpenAI Tutorial

This repository is a beginner-friendly guide to using [LangChain](https://www.langchain.com/) with OpenAI GPT models in Python.  
You will learn to:
- Run a **Hello LLM** script that sends prompts to an OpenAI model.
- Build a **File Summarizer** using LangChain's **map–reduce** pattern for long documents.

---

## 📦 Features
- **Simple setup** — works on Windows, macOS, or Linux.
- **Virtual environment** support for isolated dependencies.
- **.env file** support to keep your API key safe.
- **Sample text file** provided for testing the summarizer.

---

## 🛠 Prerequisites
- **Python** 3.11 or newer
- **OpenAI API key** from [platform.openai.com/account/api-keys](https://platform.openai.com/account/api-keys)
- **VS Code** with the Python extension (recommended)

---

## 🚀 Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/rsampr/langchain-openai-tutorial.git
cd langchain-openai-tutorial
```

### 2. Create and activate a virtual environment
**Windows PowerShell:**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS/Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables
1. Copy `.env.example` and rename it to `.env`
2. Add your OpenAI API key:
```env
OPENAI_API_KEY=sk-your_api_key_here
```

---

## 📂 Project Structure
```
langchain-openai-tutorial/
│
├── .env.example          # Example environment variables file
├── hello_chain.py        # Hello LLM example script
├── summarize_file.py     # Map–reduce file summarization script
├── requirements.txt      # Dependencies
├── README.md             # Project documentation
├── .gitignore            # Git ignore file
└── docs/
    └── sample.txt        # Sample text for summarization
```

---

## ▶️ Running the Scripts

### Hello LLM
Run a simple conversation with the model:
```bash
python hello_chain.py
```
**Example Output:**
```
--- Answer ---
LangChain is a Python framework for building applications that use large language models.
Use it to connect LLMs with data sources, tools, and workflows.
```

### File Summarizer
Summarize a long text file using the map–reduce pattern:
```bash
python summarize_file.py
```
**Example Output:**
```
--- Final Summary ---
Artificial Intelligence is revolutionizing industries like healthcare and finance...
```

---

## 🧪 Sample Text
A detailed article on AI is included at:
```
docs/sample.txt
```
You can replace it with any `.txt` file you want to summarize.

---

## ⚠️ Common Issues & Fixes
- **ModuleNotFoundError: No module named 'dotenv'**  
  → Run `pip install python-dotenv`
- **Invalid API Key**  
  → Ensure `.env` is correctly set and terminal restarted.
- **Virtual environment not activated**  
  → Activate `.venv` before running scripts.

---

## 📜 License
This project is licensed under the MIT License.
