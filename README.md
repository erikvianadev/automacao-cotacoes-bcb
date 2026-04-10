# 💱 Automação de Cotações - Banco Central

API profissional para coleta automática das cotações de moedas (USD e EUR) diretamente do site do Banco Central utilizando Selenium, Django REST Framework e cache inteligente.

---

# 🚀 Features

* Scraper com Selenium
* API REST com Django REST Framework
* Cache para alta performance
* Histórico de cotações
* Service Layer (arquitetura profissional)
* Frontend simples consumindo API
* Estrutura preparada para Docker
* Código desacoplado e escalável

---

# 🧱 Arquitetura

```
Frontend → Django API → Service Layer → Scraper Selenium
                              ↓
                           Cache
                              ↓
                           Database
```

---

# 📂 Estrutura do Projeto

```
automacao-cotacoes-bcb/
│
├── cotacoes/
│   ├── services/
│   ├── views.py
│   ├── models.py
│   └── serializers.py
│
├── modules/
│   ├── scraper.py
│   ├── browsers.py
│
├── frontend/
│   ├── index.html
│   ├── app.js
│   └── styles.css
│
├── manage.py
└── README.md
```

---

# ⚙️ Instalação

Clone o projeto

```
git clone https://github.com/erikvianadev/automacao-cotacoes-bcb
```

Entre na pasta

```
cd automacao-cotacoes-bcb
```

Crie o ambiente virtual

```
python -m venv venv
```

Ative

Windows:

```
venv\Scripts\activate
```

Linux / Mac:

```
source venv/bin/activate
```

Instale dependências

```
pip install -r requirements.txt
```

---

# 🧪 Rodando o projeto

Migrar banco

```
python manage.py migrate
```

Rodar servidor

```
python manage.py runserver
```

---

# 🌐 Endpoints

### Buscar cotações atuais

```
GET /api/cotacoes/
```

Resposta

```json
{
  "usd": 5.42,
  "eur": 5.91
}
```

---

### Histórico

```
GET /api/historico/
```

---

### Filtrar por moeda

```
GET /api/historico?moeda=USD
```

---

### Última cotação

```
GET /api/ultima/
```

---

# ⚡ Cache

As cotações são armazenadas em cache por 5 minutos para evitar múltiplas execuções do Selenium.

Isso melhora drasticamente a performance da API.

---

# 🖥️ Frontend

Abra:

```
frontend/index.html
```

O frontend consome diretamente a API.

---

# 🛠️ Tecnologias

* Python
* Django
* Django REST Framework
* Selenium
* WebDriver Manager
* SQLite
* JavaScript
* HTML/CSS

---

# 🎯 Roadmap

* [x] Redis cache
* [x] Worker automático
* [x] Docker
* [x] Swagger docs
* [x] Testes automatizados
* [x] Deploy

---

# 👨‍💻 Autor

Erik Viana

GitHub:
https://github.com/erikvianadev

---

# 📄 Licença

MIT
