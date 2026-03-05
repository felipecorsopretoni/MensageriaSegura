# 🔒 MensageriaSegura

Sistema de mensagens com **criptografia simétrica**, autenticação de usuários e armazenamento seguro de histórico de conversas.

---

## 📋 Sobre o Projeto

O MensageriaSegura é uma aplicação backend que permite a troca de mensagens entre usuários de forma segura. Todas as mensagens são criptografadas antes de serem armazenadas, garantindo que apenas os destinatários autorizados possam lê-las.

---

## ✨ Funcionalidades

- 🔐 **Autenticação de usuários** — cadastro e login seguro
- 💬 **Envio de mensagens** — comunicação entre usuários cadastrados
- 🔒 **Criptografia simétrica** — mensagens criptografadas antes do armazenamento
- 📜 **Histórico de mensagens** — armazenamento e consulta de conversas anteriores

---

## 🛠️ Tecnologias Utilizadas

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-47A248?style=for-the-badge&logo=mongodb&logoColor=white)

| Tecnologia | Uso |
|------------|-----|
| Python | Linguagem principal |
| PyMongo | Conexão e operações com MongoDB |
| MongoDB | Banco de dados para usuários e mensagens |
| Cryptography (Fernet) | Criptografia simétrica das mensagens |

---

## 📁 Estrutura do Projeto

```
MensageriaSegura/
├── banco/
│   └── conexao.py        # Conexão com o MongoDB via PyMongo
├── criptografia/
│   └── simetrica.py      # Lógica de criptografia simétrica
├── modelos/
│   ├── usuarios.py       # Modelo de usuário
│   └── mensagem.py       # Modelo de mensagem
├── main.py               # Ponto de entrada da aplicação
├── .env                  # Variáveis de ambiente (não versionado)
└── .gitignore
```

---

## ⚙️ Como Rodar o Projeto

### Pré-requisitos
- Python 3.8+
- MongoDB rodando localmente ou URI de conexão

### 1. Clone o repositório
```bash
git clone https://github.com/felipecorsopretoni/MensageriaSegura.git
cd MensageriaSegura
```

### 2. Instale as dependências
```bash
pip install -r requirements.txt
```

### 3. Configure o `.env`
Crie um arquivo `.env` na raiz com as seguintes variáveis:
```env
MONGO_URI=mongodb://localhost:27017
DB_NAME=mensageria
SECRET_KEY=sua_chave_secreta_aqui
```

### 4. Execute
```bash
python main.py
```

---

## 🔐 Sobre a Criptografia

As mensagens são criptografadas utilizando **criptografia simétrica** antes de serem salvas no banco de dados. Isso garante que, mesmo com acesso direto ao banco, o conteúdo das mensagens não possa ser lido sem a chave correta.

---

## 👨‍💻 Autor

**Felipe Corso Pretoni**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/felipe-corso-pretoni)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/felipecorsopretoni)
