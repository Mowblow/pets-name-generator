# 🐾 Pets Name Generator

An AI-powered pet name generator built with LangChain, Groq, and Streamlit. Enter any animal and its color, and get five creative name suggestions instantly.

## Demo

Enter your pet type and color → click Submit → get five name suggestions powered by LLaMA 3.3.

## Tech Stack

- **LangChain** — prompt templating and LLM chaining
- **Groq (LLaMA 3.3)** — LLM for name generation
- **Streamlit** — web interface

## Setup

**1. Clone the repo**
```bash
git clone https://github.com/your-username/pets-name-generator.git
cd pets-name-generator
```

**2. Create and activate a virtual environment**
```bash
pyenv local 3.11.9
python -m venv .venv
source .venv/Scripts/activate  # Windows (Git Bash)
```

**3. Install dependencies**
```bash
pip install langchain-groq langchain-core python-dotenv streamlit
```

**4. Set up environment variables**

Create a `.env` file in the project root:
```
GROQ_API_KEY=your_groq_api_key
```

Get your free Groq API key at [console.groq.com](https://console.groq.com) — no credit card needed.

**5. Run the app**
```bash
streamlit run main.py
```

## Project Structure

```
pets-name-generator/
├── main.py              # Streamlit UI
├── langchain_helper.py  # LLM logic
├── .env                 # API keys (not committed)
├── .gitignore
└── README.md
```

## Author

Built by Mowa — medical student and AI engineering enthusiast.
