# Site simples em Django

Site com página inicial, lista de posts e página de cada post. Os posts ficam em `blog/data.py`, sem banco de dados.

Pratica URLs, views, herança de templates, parciais, arquivos estáticos e erro 404.

## Como rodar

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Acesse http://127.0.0.1:8000.

## Testes

```bash
python manage.py test
```
