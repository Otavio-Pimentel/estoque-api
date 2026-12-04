# Estoque API

API REST para gerenciamento de estoque, produtos, fornecedores e pedidos, desenvolvida com Python, FastAPI e PostgreSQL.

O projeto tem como objetivo oferecer uma solução organizada, segura e escalável para controle de operações de estoque, aplicando boas práticas de desenvolvimento backend, arquitetura de APIs e modelagem de dados.

**Status:** Em desenvolvimento.

## Objetivo

Construir uma API de gerenciamento de estoque capaz de centralizar o cadastro de produtos, acompanhar movimentações, administrar fornecedores e registrar pedidos de saída.

O projeto também busca aplicar conceitos importantes de desenvolvimento backend, como autenticação, controle de acesso, integridade de dados, testes automatizados e versionamento de banco de dados.

## Tecnologias

| Tecnologia | Finalidade |
|---|---|
| Python 3.12+ | Linguagem principal |
| FastAPI | Framework para API REST |
| SQLAlchemy | ORM e mapeamento de dados |
| Pydantic | Validação e configuração |
| PostgreSQL 16 | Banco de dados relacional |
| Alembic | Migrações do banco de dados |
| Pytest | Testes automatizados |
| Docker Compose | Ambiente de desenvolvimento |
| Git e GitHub | Versionamento |

## Estrutura do projeto

```text
estoque-api/
├── alembic/
│   └── versions/
├── app/
│   ├── core/
│   ├── database/
│   ├── dependencies/
│   ├── models/
│   └── main.py
├── scripts/
├── tests/
├── .env.example
├── .gitignore
├── alembic.ini
├── docker-compose.yml
├── Dockerfile
└── pyproject.toml
```

## Entidades do sistema

- **Products:** cadastro e informações dos produtos.
- **Categories:** organização dos produtos por categorias.
- **Suppliers:** gerenciamento de fornecedores.
- **Stock Movements:** registro de entradas, saídas e ajustes de estoque.
- **Orders:** registro de pedidos de saída.
- **Order Items:** itens e quantidades associados aos pedidos.
- **Users:** usuários e seus níveis de acesso.

## Funcionalidades

O desenvolvimento está organizado nas seguintes etapas:

1. Planejamento e definição dos requisitos.
2. Estruturação inicial da aplicação.
3. Modelagem e configuração do banco de dados.
4. Implementação do backend e endpoints.
5. Segurança e autenticação.
6. Testes automatizados.
7. Desenvolvimento do frontend.
8. Docker, integração contínua e entrega.
9. Documentação final.

## Configuração do ambiente

### Pré-requisitos

- Python 3.12 ou superior.
- Docker Desktop.
- Git.

### 1. Clonar o repositório

```bash
git clone https://github.com/Otavio-Pimentel/estoque-api.git
cd estoque-api
```

### 2. Criar e ativar o ambiente virtual

No Windows:

```cmd
py -3.12 -m venv .venv
.venv\Scripts\activate
```

### 3. Instalar as dependências

```cmd
pip install -e .
```

### 4. Configurar as variáveis de ambiente

```cmd
copy .env.example .env
```

Edite o arquivo `.env` com suas configurações locais.

O arquivo `.env` contém informações sensíveis e não deve ser compartilhado ou versionado.

### 5. Iniciar o banco de dados

```cmd
docker compose up -d db
```

### 6. Executar as migrações

```cmd
python -m alembic -c alembic.ini upgrade head
```

## Banco de dados

O projeto utiliza PostgreSQL como banco de dados relacional.

As migrações são gerenciadas pelo Alembic, permitindo acompanhar e versionar a evolução da estrutura do banco de dados.

Para verificar a sincronização entre os modelos e as migrações:

```cmd
python -m alembic -c alembic.ini check
```

## Testes

Os testes automatizados são desenvolvidos com Pytest.

Para executar a suíte de testes:

```cmd
pytest
```

## Segurança

A arquitetura considera práticas de segurança, incluindo:

- Armazenamento de senhas utilizando hash.
- Autenticação baseada em tokens JWT.
- Controle de acesso por perfil.
- Validação de dados de entrada.
- Uso de variáveis de ambiente para configurações sensíveis.
- Proteção da integridade das operações no banco de dados.

Esses recursos serão implementados e validados durante as próximas etapas do desenvolvimento.

## Autor

**Otavio Pimentel**

Estudante de Informática e desenvolvedor em formação, interessado em desenvolvimento backend, APIs REST, bancos de dados e engenharia de software.

GitHub: [@Otavio-Pimentel](https://github.com/Otavio-Pimentel)

---

Desenvolvido por Otavio Pimentel.
