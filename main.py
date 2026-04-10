from modules.browsers import make_chrome_browser
from modules.scraper import BancoCentralScraper


def executar():
    driver = make_chrome_browser("--headless")

    try:
        scraper = BancoCentralScraper(driver)
        scraper.entrar_no_site()

        data = scraper.get_cotacoes()

        print(data)

    finally:
        driver.quit()


if __name__ == "__main__":
    executar()