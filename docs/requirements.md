# College Information Website – Requirements

## R1 – Question Input
- Requirement: Students can enter college-related questions.
- Input limit: Maximum 300 characters.
- Pass test: Empty input displays "Please enter your question."
- Pass test: Input longer than 300 characters displays an error message.
## R2 – Verified College Information

- Requirement: The website must answer questions using verified information from data/faq.md.
- Requirement: Every answer must display its source heading.
- Pass test: "What time does the library open?" displays "8:30 AM".
- Pass test: The answer displays "Library timings" as its source.
## R3 – Unsupported Questions

- Requirement: The website must reject questions unrelated to college information.
- Pass test: Asking "Who won today's cricket match?" displays "Sorry! We can only answer questions about college information."
## R4 – Fallback Mechanism

- Requirement: The website must provide FAQ information even when Gemini AI is unavailable.
- Pass test: When the Gemini API fails, the website displays the relevant FAQ information.
## R5 – API Key Security

- Requirement: The Gemini API key must be stored securely in the .env file.
- Pass test: The .env file must not be uploaded to GitHub.
- Pass test: The API key must not appear in Python source code.
## R6 – Health Check

- Requirement: The backend must provide a health check endpoint.
- Pass test: Opening /health displays {"status": "ok"} when the backend is running.
## User Stories

1. As a student, I want to find college information quickly so that I can save time.

2. As a student, I want to see the source of an answer so that I can verify the information.

3. As college staff, I want the website to provide answers only from verified information so that students receive correct details.