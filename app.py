from flask import Flask, render_template, request, redirect, url_for
from services.audio_extractor import extract_audio
from services.transcriber import transcribe_audio
from services.summarizer import summarize_text
from services.quiz_generator import generate_quiz

app = Flask(__name__)

stored_summary = ""
stored_quiz = []

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/process", methods=["POST"])
def process():
    global stored_summary, stored_quiz

    url = request.form["url"]

    audio = extract_audio(url)
    transcript = transcribe_audio(audio)
    transcript = transcript[:1500]

    stored_summary = summarize_text(transcript)
    stored_quiz = generate_quiz(stored_summary)

    return redirect(url_for("summary"))

@app.route("/summary")
def summary():
    return render_template("summary.html", summary=stored_summary)

@app.route("/quiz")
def quiz():
    return render_template("quiz.html", quiz=stored_quiz)

if __name__ == "__main__":
    app.run(debug=True)
