"""Configurações de produção: copie para project/local_settings.py no servidor.

Para gerar uma chave:
python3 -c "import secrets; print(secrets.token_urlsafe(50))"
"""

SECRET_KEY = 'troque-esta-chave'
DEBUG = False
ALLOWED_HOSTS = ['agenda.example.com']

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'agenda',
        'USER': 'agenda',
        'PASSWORD': 'troque-esta-senha',
        'HOST': '127.0.0.1',
        'PORT': '5432',
    }
}

# O Nginx avisa pelo cabeçalho que a conexão original é HTTPS.
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
