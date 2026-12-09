# Exercício 40: colocar a Agenda no ar

Guia para publicar a [Agenda](../secao10-django-agenda/39_agenda/) em um servidor Ubuntu 24.04 com Nginx, Gunicorn e PostgreSQL.

```text
navegador → Nginx (HTTPS) → socket /run/agenda.sock → Gunicorn → Django → PostgreSQL
              └─ serve /static/ e /media/ direto do disco
```

Troque `agenda.example.com` pelo seu domínio e `IP_DO_SERVIDOR` pelo IP. O domínio precisa de um registro DNS do tipo A apontando para esse IP.

## 1. Acesso por SSH com chaves

No seu computador:

```bash
ssh-keygen -t ed25519
ssh-copy-id root@IP_DO_SERVIDOR
ssh root@IP_DO_SERVIDOR
```

No servidor, crie um usuário comum e leve a chave para ele:

```bash
adduser deploy
usermod -aG sudo deploy
rsync --archive --chown=deploy:deploy ~/.ssh /home/deploy
```

Abra **outro** terminal e confirme que `ssh deploy@IP_DO_SERVIDOR` funciona. Só então desative o login por senha e o acesso do root, criando `/etc/ssh/sshd_config.d/00-seguranca.conf`:

```text
PasswordAuthentication no
PermitRootLogin no
```

```bash
sudo sshd -t && sudo systemctl restart ssh
```

Daqui em diante, use o usuário `deploy`.

## 2. Código e pacotes do sistema

O projeto fica em `/srv`, e não em `/home`, porque o Nginx não tem permissão para ler pastas pessoais.

```bash
sudo mkdir /srv/curso-python
sudo chown deploy:www-data /srv/curso-python
git clone https://github.com/LuizOttario/curso-python.git /srv/curso-python
cd /srv/curso-python/secao11-deploy
sudo ./scripts/instalar_dependencias.sh
```

## 3. PostgreSQL

```bash
sudo ./scripts/criar_banco.sh
```

## 4. Configuração do Django

```bash
cd /srv/curso-python
python3 -m venv .venv
.venv/bin/pip install -r secao11-deploy/requirements-producao.txt

cd secao10-django-agenda/39_agenda
cp ../../secao11-deploy/config/local_settings.producao.example.py project/local_settings.py
chmod 640 project/local_settings.py
nano project/local_settings.py   # chave, domínio e senha do banco

../../.venv/bin/python manage.py migrate
../../.venv/bin/python manage.py collectstatic --noinput
../../.venv/bin/python manage.py createsuperuser
mkdir -p media
```

## 5. Gunicorn com systemd

```bash
cd /srv/curso-python/secao11-deploy
sudo cp config/agenda.socket config/agenda.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now agenda.socket
curl -H 'Host: agenda.example.com' --unix-socket /run/agenda.sock http://localhost/
```

O `curl` deve mostrar o HTML da página inicial. O socket inicia o Gunicorn no primeiro acesso.

## 6. Nginx

```bash
sudo cp config/nginx-agenda.conf /etc/nginx/sites-available/agenda
sudo nano /etc/nginx/sites-available/agenda   # troque o domínio
sudo ln -s /etc/nginx/sites-available/agenda /etc/nginx/sites-enabled/
sudo rm /etc/nginx/sites-enabled/default
sudo nginx -t && sudo systemctl reload nginx
```

## 7. HTTPS com Certbot

```bash
sudo certbot --nginx -d agenda.example.com --redirect
sudo certbot renew --dry-run
```

O login só funciona depois deste passo, porque os cookies são enviados apenas por HTTPS.

## 8. Atualizar o site

Depois de cada push:

```bash
/srv/curso-python/secao11-deploy/scripts/atualizar.sh
```

O script roda `git pull`, instala dependências, aplica `migrate` e `collectstatic` e reinicia o serviço.

## Erros comuns

| Erro | Causa provável | Como resolver |
|---|---|---|
| 502 Bad Gateway | Gunicorn parado ou com erro | `sudo journalctl -u agenda -n 50` |
| 400 Bad Request | domínio fora de `ALLOWED_HOSTS` | corrija o `local_settings.py` e reinicie |
| 403 nos estáticos | o Nginx não consegue ler a pasta | `namei -l` no caminho do arquivo; todas as pastas precisam de `x` para o `www-data` |
| 404 nos estáticos | faltou o `collectstatic` ou o `alias` está errado | rode `collectstatic` e confira o Nginx |
| 413 ao enviar foto | arquivo maior que o limite | aumente `client_max_body_size` |
| 403 CSRF | falta o cabeçalho `X-Forwarded-Proto` | confira o bloco `location /` |
| mudança não aparece | serviço não reiniciado | `sudo systemctl restart agenda` |

Registros úteis:

```bash
sudo journalctl -u agenda -f
sudo tail -f /var/log/nginx/error.log
```
