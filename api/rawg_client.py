import requests
from utils.config import RAWG_API_KEY, RAWG_BASE_URL


def fetch_games(page=1):
    params = {
        "key": RAWG_API_KEY,
        "page": page,
        "page_size": 20
    }

    response = requests.get(RAWG_BASE_URL, params=params)

    if response.status_code != 200:
        raise Exception(f"API request failed: {response.status_code}")

    return response.json().get("results", [])