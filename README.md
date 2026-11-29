# estoque-api

> Sistema Profissional de Gerenciamento de Estoque — Projeto de Portfólio

## Descrição

API RESTful desenvolvida em Python com FastAPI para controle de estoque, movimentações, pedidos e usuários com controle de acesso por papéis (RBAC).

Desenvolvido com foco em qualidade de código, segurança, testabilidade e boas práticas de engenharia de software.

---

## Tecnologias

- **Python 3.12+**
- **FastAPI** — framework web moderno e de alta performance
- **PostgreSQL** — banco de dados relacional
- **SQLAlchemy 2** — ORM com suporte a queries tipadas
- **Alembic** — migrations de banco de dados
- **Pydantic v2** — validação de dados e configuração
- **JWT** — autenticação stateless
- **bcrypt** — hash seguro de senhas
- **pytest** — testes automatizados
- **Docker + Docker Compose** — ambiente reproduzível
- **GitHub Actions** — integração contínua (CI)

---

## Como executar (instruções completas serão adicionadas na Etapa 9)

### Pré-requisitos

- Python 3.12+
- Docker e Docker Compose
- Git

### Instalação

```bash
# Clone o repositório
git clone <url-do-repositorio>
cd estoque-api

# Copie e configure as variáveis de ambiente
cp .env.example .env
# Edite o .env com suas credenciais locais

# Crie o ambiente virtual e instale as dependências
python -m venv .venv
source .venv/Scripts/activate   # Windows (bash)
pip install -e ".[dev]"
```

---

## Status do Projeto

🚧 Em desenvolvimento ativo — Etapa 2 de 9

---

## Estrutura

Documentação da estrutura e arquitetura disponível em `docs/` (a ser criada).

---

## Licença

Projeto de portfólio educacional. Sem licença de uso comercial definida.
