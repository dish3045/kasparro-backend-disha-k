import requests
from tenacity import retry, wait_exponential, stop_after_attempt
from core.config import settings
from core.logging import logger

@retry(wait=wait_exponential(min=1, max=10), stop=stop_after_attempt(5))
def fetch_api_data(session, cursor=None):
    headers = {"Authorization": f"Bearer {settings.API_KEY}"}
    params = {"cursor": cursor}
    r = requests.get(settings.API_SOURCE_URL, headers=headers, params=params)
    r.raise_for_status()
    data = r.json()
    logger.info("Fetched API data")
    return data.get("records", []), data.get("next_cursor")
