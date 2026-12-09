# Agenda de contatos

Agenda em Django com cadastro de usuários. Cada contato pertence a quem o criou, e só essa pessoa pode editar ou apagar.

## O que faz

- lista, busca e paginação de contatos
- criação, edição e exclusão, com foto
- cadastro, login, logout e atualização dos dados do usuário
- admin personalizado

## Como rodar

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp project/local_settings.example.py project/local_settings.py   # troque a chave
python manage.py migrate
python manage.py createsuperuser
python utils/create_contacts.py   # opcional: 100 contatos falsos
python manage.py runserver
```

Acesse http://127.0.0.1:8000.

## Testes

```bash
python manage.py test
```

O passo a passo para publicar está em [secao11-deploy](../../secao11-deploy/).
