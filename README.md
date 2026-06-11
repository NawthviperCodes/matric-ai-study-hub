# Matric AI Study Hub

Matric AI Study Hub is a small Flask web app that helps South African Grade 12 learners study with AI-assisted tutoring tools. It combines a general study tutor, a Pure Mathematics tutor, an English FAL essay checker, and simple literature study pages.

The app is designed as a learner support tool for revision, explanations, essay feedback, and guided practice. It is not a replacement for a teacher, textbook, or official marking guide.

## What It Does

- Provides a home page with subject entry points for English FAL, Pure Mathematics, and Maths Literacy.
- Lets learners ask a general AI tutor questions about English FAL, Life Orientation, and other school topics.
- Includes a specialist Pure Mathematics route for step-by-step help with algebra, functions, calculus, trigonometry, and related questions.
- Includes an English FAL essay checker that gives feedback on structure, grammar, vocabulary, and improvement areas.
- Provides literature study pages with summaries, vocabulary, and practice questions.
- Ships with sample content for `Nothing But the Truth` and `Romeo and Juliet`.

## Main Files

```text
.
|-- app.py                 # Flask routes and web app entry point
|-- ai_engine.py           # OpenAI-powered tutoring functions
|-- questions_db.py        # Literature summaries, vocabulary, and questions
|-- templates/
|   |-- base.html          # Shared page layout and styling
|   |-- index.html         # Study hub landing page
|   |-- tutor.html         # General AI tutor page
|   |-- maths_tutor.html   # Pure Mathematics tutor page
|   |-- essay_checker.html # English FAL essay feedback page
|   `-- story.html         # Literature study page template
`-- requirements.txt
```

## Setup

1. Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Set your OpenAI API key:

```bash
set OPENAI_API_KEY=your_api_key_here
```

For PowerShell:

```powershell
$env:OPENAI_API_KEY="your_api_key_here"
```

4. Run the app:

```bash
python app.py
```

5. Open the local Flask URL shown in the terminal, usually:

```text
http://127.0.0.1:5000
```

## Routes

| Route | Purpose |
| --- | --- |
| `/` | Study hub home page |
| `/tutor` | General AI tutor |
| `/maths` | Pure Mathematics tutor |
| `/essay-checker` | English FAL essay feedback |
| `/story/<story_name>` | Literature summary, vocabulary, and questions |

## Configuration

The OpenAI key is read from the `OPENAI_API_KEY` environment variable. Do not hard-code private keys in the source code and do not commit `.env` files.

## Notes

- The current OpenAI calls use the older `openai.ChatCompletion.create` style.
- Literature data is stored locally in `questions_db.py`.
- The app currently uses simple server-rendered HTML templates and inline CSS.
- The app is intended for learning support and should be checked against official school materials.
