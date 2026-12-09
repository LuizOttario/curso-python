# Blog com Django e Docker

Blog com editor de texto no admin, categorias, tags, páginas fixas, busca e aparência configurável.

## O que faz

- posts com capa redimensionada, slug automático, categoria e tags
- páginas por categoria, tag, autor e busca, todas paginadas
- título, menu, favicon e partes do layout configuráveis no admin
- views em classes (`ListView` e `DetailView`); a versão em funções está no histórico do Git

## Como rodar

```bash
cp .env.example .env     # troque a chave e a senha
mkdir -p data
docker compose up --build
```

Em outro terminal, crie o administrador:

```bash
docker compose exec -w /app/djangoapp djangoapp python manage.py createsuperuser
```

- site: http://127.0.0.1:8000
- admin: http://127.0.0.1:8000/admin/

Se o Docker reclamar de permissão na pasta `data`, rode `sudo chown -R 1000:1000 data`.

## Sem Docker

Ajuste `POSTGRES_HOST=127.0.0.1` no `.env` para usar um PostgreSQL local. Para testar sem PostgreSQL, acrescente:

```text
DB_ENGINE=django.db.backends.sqlite3
POSTGRES_DB=blog.sqlite3
```

```bash
pip install -r requirements.txt
cd djangoapp
python manage.py migrate
python manage.py runserver
```

## Testes

```bash
docker compose exec -w /app/djangoapp djangoapp python manage.py test
```

## Deploy

Em um servidor Ubuntu com SSH, Nginx e Certbot prontos ([guia da seção 11](../../secao11-deploy/40_guia_deploy.md)):

1. Instale o [Docker](https://docs.docker.com/engine/install/ubuntu/) e clone o repositório em `/srv/curso-python`.
2. Crie o `.env` com `DEBUG=0`, `HTTPS=1`, o domínio em `ALLOWED_HOSTS` e uma chave e senha próprias.
3. Suba os containers com `mkdir -p data && docker compose up -d --build`.
4. Copie `nginx-blog.conf` para `/etc/nginx/sites-available/blog`, troque o domínio e ative:

```bash
sudo ln -s /etc/nginx/sites-available/blog /etc/nginx/sites-enabled/
sudo nginx -t && sudo systemctl reload nginx
sudo certbot --nginx -d blog.example.com --redirect
```

Para atualizar depois: `git pull && docker compose up -d --build`.
