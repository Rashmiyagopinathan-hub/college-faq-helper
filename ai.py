
import os
import sys
import json
import requests

from dotenv import load_dotenv
from source_reader import read_official_sources


load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

API_URL = "https://generativelanguage.googleapis.com/v1beta/interactions"


def ask_college_ai(question):
    """Answer a question using only official college source files."""

    if not API_KEY:
        raise ValueError("Gemini API key not found.")

    sources = read_official_sources()

    if not sources:
        raise ValueError("No official college sources found.")

    college_information = ""

    for source in sources:
        college_information += (
            f"\n\nSOURCE FILE: {source['filename']}\n"
            f"{source['content']}"
        )

    prompt = f"""
You are an AI assistant for J.J. College of Engineering
and Technology (JJCET).

Your task is to answer questions about this college only.

OFFICIAL COLLEGE INFORMATION:
{college_information}

STUDENT QUESTION:
{question}

RULES:
1. Answer only questions about JJCET.
2. Use only the official information provided above.
3. Never invent facts or use your general knowledge.
4. If the question is unrelated to JJCET, use OUT_OF_SCOPE.
5. If it is about JJCET but the answer is not in the
   provided information, use NOT_FOUND.
6. If the information is available, use ANSWER.
7. Mention the source filename for an answer.
8. Return valid JSON only. Do not use Markdown code fences.

Required JSON format:

{{
    "status": "ANSWER",
    "answer": "Your answer",
    "source": "library.md"
}}

For unavailable information:

{{
    "status": "NOT_FOUND",
    "answer": "Information not available. Please contact the college office.",
    "source": ""
}}

For unrelated questions:

{{
    "status": "OUT_OF_SCOPE",
    "answer": "Sorry! We can only answer questions about college information.",
    "source": ""
}}
"""

    response = requests.post(
        API_URL,
        headers={"x-goog-api-key": API_KEY},
        json={
            "model": MODEL,
            "input": prompt,
            "store": False
        },
        timeout=30
    )

    response.raise_for_status()

    result = response.json()

    output = ""

    for step in result.get("steps", []):
        if step.get("type") == "model_output":
            for item in step.get("content", []):
                if item.get("type") == "text":
                    output += item.get("text", "")

    if not output:
        raise ValueError("Gemini returned an empty response.")

    return json.loads(output)


if __name__ == "__main__":
    question = input("Enter your college question: ")

    try:
        result = ask_college_ai(question)

        print("\nStatus:", result["status"])
        print("Answer:", result["answer"])

        if result.get("source"):
            print("Source:", result["source"])

    except Exception as error:
        print("AI Error:", error)
