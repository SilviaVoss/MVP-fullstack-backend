# 🔧 Bookmark API - Backend

## Descrição

API REST desenvolvida em Flask para gerenciamento de livros e bookmarks. Oferece endpoints completos para gerenciamento de livros e sistema de comentários com páginas específicas, incluindo documentação interativa via OpenAPI/Swagger.

## 🚀 Funcionalidades

### 📚 **Gestão de Livros**
- ✅ Listar todos os livros cadastrados
- ✅ Buscar livro específico por título
- ✅ Cadastrar novo livro (título, autor, editora, ano)
- ✅ Remover livro (com cascade de bookmarks)
- ✅ Validação de dados e tratamento de duplicatas

### 🔖 **Sistema de Bookmarks**
- ✅ Adicionar comentários com página específica
- ✅ Listar bookmarks por livro
- ✅ Remover bookmarks individuais
- ✅ Relacionamento automático livro-bookmark

### 📊 **Recursos Adicionais**
- ✅ Documentação interativa (Swagger/OpenAPI)
- ✅ Logs detalhados de operações
- ✅ CORS habilitado para frontend
- ✅ Banco de dados SQLite automático
- ✅ Validação com Pydantic schemas

## 🛠️ Tecnologias

### **Core Framework**
- **Flask** - Framework web minimalista
- **Flask-OpenAPI3** - Documentação automática da API
- **Flask-CORS** - Cross-Origin Resource Sharing
- **Werkzeug** - Utilitários WSGI

### **Banco de Dados**
- **SQLAlchemy** - ORM Python
- **SQLAlchemy-Utils** - Utilitários para banco
- **SQLite** - Banco de dados leve e local

### **Validação e Schemas**
- **Pydantic** - Validação de dados
- **Typing Extensions** - Suporte a tipos

## 📁 Estrutura do Projeto

```
MVP_Back/
├── app.py                 # Aplicação principal e endpoints
├── logger.py              # Configuração de logs
├── requirements.txt       # Dependências Python
├── README.md             # Documentação
├── model/                # 📁 Modelos do banco
│   ├── __init__.py       # Configuração do banco
│   ├── base.py           # Classe base SQLAlchemy
│   ├── livro.py          # Modelo Livro
│   └── bookmark.py       # Modelo Bookmark
└── schemas/              # 📁 Schemas Pydantic
    ├── __init__.py       # Imports dos schemas
    ├── livro.py          # Schemas de Livro
    ├── bookmark.py       # Schemas de Bookmark
    └── error.py          # Schema de Erro
```

## ⚙️ Como Executar

### Pré-requisitos
- **Python** instalado
- **pip** (gerenciador de pacotes Python)

### Instalação e Execução

1. **Clone/baixe** o projeto
2. **Navegue** até a pasta do backend:
   ```bash
   cd MVP_Back
   ```

3. **Crie e ative** o ambiente virtual:
   ```bash
   # Windows
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   
   # Linux/Mac
   python3 -m venv venv
   source venv/bin/activate
   ```

4. **Instale** as dependências:
   ```bash
   pip install -r requirements.txt
   ```

5. **Execute** a aplicação:
   ```bash
   python app.py
   ```

6. **Acesse** a API:
   - **API Base:** `http://localhost:5000`
   - **Documentação:** `http://localhost:5000/openapi`
   - **Swagger UI:** Interface interativa para testar endpoints

## 🌐 Endpoints da API

### 📖 **Livros**

| Método | Endpoint | Descrição | Parâmetros |
|--------|----------|-----------|------------|
| `GET` | `/livros` | Lista todos os livros | - |
| `GET` | `/livro` | Busca livro por título | `titulo` (query) |
| `POST` | `/livro` | Cadastra novo livro | Form data |
| `DELETE` | `/livro` | Remove livro | `titulo` (query) |

### 🔖 **Bookmarks**

| Método | Endpoint | Descrição | Parâmetros |
|--------|----------|-----------|------------|
| `POST` | `/bookmark` | Adiciona bookmark | Form data |
| `DELETE` | `/bookmark` | Remove bookmark | `id` (query) |

### 📚 **Documentação**

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| `GET` | `/` | Redireciona para documentação |
| `GET` | `/openapi` | Interface Swagger interativa |

## 📋 Schemas de Dados

### **Livro (Entrada)**
```json
{
  "titulo": "string",
  "autoria": "string",
  "editora": "string" (opcional),
  "ano": number (opcional)
}
```

### **Livro (Resposta Completa)**
```json
{
  "id": number,
  "titulo": "string",
  "autoria": "string", 
  "editora": "string",
  "ano": number,
  "total_bookmarks": number,
  "bookmarks": [
    {
      "id": number,
      "pagina": number,
      "texto": "string"
    }
  ]
}
```

### **Bookmark**
```json
{
  "livro_id": number,
  "pagina": number,
  "texto": "string"
}
```

### **Resposta de Erro**
```json
{
  "message": "string"
}
```

## 🗄️ Modelo do Banco de Dados

### **Tabela: livro**
- `id` (INTEGER, PK, AUTO_INCREMENT)
- `titulo` (STRING, NOT NULL, UNIQUE)
- `autoria` (STRING, NOT NULL)
- `editora` (STRING, NULLABLE)
- `ano` (INTEGER, NULLABLE)
- `data_insercao` (DATETIME, DEFAULT NOW)

### **Tabela: bookmark**
- `id` (INTEGER, PK, AUTO_INCREMENT)
- `texto` (STRING, NOT NULL)
- `pagina` (INTEGER, NOT NULL)
- `livro` (INTEGER, FK → livro.id, NOT NULL)
- `data_insercao` (DATETIME, DEFAULT NOW)

### **Relacionamentos**
- **Livro ↔ Bookmarks:** 1:N com cascade delete
- **Bookmark → Livro:** N:1 obrigatório

## 🔧 Recursos Técnicos

### **Validação de Dados**
- **Pydantic schemas** para entrada e saída
- **Validação automática** de tipos e campos obrigatórios
- **Tratamento de erros** com códigos HTTP apropriados

### **Tratamento de Erros**
- **409 Conflict:** Livro com título já existente
- **404 Not Found:** Recurso não encontrado
- **400 Bad Request:** Dados inválidos
- **500 Internal Server Error:** Erros do servidor

### **Logs**
- **Logs detalhados** de todas as operações
- **Rotação automática** de arquivos de log
- **Níveis diferenciados** (DEBUG, INFO, WARNING, ERROR)

### **Segurança**
- **CORS configurado** para requisições do frontend
- **Validação rigorosa** de entrada
- **SQL Injection** prevenido pelo ORM

## 🧪 Testando a API

### **Via Swagger (Recomendado)**
1. Acesse `http://localhost:5000/openapi`
2. Expanda os endpoints desejados
3. Clique em "Try it out"
4. Preencha os parâmetros
5. Execute e visualize a resposta

### **Via Frontend**
O backend está configurado para funcionar com o frontend na pasta `MVP_Front`.

### **Banco de Dados**
- **Criação automática** do banco e tabelas
- **Migrações** via SQLAlchemy
- **Dados persistem** entre execuções

## 📄 Licença

Este projeto é parte de um MVP acadêmico para a disciplina Desenvolvimento Full Stack Básico da pós gradução Engenharia de Software da PUC-RJ.

## 👨‍💻 Desenvolvimento

**Versão:** 1.0.0  
**Última atualização:** Setembro 2025
**Desenvolvido por:** Sílvia Maria Voss Rodrigues

---

*API desenvolvida seguindo princípios REST e melhores práticas de desenvolvimento Python.*