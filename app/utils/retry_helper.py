import re
import json
import time
import logging
from app.config import Config

log = logging.getLogger("retry_helper")

def call_with_retry(func, retries=Config.MAX_RETRIES, base_delay=Config.RETRY_BASE_DELAY):
    """Execute a function with retry + exponential backoff."""
    for attempt in range(retries):
        try:
            return func()
        except Exception as err:
            if attempt == retries - 1:
                raise
            delay = base_delay ** attempt
            log.warning(f"Attempt {attempt+1} failed: {err}. Retrying in {delay}s...")
            time.sleep(delay)

def parse_json_output(raw_text: str):
    """Clean Gemini output and return JSON if valid."""
    # Remove markdown fences if present
    cleaned = re.sub(r"^```json\s*|\s*```$", "", raw_text.strip(), flags=re.DOTALL)
    try:
        return json.loads(cleaned)
    except Exception:
        return None
