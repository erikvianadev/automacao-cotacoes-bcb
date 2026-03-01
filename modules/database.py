import sqlite3
import datetime
from pathlib import Path

# CONFIGURAÇÕES DE CAMINHOS E CONSTANTES 
# Define o caminho raiz do projeto (um nível acima da pasta atual)
ROOT_FILE = Path(__file__).parent.parent
# Nome do arquivo de banco de dados SQLite
DB_NAME = 'db_cotacoes_atuais.sqlite3'
# Pasta onde o banco de dados será armazenado
DB_DIR = ROOT_FILE / 'data'
# Caminho completo para o arquivo do banco
DB_FILE = DB_DIR / DB_NAME

# Garante que a pasta 'data' exista, se não existir
# ela será criada automaticamente
DB_DIR.mkdir(exist_ok=True)

# Nome da tabela que armazenará os dados históricos
TABLE_NAME = 'historico_moedas'

def criar_banco():
    """
    Cria o arquivo de banco de dados e a tabela principal caso não existam.
    
    A tabela 'historico_moedas' contém:
    - id: Chave primária autoincrementada.
    - nome_moeda: Texto representando a moeda (ex: USD, EUR).
    - valor: O valor da cotação.
    - data_coleta: Data/hora do registro 
    (padrão do sistema ou string formatada).
    """
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()

    # Executa o comando SQL para criação da tabela
    cursor.execute(
        f'CREATE TABLE IF NOT EXISTS {TABLE_NAME} ('
        'id INTEGER PRIMARY KEY AUTOINCREMENT, ' 
        'nome_moeda TEXT NOT NULL, '
        'valor REAL NOT NULL, '
        'data_coleta TEXT'
        ')'
    )

    cursor.close()
    connection.close()
    print(f'Banco de dados verificado/criado em: {DB_FILE}')

def inserir_moeda(nome: str, valor: float):
    """
    Insere um novo registro de cotação no banco de dados.

    Args:
        nome (str): O nome ou sigla da moeda (ex: 'USD').
        valor (float): O valor da cotação capturado pelo scraper.
    """
    # Formata a data atual para o padrão brasileiro DD/MM/AAAA
    data_hoje = datetime.date.today().strftime("%d/%m/%Y")
    
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()

    # Comando SQL utilizando placeholders (?) para evitar SQL Injection
    sql = f'INSERT INTO {TABLE_NAME} (nome_moeda, valor, data_coleta) VALUES (?, ?, ?)'

    cursor.execute(sql, (nome, valor, data_hoje))
    connection.commit() # Salva as alterações no banco

    cursor.close()
    connection.close()

def limpar_banco():
    """
    Remove todos os registros da tabela de cotações e reinicia o contador do ID.
    CUIDADO: Esta operação é irreversível.
    """
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()

    # Deleta todos os dados da tabela
    cursor.execute(f'DELETE FROM {TABLE_NAME}')
    
    # Reinicia o contador de AUTOINCREMENT do SQLite para que o próximo ID seja 1
    cursor.execute(f'DELETE FROM sqlite_sequence WHERE name="{TABLE_NAME}"')

    connection.commit()
    cursor.close()
    connection.close()
    print(f'Banco de dados "{DB_NAME}" limpo com sucesso.')

if __name__ == '__main__':
    # Bloco de teste: executa apenas se rodar este arquivo diretamente
    criar_banco()
    inserir_moeda('USD')