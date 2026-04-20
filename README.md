🎮 Steam Price Tracker (Selenium Automation)
A Python-based web automation project that uses Selenium to search and extract game-related data from Steam. The project demonstrates browser automation, web scraping, and structured Python project design.

🚀 Features


🔍 Automates Steam search functionality


📊 Extracts game details dynamically from web pages


⚡ Built using Selenium WebDriver


🧩 Modular project structure (clean separation of logic)


🔐 Environment-based configuration support


🖥️ Can run in headless mode (optional)



🛠️ Tech Stack


Python 3.x


Selenium


WebDriver Manager


Python-dotenv (for environment variables)


Chrome WebDriver



📁 Project Structure
steam-price-tracker/│├── main.py├── .gitignore├── .env├── requirements.txt│├── utils/│   └── config.py│├── scraper/│   └── steam_scraper.py│└── drivers/ (optional)

⚙️ Setup Instructions
1. Clone the repository
git clone https://github.com/Satyajeet-Banerjee/steam-game-scraper

2. Create virtual environment (recommended)
python -m venv venv
Activate it:
Windows:
venv\Scripts\activate
Mac/Linux:
source venv/bin/activate

3. Install dependencies
pip install -r requirements.txt
If you don’t have requirements.txt, create it:
pip freeze > requirements.txt

4. Setup environment variables
Create a .env file:
STEAM_SEARCH_URL=https://store.steampowered.com/search/

5. Run the project
python main.py

