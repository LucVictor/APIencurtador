# 🔗 Encurtador de URLs com FastAPI

Um projeto simples de **encurtador de URLs** desenvolvido em **FastAPI** com **SQLModel** e **SQLite**.  
Ele permite gerar URLs curtas únicas e redirecionar automaticamente para o endereço original.

---

## 🚀 Funcionalidades

- 🔒 Geração de URLs curtas únicas com caracteres aleatórios.  
- 🔁 Redirecionamento automático para a URL original.  
- 🗄️ Persistência de dados em banco SQLite.  
- 🌐 Suporte a CORS para integração com frontend (ex: React, Vue, etc).  

---

## 🧩 Estrutura do Projeto

```
.
├── main.py                # Código principal da API
├── database.db            # Banco de dados SQLite (gerado automaticamente)
├── requirements.txt       # Dependências do projeto
└── README.md              # Este arquivo
```

---

## ⚙️ Tecnologias Utilizadas

- FastAPI
- SQLModel
- SQLite
- Uvicorn

---

## 🧱 Instalação e Execução

### 1️⃣ Clonar o repositório

```bash
git clone https://github.com/seu-usuario/encurtador-url-fastapi.git
cd encurtador-url-fastapi
```

### 2️⃣ Criar um ambiente virtual

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate   # Windows
```

### 3️⃣ Instalar as dependências

Crie um arquivo `requirements.txt` com o seguinte conteúdo:

```
fastapi
sqlmodel
uvicorn
```

Depois instale com:

```bash
pip install -r requirements.txt
```

### 4️⃣ Executar a aplicação

```bash
uvicorn main:app --reload
```

A API ficará disponível em:  
👉 [http://127.0.0.1:8000](http://127.0.0.1:8000)

---

## 🔍 Rotas da API

### `POST /gerar`

Gera uma nova URL encurtada.

#### Exemplo de requisição:
```json
{
  "url": "https://www.google.com"
}
```

#### Exemplo de resposta:
```json
"Ab3kP"
```

---

### `GET /{url_encurtada}`

Redireciona para a URL original.

#### Exemplo:

Acessar:
```
http://127.0.0.1:8000/Ab3kP
```

Redireciona automaticamente para:
```
https://www.google.com
```

---

## 🌍 Configuração de CORS

O projeto já está configurado para aceitar requisições vindas de:

```python
origins = [
    "http://127.0.0.1:5173",
    "http://localhost:5173"
]
```

Você pode alterar essa lista para incluir o domínio do seu frontend.

---

## 💡 Exemplo de Integração Frontend

```javascript
fetch("http://127.0.0.1:8000/gerar", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ url: "https://www.google.com" })
})
  .then(res => res.json())
  .then(data => console.log("URL encurtada:", data));
```

---

## 📜 Licença

Este projeto é distribuído sob a licença MIT.  
Sinta-se livre para usar e modificar como desejar.

