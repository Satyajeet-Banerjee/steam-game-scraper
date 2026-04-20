# utils/helpers.py

import re

# -------------------------------
# 🔹 TEXT UTILITIES
# -------------------------------

def normalize_name(name: str) -> str:
    """Normalize names for matching"""
    return name.lower().strip() if name else ""


def normalize_whitespace(text: str) -> str:
    """Remove extra spaces and newlines"""
    return re.sub(r"\s+", " ", text).strip() if text else ""


# -------------------------------
# 🔹 NUMBER UTILITIES
# -------------------------------

def clean_number(value: str) -> int:
    """Convert '1,234' → 1234"""
    if not value:
        return 0
    return int(value.replace(",", "").strip())


def safe_int(value) -> int:
    """Safely convert to int"""
    try:
        return int(value)
    except:
        return 0


# -------------------------------
# 🔹 PRICE UTILITIES
# -------------------------------

def clean_price(price: str) -> float:
    """Convert '$19.99' → 19.99"""
    if not price or price.lower() == "free":
        return 0.0

    price = re.sub(r"[^\d.]", "", price)
    return float(price) if price else 0.0


# -------------------------------
# 🔹 HTML SAFETY
# -------------------------------

def safe_extract_text(element) -> str:
    """Safely extract text from BeautifulSoup element"""
    return element.text.strip() if element else ""