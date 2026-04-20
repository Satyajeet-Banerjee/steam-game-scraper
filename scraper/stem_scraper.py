from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from utils.config import STEAM_SEARCH_URL
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


def setup_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    return driver


def scrape_steam_prices():
    driver = setup_driver()
    driver.get(STEAM_SEARCH_URL)

    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "search_result_row"))
    )

    # 🔥 Scroll to load more data
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(3)

    games = driver.find_elements(By.CLASS_NAME, "search_result_row")

    data = []

    for game in games[:25]:
        try:
            name = game.find_element(By.CLASS_NAME, "title").text

            try:
                price = game.find_element(By.CLASS_NAME, "discount_final_price").text
            except:
                price = "Free"

            try:
                discount = game.find_element(By.CLASS_NAME, "discount_pct").text
            except:
                discount = "0%"

            data.append({
                "name": name,
                "price": price,
                "discount": discount
            })

        except:
            continue

    driver.quit()
    return data