# Estoque API

API RESTful para gerenciamento de estoque, desenvolvida com Python, FastAPI e PostgreSQL.

O projeto tem como objetivo construir uma solução organizada, segura e escalável para controle de produtos, fornecedores, movimentações de estoque, pedidos e usuários.

**Status:** Em desenvolvimento.

## Tecnologias

- **Python 3.12+** — linguagem principal.
- **FastAPI** — framework para construção da API.
- **PostgreSQL 16** — banco de dados relacional.
- **SQLAlchemy 2** — ORM e mapeamento das entidades.
- **Alembic** — controle de versões e migrações do banco.
- **Pydantic v2** — validação de dados e configurações.
- **JWT** — base para autenticação.
- **Docker e Docker Compose** — ambiente de desenvolvimento.
- **Pytest** — ferramenta prevista para testes automatizados.

## Arquitetura

O projeto utiliza uma organização em camadas para separar responsabilidades e facilitar manutenção, testes e evolução.

```text
estoque-api/
├── .github/
├── alembic/
│   └── versions/
├── app/
│   ├── core/
│   ├── database/
│   ├── dependencies/
│   ├── models/
│   ├── repositories/
│   ├── routes/
│   ├── schemas/
│   ├── services/
│   └── main.py
├── scripts/
├── tests/
├── .env.example
├── .gitignore
├── alembic.ini
├── docker-compose.yml
├── Dockerfile
├── pyproject.toml
└── README.md
```

### Organização das camadas

| Diretório | Responsabilidade |
|---|---|
| `core/` | Configurações, segurança e exceções |
| `database/` | Conexão e sessões do banco |
| `dependencies/` | Dependências compartilhadas |
| `models/` | Modelos e relacionamentos do banco |
| `repositories/` | Acesso e persistência de dados |
| `routes/` | Organização dos endpoints |
| `schemas/` | Validação e estrutura dos dados |
| `services/` | Regras de negócio |
| `alembic/` | Migrações do banco |
| `scripts/` | Scripts auxiliares |
| `tests/` | Testes automatizados |

## Entidades do sistema

A modelagem inicial do banco contempla:

- **Users:** usuários e seus níveis de acesso.
- **Products:** produtos e informações de estoque.
- **Categories:** categorias de produtos.
- **Suppliers:** fornecedores.
- **Stock Movements:** registros de entradas, saídas e ajustes.
- **Orders:** pedidos de saída.
- **Order Items:** itens associados aos pedidos.

## Configuração do ambiente

### Pré-requisitos

- Python 3.12 ou superior.
- Docker Desktop com Docker Compose.
- Git.

### 1. Clonar o repositório

```cmd
git clone https://github.com/Otavio-Pimentel/estoque-api.git
cd estoque-api
```

### 2. Criar o ambiente virtual

```cmd
py -3.12 -m venv .venv
.venv\Scripts\activate
```

### 3. Instalar as dependências

```cmd
python -m pip install --upgrade pip
pip install -e .
```

### 4. Configurar as variáveis de ambiente

```cmd
copy .env.example .env
```

Edite o arquivo `.env` e configure os valores necessários para seu ambiente local.

Não compartilhe esse arquivo nem publique suas credenciais.

### 5. Iniciar o PostgreSQL

```cmd
docker compose up -d db
```

### 6. Aplicar as migrações

```cmd
python -m alembic -c alembic.ini upgrade head
```

Para verificar a versão aplicada:

```cmd
python -m alembic -c alembic.ini current
```

## Desenvolvimento

O projeto está sendo desenvolvido em etapas, priorizando a estruturação da aplicação, integridade dos dados, segurança e qualidade do código.

Etapas planejadas:

1. Planejamento e definição dos requisitos.
2. Estrutura inicial do projeto.
3. Modelagem e configuração do banco de dados.
4. Implementação do backend e das regras de negócio.
5. Autenticação e autorização.
6. Testes automatizados.
7. Desenvolvimento do frontend.
8. Docker, integração contínua e implantação.
9. Documentação final.

## Segurança

O projeto considera práticas de segurança desde sua estruturação, incluindo:

- Armazenamento de configurações sensíveis em variáveis de ambiente.
- Proteção de credenciais.
- Controle de acesso por papéis.
- Validação de dados.
- Integridade transacional nas operações de estoque.
- Preservação do histórico de movimentações.

Os mecanismos de segurança serão implementados e validados ao longo do desenvolvimento.

## Licença

Projeto educacional e de portfólio. Ainda não possui uma licença de uso comercial definida.