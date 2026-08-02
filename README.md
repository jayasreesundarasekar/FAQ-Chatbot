# CodeAlpha_FAQChatbot

**Task 2 — Chatbot for FAQs** (CodeAlpha AI Internship)

A simple FAQ chatbot that:
- Preprocesses text with **NLTK** (tokenizing, stopword removal, lemmatization)
- Matches user questions to the closest FAQ using **TF-IDF + cosine similarity**
- Displays answers in a desktop chat window (**Tkinter GUI**) or in the console
- Comes with a starter FAQ dataset (`faq_data.json`) you can freely edit

---

## 📁 Project Structure

```
CodeAlpha_FAQChatbot/
├── faq_data.json      # Your FAQ knowledge base (question/answer pairs)
├── chatbot.py          # Core NLP + matching logic (also runnable as console chatbot)
├── gui.py               # Tkinter chat window (main app to run)
├── requirements.txt     # Python dependencies
├── .vscode/              # VS Code settings & run configs
│   ├── settings.json
│   └── launch.json
└── README.md
```

---

## ✅ Requirements

- **Windows 10**
- **Python 3.11** — download from https://www.python.org/downloads/
  - During install, tick **"Add python.exe to PATH"**
- **Visual Studio Code** — https://code.visualstudio.com/
  - Install the **Python extension** (by Microsoft) from the Extensions tab in VS Code

---

## 🚀 Setup Instructions (Windows 10 + VS Code)

1. **Unzip** this folder anywhere, e.g. `C:\Projects\CodeAlpha_FAQChatbot`
2. Open the folder in **VS Code**: `File > Open Folder...`
3. Open a terminal in VS Code: `Terminal > New Terminal` (it opens PowerShell by default)
4. **Create a virtual environment**:
   ```powershell
   python -m venv venv
   ```
5. **Activate it**:
   ```powershell
   venv\Scripts\activate
   ```
   > If PowerShell blocks the script, run this once as admin:
   > `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`
6. **Install dependencies**:
   ```powershell
   pip install -r requirements.txt
   ```
7. In VS Code, press `Ctrl+Shift+P` → **"Python: Select Interpreter"** → choose the one inside `venv`.

---

## ▶️ Running the Chatbot

**Option A — GUI (recommended):**
```powershell
python gui.py
```
This opens a chat window. Type a question and press Enter or click **Send**.

**Option B — Console version:**
```powershell
python chatbot.py
```

**Option C — VS Code Run/Debug:**
Press `F5` and pick **"Python: Run Chatbot GUI"** (configured in `.vscode/launch.json`).

> The first time you run it, NLTK will automatically download the small language
> data packages it needs (punkt, stopwords, wordnet). This requires an internet
> connection once — after that it works offline.

---

## ✏️ Customizing the FAQs

Edit `faq_data.json` and add your own question/answer pairs in this format:

```json
{
  "question": "Your question here?",
  "answer": "Your answer here."
}
```

No code changes are needed — the chatbot rebuilds its matching model from the file automatically on each run.

---

## ⚙️ How It Works (Summary)

1. **Collect FAQs** — stored as JSON question/answer pairs in `faq_data.json`.
2. **Preprocess text** — NLTK lowercases, tokenizes, removes stopwords, and lemmatizes both the stored questions and the user's input.
3. **Match questions** — scikit-learn's `TfidfVectorizer` turns text into vectors, and `cosine_similarity` finds the FAQ question closest in meaning to what the user typed.
4. **Respond** — if the best match is above a similarity threshold, its answer is shown; otherwise a fallback message is shown.

---

## 🛠 Troubleshooting

| Issue | Fix |
|---|---|
| `python` not recognized | Reinstall Python and check "Add to PATH", or use `py` instead of `python` |
| SSL/download error on first run (NLTK data) | Ensure you have an internet connection the first time you run the app |
| Tkinter window doesn't open | Tkinter ships with the official Python Windows installer — reinstall Python if missing |
| `pip install` fails | Make sure the virtual environment is activated (`venv\Scripts\activate`) before installing |

---

## 📌 Notes for Submission

- Push this project to a GitHub repo named `CodeAlpha_ProjectName` (e.g. `CodeAlpha_FAQChatbot`).
- Record a short video walking through the chatbot and post it on LinkedIn with the repo link, tagging **@CodeAlpha**.
