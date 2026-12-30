
import os
import json
import requests

from dotenv import load_dotenv
from source_reader import search_relevant_source
from faq_reader import is_college_question


load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

API_URL = "https://generativelanguage.googleapis.com/v1beta/interactions"

OUT_OF_SCOPE_MESSAGE = (
    "Sorry! We can only answer questions about college information."
)

NOT_FOUND_MESSAGE = (
    "Information not available. Please contact the college office."
)


def ask_college_ai(question):
    """Answer questions using official college information."""

    # Step 1: Check whether the question is college-related.
    if not is_college_question(question):
        return {
            "status": "OUT_OF_SCOPE",
            "answer": OUT_OF_SCOPE_MESSAGE,
            "source": ""
        }

    # Step 2: Check Gemini API key.
    if not API_KEY:
        raise ValueError("Gemini API key not found.")

    # Step 3: Find the relevant official source.
    source = search_relevant_source(question)

    if not source:
        return {
            "status": "NOT_FOUND",
            "answer": NOT_FOUND_MESSAGE,
            "source": ""
        }

    college_information = (
        f"SOURCE FILE: {source['filename']}\n"
        f"{source['content']}"
    )

    # Step 4: Send relevant information to Gemini.
    prompt = f"""
You are an AI assistant for J.J. College of Engineering
and Technology (JJCET).

STUDENT QUESTION:
{question}

RELEVANT OFFICIAL COLLEGE INFORMATION:
{college_information}

RULES:
1. Answer only questions about JJCET.
2. Use only the information provided above.
3. Never invent facts.
4. If the answer is available, use ANSWER.
5. If the answer is unavailable, use NOT_FOUND.
6. Mention the exact source filename for ANSWER.
7. Return valid JSON only without Markdown code fences.

For an available answer:
{{
    "status": "ANSWER",
    "answer": "Your answer",
    "source": "{source['filename']}"
}}

For unavailable information:
{{
    "status": "NOT_FOUND",
    "answer": "Information not available. Please contact the college office.",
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
