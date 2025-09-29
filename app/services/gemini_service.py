import google.generativeai as genai
from app.config import Config
from app.utils.retry_helper import call_with_retry, parse_json_output

genai.configure(api_key=Config.GEMINI_API_KEY)

def summarize_text(text: str):
    def _task():
        model = genai.GenerativeModel("gemini-2.5-flash")
        response = model.generate_content(f"Summarize briefly in 2-3 sentences:\n{text}")
        return response.text
    return call_with_retry(_task)

def extract_json(text: str):
    def _task():
        model = genai.GenerativeModel("gemini-2.5-flash")
        prompt = f"""
        From the following text, produce a JSON object with these fields:
        {{
            "date": "YYYY-MM-DD or null",
            "attendees": ["Name - Role"],
            "decisions": ["decision text"]
        }}

        Text: {text}
        """
        response = model.generate_content(prompt)
        return response.text

    raw = call_with_retry(_task)
    structured = parse_json_output(raw)
    return structured if structured else {"extracted_data": raw}
