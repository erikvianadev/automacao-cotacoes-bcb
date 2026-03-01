# IMPORTAÇÕES
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.webdriver import WebDriver as Chrome
from webdriver_manager.chrome import ChromeDriverManager

# CONFIGURAÇÕES DE CAMINHO
# Define o caminho raiz do projeto para auxiliar na localização de drivers ou 
# logs se necessário
ROOT_PATH = Path(__file__).parent.parent

def make_chrome_browser(*options: str) -> Chrome:
    """
    Configura e inicializa uma instância do Google Chrome via Selenium.

    Esta função automatiza o download do ChromeDriver compatível com a versão
    do navegador instalada e permite a adição de argumentos de configuração 
    (como --headless, --disable-gpu, etc.).

    Args:
    *options (str): Argumentos variáveis para configurar o comportamento
    do Chrome.
    Exemplo: '--headless', '--start-maximized'.

    Returns:
        Chrome: Uma instância ativa do WebDriver do Chrome pronta para uso.
    """
    
    # Inicializa o objeto de opções do Chrome
    chrome_options = Options()

    # Adiciona argumentos personalizados passados na chamada da função
    if options:
        for option in options:
            chrome_options.add_argument(option)

    # Gerencia automaticamente a instalação e atualização do ChromeDriver
    service = Service(ChromeDriverManager().install())
    
    # Cria a instância do navegador com o serviço e as opções configuradas
    browser = webdriver.Chrome(
        service=service,
        options=chrome_options
    )

    return browser

if __name__ == '__main__':
    # Bloco de teste: Inicializa o navegador em modo padrão para validar a 
    # configuração
    browser = make_chrome_browser()
    
    # Exemplo de uso: navegar para o Google para testar se abriu corretamente
    # browser.get("https://www.google.com")
    # browser.quit()