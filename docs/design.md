# Design

## Flow

1. The student enters a question on the website.
2. The Flask server checks whether the question is empty or longer than 300 characters.
3. The FAQ search finds the matching college information section.
4. If the question is unrelated to college information, show:
   "Sorry! We can only answer questions about college information."
5. If no verified information is available, show:
   "Information not available. Please contact the college office."
6. If a matching FAQ section is found, Gemini answers using only that section.
7. If Gemini is unavailable, show the matching FAQ text directly.
8. Display the answer with its FAQ source heading.
## Files

| File | One job |
|------|---------|
| app.py | Handles website routes |
| service.py | Decides what answer to give |
| faq.py | Reads FAQ and finds matching information |
| ai.py | Connects to Gemini AI |
| limiter.py | Controls AI requests per minute |
| data/faq.md | Stores approved college information |
| templates/index.html | Displays the website page |
| static/style.css | Controls website design |
| tests/ | Stores automatic tests |
## Routes

| Route | Method | Purpose |
|-------|--------|---------|
| / | GET, POST | Displays the website and accepts questions |
| /api/ask | POST | Processes a question and returns the answer |
| /health | GET | Checks whether the website is running |
## Decisions

- Flask: Simple Python web framework.
- Word matching: Enough to find information in our small FAQ.
- Gemini AI: Answers using only the matching FAQ section.
- No database: The first version does not store student information.
- API key: Kept safely in the .env file, never uploaded to GitHub.
- Fallback: If Gemini fails, display the matching FAQ text.
## Approval

Design prepared by: Student Developer

Approved: Yes

Date: 23 December 2026