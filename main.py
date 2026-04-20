from api.rawg_client import fetch_games
from scraper.stem_scraper import scrape_steam_prices
from utils.logger import setup_logger
from utils.helpers import clean_price, normalize_name
from utils.config import DEFAULT_API_PAGES, CSV_PATH

import csv
import os

logger = setup_logger()


# -------------------------------
# 🔹 SAVE CSV
# -------------------------------
def save_csv(data):
    if not data:
        logger.warning("No data to save.")
        return

    os.makedirs(os.path.dirname(CSV_PATH), exist_ok=True)

    try:
        with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=data[0].keys())
            writer.writeheader()
            writer.writerows(data)

        logger.info(f"CSV saved at {CSV_PATH}")

    except Exception as e:
        logger.error(f"Error saving CSV: {e}")


# -------------------------------
# 🔹 MERGE DATA
# -------------------------------
def merge_data(api_data, steam_data):
    steam_lookup = {
        normalize_name(game["name"]): game
        for game in steam_data
    }

    merged = []

    for game in api_data:
        name = game.get("name", "")
        normalized = normalize_name(name)

        steam_info = steam_lookup.get(normalized, {})

        merged.append({
            "name": name,
            "rating": game.get("rating"),
            "released": game.get("released"),
            "genres": ", ".join([g["name"] for g in game.get("genres", [])]),
            "steam_price": clean_price(steam_info.get("price", "0"))
        })

    return merged


# -------------------------------
# 🔹 MAIN PIPELINE
# -------------------------------
def run(api_pages=DEFAULT_API_PAGES):
    logger.info("Starting Game Data Pipeline...")

    # 🔹 Step 1: Fetch API Data
    all_api_data = []

    try:
        for page in range(1, api_pages + 1):
            logger.info(f"Fetching RAWG API page {page}")
            games = fetch_games(page)
            all_api_data.extend(games)

        logger.info(f"Fetched {len(all_api_data)} games from API")

    except Exception as e:
        logger.error(f"API error: {e}")
        return

    # 🔹 Step 2: Scrape Steam Data
    try:
        logger.info("Scraping Steam data using Selenium...")
        steam_data = scrape_steam_prices()
        logger.info(f"Scraped {len(steam_data)} Steam entries")

    except Exception as e:
        logger.error(f"Selenium error: {e}")
        steam_data = []

    # 🔹 Step 3: Merge
    merged_data = merge_data(all_api_data, steam_data)

    if not merged_data:
        logger.error("No merged data. Exiting.")
        return

    logger.info(f"Merged dataset size: {len(merged_data)}")

    # 🔹 Step 4: Save CSV
    save_csv(merged_data)

    logger.info("Pipeline completed successfully!")


# -------------------------------
# 🔹 ENTRY POINT
# -------------------------------
if __name__ == "__main__":
    run()