from pathlib import Path
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.webdriver import WebDriver as Chrome
from webdriver_manager.chrome import ChromeDriverManager


ROOT_PATH = Path(__file__).parent.parent


def make_chrome_browser(*options: str) -> Chrome:
    chrome_options = Options()

    # opções padrão profissionais
    default_options = [
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--disable-dev-shm-usage",
        "--disable-blink-features=AutomationControlled",
        "--window-size=1920,1080",
    ]

    for opt in default_options:
        chrome_options.add_argument(opt)

    # opções customizadas
    for option in options:
        chrome_options.add_argument(option)

    # user agent (evita bloqueio)
    chrome_options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
        " AppleWebKit/537.36 (KHTML, like Gecko)"
        " Chrome/120.0.0.0 Safari/537.36"
    )

    service = Service(ChromeDriverManager().install())

    browser = webdriver.Chrome(
        service=service,
        options=chrome_options
    )

    return browser