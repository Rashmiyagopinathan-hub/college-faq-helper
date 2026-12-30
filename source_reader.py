
from pathlib import Path
import re


BASE_DIR = Path(__file__).resolve().parent
SOURCE_DIR = BASE_DIR / "official_sources"

STOP_WORDS = {
    "what", "are", "is", "the", "a", "an", "of",
    "in", "on", "for", "to", "and", "can", "you",
    "please", "tell", "me", "about", "how", "many",
    "do", "does", "i", "we", "have", "available"
}


def get_words(text):
    """Get useful words after removing common words."""

    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())

    return {
        word for word in words
        if word not in STOP_WORDS
    }


def read_official_sources():
    """Read all official college source files."""

    sources = []

    for file_path in SOURCE_DIR.glob("*.md"):
        content = file_path.read_text(encoding="utf-8").strip()

        if content:
            sources.append({
                "title": file_path.stem.replace("_", " ").title(),
                "content": content,
                "filename": file_path.name
            })

    return sources


def search_relevant_source(question):
    """Find the most relevant official source file."""

    question_words = get_words(question)

    best_source = None
    best_score = 0

    for source in read_official_sources():

        content_words = get_words(source["content"])
        filename_words = get_words(source["title"])

        content_score = len(question_words & content_words)
        filename_score = len(question_words & filename_words)

        score = content_score + (filename_score * 3)

        if score > best_score:
            best_score = score
            best_source = source

    if best_score < 2:
        return None

    return best_source


if __name__ == "__main__":

    print("Total source files:", len(read_official_sources()))

    question = input("\nEnter a college question: ")

    result = search_relevant_source(question)

    if result:
        print("\nRelevant source found:", result["filename"])
        print("\nSource information:")
        print(result["content"])

    else:
        print("\nNo relevant source found.")
