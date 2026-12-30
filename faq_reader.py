
from pathlib import Path
import re


COLLEGE_TOPICS = {
    "library": [
        "library", "book", "books", "reading", "borrow",
        "return", "fine", "timing", "open", "close"
    ],
    "exam": [
        "exam", "examination", "hall ticket", "semester",
        "question paper"
    ],
    "attendance": [
        "attendance", "present", "absent", "percentage"
    ],
    "bus": [
        "bus", "transport", "bus pass"
    ],
    "hostel": [
        "hostel", "visitor", "gate", "visiting"
    ],
    "canteen": [
        "canteen", "food", "cafeteria", "meal", "meals"
    ],
    "certificate": [
        "bonafide", "certificate"
    ],
    "fees": [
        "fee", "fees", "tuition", "payment", "scholarship",
        "department", "course", "college", "admission"
    ],
}


STOPWORDS = {
    "what", "when", "where", "which", "who", "how",
    "can", "could", "is", "are", "the", "a", "an",
    "i", "my", "me", "please", "tell", "about",
    "do", "does", "for", "to", "of", "on", "in",
    "and", "or", "at", "it", "there", "want",
    "need", "because", "some", "from", "will",
    "am", "planning", "tomorrow"
}


SYNONYMS = {
    "opens": "timing",
    "open": "timing",
    "closes": "timing",
    "close": "timing",
    "borrow": "book",
    "borrowing": "book",
    "books": "book",
    "weekend": "sunday",
    "weekends": "sunday",
    "visit": "library",
    "visiting": "library",
}


def read_faq(path):
    """Read college FAQ information."""

    sections = []

    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            sections.append({
                "title": line[3:],
                "text": ""
            })

        elif sections and line.strip():
            sections[-1]["text"] += " " + line.strip()

    return sections


def get_keywords(text):
    """Extract meaningful words and convert synonyms."""

    words = re.findall(r"[a-z]+", text.lower())

    return {
        SYNONYMS.get(word, word)
        for word in words
        if len(word) > 2 and word not in STOPWORDS
    }


def is_college_question(question):
    """Check whether a question relates to college topics."""

    question = question.lower()

    return any(
        keyword in question
        for keywords in COLLEGE_TOPICS.values()
        for keyword in keywords
    )


def find_faq(question, sections):
    """Find the best matching FAQ section."""

    question_words = get_keywords(question)

    best_section = None
    best_score = 0

    for section in sections:
        content = section["title"] + " " + section["text"]
        content_words = get_keywords(content)

        score = len(question_words & content_words)

        if score > best_score:
            best_score = score
            best_section = section

    if best_score < 2:
        return None

    return best_section


if __name__ == "__main__":

    sections = read_faq("data/faq.md")
    question = input("Enter your question: ")

    if not is_college_question(question):
        print(
            "Sorry! We can only answer questions about college information."
        )

    else:
        result = find_faq(question, sections)

        if result:
            print("Source:", result["title"])
            print("Answer:", result["text"])

        else:
            print(
                "Information not available. Please contact the college office."
            )
