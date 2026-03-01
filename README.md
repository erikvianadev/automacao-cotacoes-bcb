# Automação de Cotações - Banco Central do Brasil

Este projeto é uma ferramenta de **Engenharia de Dados** que automatiza a coleta diária das cotações de moedas estrangeiras (Dólar e Euro) diretamente do site oficial do Banco Central. Os dados são extraídos via Web Scraping e armazenados em um banco de dados local para consultas futuras.

## Funcionalidades

- **Extração Automática**: Utiliza Selenium para navegar e capturar valores em tempo real.
- **Armazenamento Seguro**: Persistência de dados em SQLite com tratamento para duplicidade.
- **Arquitetura Modular**: Código organizado em módulos de responsabilidade única (Browser, Scraper, Database).
- **Modo Headless**: Configurado para rodar em segundo plano, sem interromper o usuário.

## Tecnologias Utilizadas

- [Python 3.13](https://www.python.org/)
- [Selenium](https://www.selenium.dev/) - Automação de navegador.
- [SQLite](https://www.sqlite.org/) - Banco de dados relacional leve.
- [WebDriver Manager](https://pypi.org/project/webdriver-manager/) - Gerenciamento automático de drivers.

## Estrutura do Projeto

```text
PROJETO_AUTOMACAO/
├── main.py             # Arquivo principal do fluxo
├── modules/            # Pasta contendo a lógica do sistema
│   ├── browsers.py     # Configuração do WebDriver
│   ├── database.py     # Comandos SQL e gestão do SQLite
│   └── scraper.py      # Lógica de captura (Web Scraping)
├── data/               # Pasta onde o banco de dados é gerado
├── requirements.txt    # Lista de dependências do projeto
└── .gitignore          # Arquivos ignorados pelo Git (venv, db, etc)