## Gemini Text Summarizer And JSON Extractor API

A Flask REST API powered by Google Gemini for:
- Concise text summarization  
- Structured JSON extraction (e.g., meeting notes → attendees, decisions, dates)  

### Features

- Highly Modular Structure: The application is organized into a main app package with a clear separation of concerns:

    - routes for defining API endpoints (api_routes.py).

    - services for handling business logic (gemini_service.py).

    - utils for shared helper functions (retry_helper.py).

- Centralized Configuration: Key parameters like retry attempts, backoff timing, and debug mode are managed in a single app/config.py file for easy modification.

- Reliable API Calls: Implements robust retry logic with exponential backoff (retry_helper.py) to handle intermittent API issues gracefully.

- Secure Key Management: Uses a .env file to manage sensitive API keys, which is kept out of source control via the .gitignore file.

- Clean JSON Extraction: The gemini_service is built to intelligently parse model responses, remove markdown code fences, and ensure the delivery of valid JSON.

- Graceful Error Handling: Designed to provide structured JSON error responses, allowing for predictable and easy error handling on the client side.

- Comprehensive Logging: Includes system-wide logging with timestamps and severity levels for easier debugging and application monitoring.

## Project structure
```
summarizer-extractor-app/
│
├── run.py                     # Entry point to run the Flask app
│
├── app/                       # Main application package
│   ├── __init__.py            # Flask app factory
│   ├── config.py              # Centralized configuration
│   │
│   ├── routes/                # All API routes
│   │   └── api_routes.py      # /summarize and /extract endpoints
│   │
│   ├── services/              # Business logic / Gemini service layer
│   │   └── gemini_service.py  # Handles summarization & extraction with Gemini
│   │
│   ├── utils/                 # Utility helpers
│   │   └── retry_helper.py    # Retry + JSON parsing utilities
│   │
│   └── extensions.py          # (optional) for DB, caching, CORS, etc.
│
├── instance/                  # Environment-specific configs (gitignored)
│   └── config.py              # Local overrides if needed
│
├── requirements.txt           # Python dependencies
├── README.md                  # Project documentation
├── .env                       # API keys and secrets (gitignored)
├── .env.example               # Template for environment variables
├── .gitignore                 # Ignore venv, __pycache__, .env, etc.
└── postman_collection.json    # Postman collection for testing
```

## Setup

### 1. Clone repository
```
git clone <your-repo-url>
cd summarizer-extractor-api
```

### 2. Create virtual environment
```
python3 -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
```

### 3. Install dependencies
```
pip install -r requirements.txt
```

### 4. Configure API key
- Create a .env file in the root folder:
- Edit .env and add your Gemini API key.

```
GEMINI_API_KEY=your_actual_gemini_api_key
```

### 5. Run application
```
python3 run.py
```

The API will run at: http://127.0.0.1:5000

## API Endpoints
### POST /summarize
Summarizes input text into 2–3 concise sentences.
Request:
```
{
    "text": "Meeting on 26 Aug 2025: John (PM), Sarah (Dev), Raj (QA) decided to use Flask for API development. Deadline set for 30 Sep. Budget approved $50K. Next meeting scheduled for 2 Sep."
}
```
Response:
```
{
    "summary": "On August 26, 2025, John, Sarah, and Raj met and decided to use Flask for API development. A deadline of September 30 was set for development, with a budget of $50,000 approved for the project. The next meeting is scheduled for September 2."
}
```
### POST /extract
Extracts structured data in JSON format.
Request:
```
{
    "text": "Project Kickoff held on 26 Aug 2025. Attendees: John (PM), Sarah (Dev), Raj (QA). Decisions: Use Flask for API. Deadline 30 Sep."
}
```
Response:
```
{
    "attendees": [
        "John - PM",
        "Sarah - Dev",
        "Raj - QA"
    ],
    "date": "2025-08-26",
    "decisions": [
        "Use Flask for API.",
        "Deadline 30 Sep."
    ]
}
```

## Testing

### Using Postman
Start the API:
```
python3 run.py
```
(default: http://127.0.0.1:5000)
Import the provided postman_collection.json into Postman.
Run Summarize Text and Extract JSON Data requests.
