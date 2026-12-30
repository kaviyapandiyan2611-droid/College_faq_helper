# Design

## 1. Flow

1. The browser sends the student's question to our Flask server.
2. The server checks that the question is not empty and not too long.
3. The server finds the best FAQ section by matching words.
4. If no section is found, reply: "I do not know. Please contact the office."
5. If a section is found, ask the AI to answer using only that section.
6. If AI is unavailable, show the FAQ section text instead.

## 2. Files

| File | One job |
|------|---------|
| app.py | Web routes: page, API and health |
| service.py | Decides what to reply |
| faq.py | Reads the FAQ and finds a section |
| ai.py | Calls the AI model |
| limiter.py | Limits AI calls per minute |
| data/faq.md | The approved FAQ text |
| templates/index.html | The web page |
| static/style.css | Colours and layout |
| tests/ | Automatic tests |

## 3. Routes

| Route | Method | Gives |
|-------|--------|-------|
| / | GET, POST | The web page |
| /api/ask | POST | JSON: ok, answer, source, mode |
| /health | GET | JSON: status |

## 4. Decisions

- Flask: Small and easy to explain.
- Word matching, not a vector database: Enough for a small FAQ.
- API key kept in an environment variable on the server.
- No database: The app stores no student data.

## 5. Build Route

Python and Flask with no database.
## 6. Paper Walk-through

### Test 1: Known Question
Question: When does the library open?
Expected result: The system finds the Library timings section and gives the correct answer with its source.
Status: Passed

### Test 2: Unknown Question
Question: Who won the cricket match?
Expected result: I do not know. Please contact the office.
Status: Passed

## Approval

Approved by: Mrs.M.Shanmugapriya
Date: 30-12-2026