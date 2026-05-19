<<<<<<< HEAD
# Controle de Despesas Pessoais

Projeto de aprendizado em Python para gerenciar despesas pessoais com Flask.

## Objetivo

Aplicação web para:
- cadastrar despesas por usuário;
- listar despesas recentes;
- gerar relatórios por categoria;
- oferecer perfil e configurações de conta;
- usar banco de dados SQLite com Flask-Migrate;
- apresentar um visual moderno com Chart.js.

## Estrutura do projeto

- `app/` - código da aplicação Flask
- `app/templates/` - páginas HTML do Jinja2
- `app/static/` - CSS e arquivos estáticos
- `tests/` - testes automatizados com pytest
- `requirements.txt` - dependências Python
- `migrations/` - histórico de migrações do banco

## Instalação e execução

1. Abra o terminal no diretório do projeto:
   ```powershell
   cd d:\Apredendo_py
   ```
2. Crie e ative o ambiente virtual:
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```
3. Instale as dependências:
   ```powershell
   pip install -r requirements.txt
   ```
4. Execute a aplicação:
   ```powershell
   .venv\Scripts\python.exe -m app.main
   ```
5. Abra no navegador:
   ```text
   http://127.0.0.1:5000
   ```

## Executando testes

Com o ambiente virtual ativo:

```powershell
.venv\Scripts\python.exe -m pytest -q
```

## Trabalhando com migrações

Se fizer mudanças no modelo de dados, use as migrações do Flask-Migrate:

```powershell
$env:FLASK_APP = 'wsgi:app'
$env:FLASK_DEBUG = '1'
.venv\Scripts\python.exe -m flask db migrate -m "mensagem"
.venv\Scripts\python.exe -m flask db upgrade
```

## Recursos do sistema

- login e registro de usuários
- painel de despesas recentes
- relatório por categoria com gráfico
- perfil do usuário e configurações de conta
- exclusão segura de conta

## Próximos passos sugeridos

- adicionar edição de despesas
- implementar histórico de categorias personalizadas
- fazer deploy em um serviço como Railway ou Render
- proteger com HTTPS em produção
=======
# finance-flow
🚀 Desenvolvi o Finance Flow, uma aplicação web para controle financeiro utilizando Python + Flask. O sistema conta com autenticação de usuários, cadastro de despesas, dashboard financeiro e gráficos interativos com Chart.js. Projeto desenvolvido com SQLite, rotas organizadas e boas práticas de backend.
>>>>>>> 0dade0de86d7fff4d568459d011fadbef5e5c533
