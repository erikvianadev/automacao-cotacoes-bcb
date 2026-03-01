# IMPORTAÇÕES
from time import sleep
from .browsers import make_chrome_browser
from .browsers import Chrome
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

# Configuração de tempo global para esperas e pausas
TIME_TO_WAIT = 5 

class BancoCentralScraper:
    """
    Responsável por realizar o Web Scraping no site do Banco Central do Brasil.
    
    Esta classe encapsula toda a lógica de navegação via Selenium para localizar,
    aguardar e extrair os dados de câmbio atualizados da página inicial do BCB.
    """
    
    def __init__(self, driver: Chrome):
        """
        Inicializa o scraper com um driver configurado.
        
        Args:
        driver (Chrome): Instância do Selenium WebDriver vinda do módulo browsers.
        """
        self.driver = driver
        self.wait = WebDriverWait(self.driver, TIME_TO_WAIT)
        self.url = 'https://www.bcb.gov.br/'
    
    def entrar_no_site(self):
        """
        Navega até a URL principal do Banco Central.
        
        Deve ser chamado antes de qualquer tentativa de extração de dados.
        """
        self.driver.get(self.url)
        # Pausa curta para garantir que o carregamento inicial de scripts ocorra
        sleep(1)
    
    def cotacao_dolar(self) -> float:
        """
        Captura a cotação atual de venda do Dólar Comercial.

        Localiza o elemento via XPATH na tabela de moedas da home, 
        trata a string removendo vírgulas e converte para ponto.

        Returns:
            float: O valor numérico do Dólar (ex: 5.24).
        """
        element = self.wait.until(
            EC.presence_of_element_located(
                (
                    By.XPATH, '//*[@id="home"]/div/div[1]/div[1]/div/'
                    'cotacao/table[1]/tbody/tr[1]/td[2]/span'
                    )
            )
        )
        
        # Converte o texto '5,2435' em '5.2435' e depois para número real (float)
        valor_limpo = float(element.text.replace(',', '.'))
        return valor_limpo
    
    def cotacao_euro(self) -> float:
        """
        Captura a cotação atual de venda do Euro Comercial.

        Localiza o elemento via XPATH na tabela de moedas da home.

        Returns:
            float: O valor numérico do Euro.
        """
        element = self.wait.until(
            EC.presence_of_element_located(
                (
                    By.XPATH, '//*[@id="home"]/div/div[1]/div[1]/div/'
                    'cotacao/table[2]/tbody/tr[1]/td[2]/span'
                    )
            )
        )
        
        valor_limpo = float(element.text.replace(',', '.'))
        return valor_limpo

# --- BLOCO DE TESTES ---
if __name__ == '__main__':
    # Configuração para teste local dentro do módulo
    options = '--headless'  # Executa sem abrir a janela do navegador
    driver = make_chrome_browser(options)
    
    try:
        bc = BancoCentralScraper(driver=driver)
        bc.entrar_no_site()
        print(f"Dólar capturado: {bc.cotacao_dolar()}")
        print(f"Euro capturado: {bc.cotacao_euro()}")
    finally:
        # Garante o fechamento do navegador após o teste
        driver.quit()