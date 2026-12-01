# SmartCRM

Sistema web de gerenciamento de clientes desenvolvido com Python e Flask, com foco em consolidar conhecimentos em desenvolvimento backend, programação orientada a objetos e integração com bancos de dados.

## Funcionalidades

- Cadastro de clientes.
- Listagem de clientes.
- Edição de informações.
- Exclusão com confirmação.
- Gerenciamento de status ativo e inativo.
- Persistência de dados.

## Tecnologias utilizadas

- Python 3.10
- Flask
- SQLAlchemy
- SQLite
- Jinja2
- HTML5
- CSS3

## Estrutura do projeto

- `main.py` — Inicialização da aplicação.
- `routes.py` — Rotas e regras de negócio.
- `models.py` — Modelagem e integração com o banco de dados.
- `templates/` — Interfaces HTML.
- `static/` — Arquivos estáticos.
- `requirements.txt` — Dependências do projeto.

## Como executar

Instale as dependências:

```bash
pip install -r requirements.txt
```

Inicie a aplicação:

```bash
python -m flask --app main run
```

Acesse no navegador:

`http://127.0.0.1:5000`

## Objetivo do projeto

O SmartCRM é o primeiro de uma série de projetos práticos voltados ao desenvolvimento Python, Backend e Engenharia de Inteligência Artificial.

O projeto foi desenvolvido com foco no aprendizado prático, utilizando Python para implementar as operações de cadastro, consulta, atualização e exclusão de registros.

## Status

Concluído — primeira versão funcional.

## Autor

Leonardo Noronha — Desenvolvedor de Software e graduando em Engenharia de Software.