# AI Copywriter Pro (`automated-copywrite`)

A small Streamlit app I built to quickly draft marketing copy without staring at a blank page. You type in a product name and description, pick a platform (**LinkedIn**, **Instagram**, or **Email**) and a tone, and it generates three different variations using Groq's LLM API.

![AI Copywriter Pro Screenshot](images/demo.png)

## What it does

- Writes 3 variations tailored to LinkedIn, Instagram (with hashtags), or Email (with subject + body).
- Lets you switch between 6 tones (`Professional`, `Friendly`, `Casual`, `Formal`, `Persuasive`, `Excited`) and tune `temperature` / `top_p`.
- Includes a Dark/Light mode toggle, session history for your last 5 generations, 1-click clipboard copy, and TXT or PDF download (`fpdf2`).
- Works even if you haven't set up a `.env` file yet — you can paste your `GROQ_API_KEY` straight into the sidebar, or click **Load Sample Product** to try the UI right away.

## Files

- `app.py` — Streamlit UI, prompt builder, and PDF/TXT export helpers
- `tests/test_app.py` — Unit and Streamlit UI (`AppTest`) tests
- `.env.example` — Template for `GROQ_API_KEY`
- `requirements.txt` — Python packages

## Running locally

```bash
git clone https://github.com/aleezaumer46/automated-copywrite.git
cd automated-copywrite
python -m venv .venv
.venv\Scripts\activate   # on macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and add your `GROQ_API_KEY` (or enter it in the sidebar after starting):

```bash
streamlit run app.py
```

## Tests

```bash
pytest -v
```
