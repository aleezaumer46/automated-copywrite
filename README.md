# ✍️ AI Copywriter Pro (`automated-copywrite`)

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-LLM_Inference-F55036?style=flat-square)
![Pytest](https://img.shields.io/badge/Tests-Pytest_Passing-22C55E?style=flat-square&logo=pytest&logoColor=white)

A Streamlit generative AI application that creates three platform-tailored marketing copy variations for **LinkedIn**, **Instagram**, and **Email** using the **Groq API**, complete with Dark/Light mode, copy history, clipboard copy, and TXT/PDF export.

---

## 📸 Screenshot

![AI Copywriter Pro Screenshot](images/demo.png)

---

## 🚀 Features

- **Multi-Platform Copywriting:** Generates 3 distinct variations tailored for LinkedIn, Instagram, or Email (with Subject & Body).
- **6 Writing Tones:** Professional, Friendly, Casual, Formal, Persuasive, and Excited.
- **Model & Creativity Controls:** Select between `llama-3.3-70b-versatile`, `llama-3.1-8b-instant`, and `qwen/qwen3-32b`, with adjustable Temperature and Top-P sliders.
- **Sidebar API Key & Sample Preset:** Loads `GROQ_API_KEY` from `.env` or accepts a key directly in the sidebar, plus a 1-click sample product preset.
- **Export & Productivity Tools:** One-click Copy to Clipboard, TXT download, PDF export (`fpdf2`), word/character counters, session copy history, and Dark/Light mode toggle.

---

## 📂 Project Structure

```text
automated-copywrite/
├── app.py               # Main Streamlit application & PDF/prompt helpers
├── tests/
│   └── test_app.py      # Unit tests for prompt, stats, and PDF generation
├── images/
│   └── demo.png         # Application UI screenshot
├── pytest.ini           # Pytest configuration
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variable template
├── .gitignore           # Git ignore rules
└── README.md            # Project documentation
```

---

## ⚙️ Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/aleezaumer46/automated-copywrite.git
   cd automated-copywrite
   ```

2. **Create and activate a virtual environment:**
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```
   *(On macOS/Linux: `python3 -m venv .venv && source .venv/bin/activate`)*

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure your Groq API key (optional — can also be entered in the sidebar):**
   ```bash
   copy .env.example .env
   ```
   Set `GROQ_API_KEY=your_groq_api_key_here` in `.env`.

5. **Run the app:**
   ```bash
   streamlit run app.py
   ```

---

## 🧪 Running Tests

```bash
pytest -v
```

---

## 👩‍💻 Author

**Aleeza Umer** — BSAI Student | AI & Machine Learning Enthusiast  
GitHub: [@aleezaumer46](https://github.com/aleezaumer46)
