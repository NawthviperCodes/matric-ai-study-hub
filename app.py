from flask import Flask, render_template, request
# Updated imports
from ai_engine import ask_general_ai, ask_maths_ai
from questions_db import get_story_questions, get_story_content

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/story/<story_name>")
def story(story_name):
    questions = get_story_questions(story_name)
    content = get_story_content(story_name)
    summary = content["summary"]
    vocab = content["vocab"]
    return render_template("story.html", story_name=story_name, questions=questions, summary=summary, vocab=vocab)

@app.route("/tutor", methods=["GET", "POST"])
def tutor():
    answer = ""
    if request.method == "POST":
        user_input = request.form["user_input"]
        # Use the general AI
        answer = ask_general_ai(user_input)
    return render_template("tutor.html", answer=answer)

@app.route("/essay-checker", methods=["GET", "POST"])
def essay_checker():
    feedback = ""
    if request.method == "POST":
        essay = request.form["essay"]
        prompt = f"Please evaluate this English FAL high school essay for a South African Grade 12 learner:\n\n{essay}\n\nGive feedback on structure, grammar, vocabulary, and how to improve it. Be encouraging."
        # Use the general AI for this
        feedback = ask_general_ai(prompt)
    return render_template("essay_checker.html", feedback=feedback)

# --- NEW MATHS ROUTE ---
@app.route("/maths", methods=["GET", "POST"])
def maths_tutor():
    answer = ""
    if request.method == "POST":
        user_input = request.form["user_input"]
        # Use the specialist Maths AI
        answer = ask_maths_ai(user_input)
    return render_template("maths_tutor.html", answer=answer)
# -----------------------

if __name__ == "__main__":
    app.run(debug=True)