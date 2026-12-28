
import re
from flask import Flask, render_template, request

from ai import ask_college_ai
from source_reader import read_official_sources
from faq_reader import is_college_question, get_keywords


app = Flask(__name__)

UNRELATED_MESSAGE = (
    "Sorry! We can only answer questions about college information."
)

NOT_FOUND_MESSAGE = (
    "Information not available. Please contact the college office."
)


def find_local_source(question):
    """Find relevant official information for AI failure fallback."""

    sources = read_official_sources()
    question_words = get_keywords(question)

    best_source = None
    best_score = 0

    for source in sources:
        content_words = get_keywords(source["content"])
        score = len(question_words & content_words)

        if score > best_score:
            best_score = score
            best_source = source

    if best_score < 2:
        return None

    return best_source


def fallback_answer(question):
    """Answer directly from official files if Gemini fails."""

    if not is_college_question(question):
        return (
            UNRELATED_MESSAGE,
            ""
        )

    source = find_local_source(question)

    if source:
        return (
            source["content"],
            source["filename"]
        )

    return (
        NOT_FOUND_MESSAGE,
        ""
    )


@app.route("/", methods=["GET", "POST"])
def home():

    question = ""
    answer = ""
    source = ""

    if request.method == "POST":

        question = request.form.get("question", "").strip()

        if not question:
            answer = "Please enter your question."

        elif len(question) > 300:
            answer = "Please enter a question within 300 characters."

        else:

            try:
                result = ask_college_ai(question)

                status = result.get("status")
                answer = result.get("answer", "")

                if status == "ANSWER":
                    source = result.get("source", "")

                    valid_sources = {
                        item["filename"]
                        for item in read_official_sources()
                    }

                    if source not in valid_sources or not answer:
                        answer, source = fallback_answer(question)

                elif status == "NOT_FOUND":
                    answer = NOT_FOUND_MESSAGE

                elif status == "OUT_OF_SCOPE":
                    answer = UNRELATED_MESSAGE

                else:
                    answer, source = fallback_answer(question)

            except Exception as error:
                print("Gemini failed:", error)

                answer, source = fallback_answer(question)

    return render_template(
        "index.html",
        question=question,
        answer=answer,
        source=source
    )


@app.route("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(debug=True)
