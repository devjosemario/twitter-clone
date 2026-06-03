# Twitter Clone

Clone do Twitter desenvolvido com Django e Django REST Framework.

## Funcionalidades

- ✅ Cadastro e login de usuários
- ✅ Edição de perfil (nome, bio, foto)
- ✅ Sistema de seguir/deixar de seguir
- ✅ Feed de tweets dos usuários seguidos
- ✅ Criar e deletar tweets (até 280 caracteres)
- ✅ Curtir tweets
- ✅ Comentar em tweets
- ✅ API REST completa

## Tecnologias

- Python 3.10+
- Django 4.2
- Django REST Framework
- SQLite
- Whitenoise

## Instalação

```bash
# Instalar dependências
pip install poetry
poetry install

# Migrar banco de dados
poetry run python manage.py migrate

# Criar superusuário
poetry run python manage.py createsuperuser

# Rodar servidor
poetry run python manage.py runserver
```

Acesse: http://127.0.0.1:8000

## API REST

- `POST /api/auth/register/` — Cadastro
- `POST /api/auth/login/` — Login
- `GET /api/tweets/feed/` — Feed de tweets
- `GET/POST /api/tweets/` — Listar/criar tweets
- `POST /api/tweets/{id}/like/` — Curtir tweet
- `GET/POST /api/tweets/{id}/comments/` — Comentários
- `GET /api/users/{username}/` — Perfil do usuário
- `POST /api/users/{username}/follow/` — Seguir/deixar de seguir

## Deploy

Disponível em: https://devjosemario.pythonanywhere.com
