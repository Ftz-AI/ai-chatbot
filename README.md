```
## AI Mentor Chatbot

A lightweight, dark-mode conversational AI chatbot built with **FastAPI**, **Google Gemini API (`google-genai`)**, and vanilla HTML/CSS/JS. It supports multi-turn conversation history, custom system instructions, error handling, and one-click chat resets.

## Tech Stack
* **Backend:** Python, FastAPI, Uvicorn, Pydantic
* **AI Model:** Google Gemini (`gemini-3.5-flash-lite`) via `google-genai` SDK
* **Frontend:** HTML, CSS, JavaScript (custom dark-mode UI)
* **Config:** `python-dotenv` for secure API key management

## Project Structure
```text
ai-chatbot/
├── app.py                # FastAPI backend (/, /chat, /clear endpoints)
├── main.py               # CLI-based chatbot loop
├── templates/
│   └── index.html        # Dark-mode web chat interface
├── .env                  # Local API key (ignored by Git)
└── .gitignore

```

## Getting Started

1. **Clone the repository**
```bash
git clone [https://github.com/Ftz-AI/ai-chatbot.git](https://github.com/Ftz-AI/ai-chatbot.git)
cd ai-chatbot

```


2. **Create and activate a virtual environment**
```bash
python -m venv venv
# Windows (Git Bash)
source venv/Scripts/activate

```


3. **Install dependencies**
```bash
pip install fastapi uvicorn google-genai python-dotenv

```


4. **Set up your API key**
Create a `.env` file in the root directory and add your Gemini API key:
```env
GEMINI_API_KEY=your_api_key_here

```


5. **Run the web server**
```bash
uvicorn app:app --reload

```


Open **`http://127.0.0.1:8000`** in your browser to start chatting (or visit **`http://127.0.0.1:8000/docs`** for the interactive API docs).

## Features

* **Web & CLI Modes:** Run either the browser interface (`app.py`) or the terminal loop (`main.py`).
* **Conversation Memory:** Maintains context across turns using Gemini's `chats.create`.
* **Reset Session:** Clear chat history anytime via the **Clear** button (`/clear`).
* **Secure Config:** API keys stay local via `.env` and `.gitignore`.
