# IMPORTAÇÕES
# Importa as ferramentas configuradas nos módulos internos
from modules.browsers import make_chrome_browser
from modules.database import criar_banco, inserir_moeda
from modules.scraper import BancoCentralScraper

def automaçao_completa(driver):
    """
    Executa o fluxo completo da automação:
    1. Prepara o banco de dados.
    2. Inicializa o scraper no site alvo.
    3. Captura as cotações (Dólar e Euro).
    4. Persiste os dados capturados no banco de dados SQLite.
    
    Args:
        driver (Chrome): A instância do navegador vinda do make_chrome_browser.
    """
    try:
        # Garante que a estrutura do banco de dados (tabela) existe
        criar_banco()
        
        # Instancia a classe de scraping passando o navegador
        bcs = BancoCentralScraper(driver=driver)
        
        print("Acessando o site do Banco Central...")
        bcs.entrar_no_site()
        
        # Realiza a captura dos dados
        print("Extraindo cotações atuais...")
        valor_dolar = bcs.cotacao_dolar()
        valor_euro = bcs.cotacao_euro()

        # Salva os resultados no banco de dados
        print(f"Salvando USD: {valor_dolar} e EUR: {valor_euro}")
        inserir_moeda('USD', valor_dolar)
        inserir_moeda('EUR', valor_euro)
        
        print("Automação finalizada com sucesso!")
        
    except Exception as e:
        print(f"Ocorreu um erro durante a execução: {e}")
    finally:
        # Garante que o navegador seja fechado mesmo se houver erro
        driver.quit()
        print("Navegador encerrado.")

# --- PONTO DE ENTRADA (EXECUÇÃO) ---
if __name__ == '__main__':
    # Configuração: '--headless' roda o navegador em segundo plano (sem janela)
    # Remova '--headless' se quiser ver o robô agindo na tela.
    options = '--headless' 
    
    # Inicializa o driver do Chrome
    chrome_driver = make_chrome_browser(options)
    
    # Inicia o processo principal
    automaçao_completa(driver=chrome_driver)