# AI-Powered Smart Study Assistant (CLI)

[![Python Version](https://img.shields.io/badge/python-3.9%20%7C%203.10%20%7C%203.11%20%7C%203.12-blue.svg)](https://www.python.org/)
[![Database](https://img.shields.io/badge/database-SQLite3-lightgrey.svg)](https://www.sqlite.org/index.html)
[![AI Engine](https://img.shields.io/badge/AI-Google%20Gemini%202.5--flash-orange.svg)](https://aistudio.google.com/)

An AI-powered command-line study assistant designed to streamline learning. The tool leverages the Google Gemini API to simplify complex academic text, automatically generate structured flashcard sets, and host interactive quizzes using local SQLite3 database storage.

---

## 🛠️ Tech Stack

*   **Language:** Python 3.9+
*   **AI Engine:** Google Gemini API (`gemini-2.5-flash` model for intelligent text processing)
*   **Database:** SQLite3 (local, lightweight relational database storage)
*   **Environment Configuration:** `python-dotenv` for secure secrets management

---

## ✨ Features

### 1. AI Notes Simplifier
*   Takes dense, complex, or heavily academic study notes and translates them into plain English.
*   Converts long paragraphs into short, skimmable bullet points.
*   Explains core concepts using relatable, real-world analogies and examples while keeping all exam-relevant details intact.

### 2. Smart Flashcard Generator
*   Uses Gemini's **Structured Outputs** (via Pydantic schemas) to enforce format safety.
*   Extracts key definitions, formulas, and concepts from raw text notes.
*   Automatically saves generated question-and-answer pairs into the database.

### 3. Interactive Quiz Mode (SQLite-Based)
*   Retrieves saved flashcards for any specified topic.
*   Generates a randomized test sequence by shuffling questions.
*   Prompts you to guess, reveals the correct answer upon request, and tracks your performance (correct/incorrect answers) with final score percentages.

---

## 🚀 Setup Instructions

### 1. Create a Virtual Environment
Navigate to your project directory and create a virtual environment:

*   **Windows (PowerShell):**
    ```powershell
    python -m venv .venv
    .venv\Scripts\Activate.ps1
    ```
*   **macOS / Linux:**
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```

### 2. Install Requirements
Install all dependencies listed in the `requirements.txt` file:
```bash
pip install -r requirements.txt
```

### 3. Configure the Environment Variables
Duplicate the `.env.example` file and rename it to `.env`:
```bash
cp .env.example .env
```

Open the `.env` file and insert your API credentials:
```env
# Get your API key at: https://aistudio.google.com/
GEMINI_API_KEY=AIzaSyYourActualKeyHere...
```

### 4. Run the Application
Start the interactive study assistant:
```bash
python main.py
```
