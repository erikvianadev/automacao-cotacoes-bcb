from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

TIME_TO_WAIT = 10


class BancoCentralScraper:
    """
    Scraper profissional para cotações do Banco Central
    """

    URL = "https://www.bcb.gov.br/"

    XPATHS = {
        "usd": '//cotacao/table[1]//td[2]/span',
        "eur": '//cotacao/table[2]//td[2]/span',
    }

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, TIME_TO_WAIT)

    def entrar_no_site(self) -> None:
        self.driver.get(self.URL)

    def _get_valor(self, moeda: str) -> float:
        element = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, self.XPATHS[moeda])
            )
        )

        return float(element.text.replace(",", "."))

    def get_cotacoes(self) -> dict[str, float]:
        return {
            "usd": self._get_valor("usd"),
            "eur": self._get_valor("eur"),
        }