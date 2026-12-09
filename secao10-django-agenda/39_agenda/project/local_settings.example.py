"""Copie para local_settings.py e ajuste para a sua máquina.

Para gerar uma chave:
python -c "import secrets; print(secrets.token_urlsafe(50))"
"""

SECRET_KEY = 'troque-esta-chave'
DEBUG = True
ALLOWED_HOSTS: list[str] = []
