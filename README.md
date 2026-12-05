# Estoque API

API REST para gerenciamento de estoque, desenvolvida com Python, FastAPI e PostgreSQL.

O projeto tem como objetivo oferecer uma solução organizada, segura e escalável para controle de produtos, fornecedores, movimentações de estoque, ordens de saída e usuários.

**Status:** Em desenvolvimento — Etapa 4 de 9.

## Objetivo

Construir uma API de gerenciamento de estoque capaz de centralizar o cadastro de produtos, acompanhar movimentações, administrar fornecedores e registrar ordens de saída.

O projeto busca aplicar boas práticas de desenvolvimento backend, arquitetura em camadas, modelagem de dados, autenticação, integridade transacional e testes automatizados.

## Tecnologias

| Tecnologia | Finalidade |
|---|---|
| Python 3.12+ | Linguagem principal |
| FastAPI | Construção da API REST |
| PostgreSQL 16 | Banco de dados relacional |
| SQLAlchemy 2 | ORM e mapeamento das entidades |
| Alembic | Controle de versões e migrações do banco |
| Pydantic v2 | Validação de dados e configurações |
| JWT | Autenticação baseada em tokens |
| Docker Compose | Ambiente de desenvolvimento |
| Pytest | Testes automatizados |
| HTTPX | Cliente HTTP para testes |
| Ruff | Análise e padronização de código |
| MyPy | Verificação estática de tipos |

## Estrutura do projeto

```text
estoque-api/
├── .github/
├── alembic/
│   └── versions/
├── app/
│   ├── core/
│   │   ├── config.py
│   │   ├── exceptions.py
│   │   └── security.py
│   ├── database/
│   │   └── session.py
│   ├── dependencies/
│   │   └── auth.py
│   ├── models/
│   │   ├── base.py
│   │   ├── category.py
│   │   ├── order.py
│   │   ├── order_item.py
│   │   ├── product.py
│   │   ├── stock_movement.py
│   │   ├── supplier.py
│   │   └── user.py
│   ├── repositories/
│   ├── routes/
│   ├── schemas/
│   ├── services/
│   └── main.py
├── scripts/
├── tests/
│   ├── conftest.py
│   ├── test_auth.py
│   ├── test_categories.py
│   ├── test_orders.py
│   ├── test_products.py
│   ├── test_stock.py
│   └── test_suppliers.py
├── .env.example
├── .gitignore
├── alembic.ini
├── docker-compose.yml
├── Dockerfile
├── pyproject.toml
└── README.md
```

## Arquitetura

O projeto utiliza uma arquitetura em camadas para separar responsabilidades e facilitar manutenção, testes e evolução.

- **Core:** configurações, segurança e recursos centrais da aplicação.
- **Database:** conexão com o banco de dados e gerenciamento de sessões.
- **Dependencies:** dependências reutilizáveis, incluindo autenticação.
- **Models:** representação das entidades e relacionamentos do banco.
- **Repositories:** operações de acesso e persistência de dados.
- **Routes:** definição dos endpoints da API.
- **Schemas:** validação e estruturação dos dados de entrada e saída.
- **Services:** regras de negócio e operações da aplicação.

## Entidades principais

- **User:** usuários, credenciais e níveis de acesso.
- **Category:** categorias de produtos.
- **Supplier:** fornecedores.
- **Product:** produtos e informações de estoque.
- **StockMovement:** movimentações de entrada, saída e ajuste.
- **Order:** ordens de saída.
- **OrderItem:** itens associados às ordens.

## Configuração do ambiente

### Pré-requisitos

- Python 3.12 ou superior.
- Docker Desktop.
- Git.

### 1. Clonar o repositório

```cmd
git clone https://github.com/Otavio-Pimentel/estoque-api.git
cd estoque-api
```

### 2. Criar e ativar o ambiente virtual

```cmd
py -3.12 -m venv .venv
.venv\Scripts\activate
```

### 3. Instalar as dependências

Para instalar as dependências principais e as ferramentas de desenvolvimento:

```cmd
pip install -e ".[dev]"
```

### 4. Configurar as variáveis de ambiente

```cmd
copy .env.example .env
```

Configure os valores necessários no arquivo `.env`, conforme o ambiente local.

Não compartilhe nem versione esse arquivo.

### 5. Iniciar o banco de dados

```cmd
docker compose up -d db
```

### 6. Aplicar as migrações

```cmd
python -m alembic -c alembic.ini upgrade head
```

### 7. Verificar o estado das migrações

```cmd
python -m alembic -c alembic.ini current
python -m alembic -c alembic.ini check
```

## Banco de dados

O PostgreSQL é utilizado como banco de dados principal.

As migrações são gerenciadas pelo Alembic, permitindo versionar e controlar a evolução da estrutura do banco.

A estrutura inicial contempla sete entidades principais, com relacionamentos, índices, chaves estrangeiras e restrições de integridade.

## Testes

O projeto possui arquivos preparados para organizar os testes automatizados com Pytest.

Os casos de teste ainda estão em desenvolvimento.

Para executar os testes:

```cmd
python -m pytest
```

Para gerar um relatório de cobertura:

```cmd
python -m pytest --cov=app --cov-report=term-missing
```

## Segurança

O projeto considera práticas de segurança desde sua arquitetura:

- Armazenamento de senhas com hash.
- Autenticação baseada em JWT.
- Controle de acesso por função.
- Validação de dados de entrada.
- Uso de variáveis de ambiente para configurações sensíveis.
- Proteção contra operações inconsistentes no estoque.
- Integridade transacional nas operações de negócio.

Esses mecanismos serão implementados e validados ao longo do desenvolvimento.

## Etapas de desenvolvimento

1. Planejamento e definição dos requisitos.
2. Estruturação inicial do projeto.
3. Modelagem do banco de dados e migrações.
4. Implementação do backend.
5. Autenticação e segurança.
6. Testes automatizados.
7. Desenvolvimento do frontend.
8. Docker, integração contínua e entrega.
9. Documentação e finalização.

## Licença

Projeto desenvolvido para fins educacionais e de portfólio. Não há definição de licença para uso comercial até o momento.

## Autor

**Otavio Pimentel**

Estudante de Ensino Médio e Técnico em Informática.

GitHub: [Otavio-Pimentel](https://github.com/Otavio-Pimentel)