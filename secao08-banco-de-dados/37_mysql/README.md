# CRUD com MySQL

CRUD em Python com PyMySQL e um servidor MySQL no Docker.

## Como rodar

```bash
cp .env.example .env            # troque as senhas
docker compose up -d --wait
pip install -r requirements.txt
python crud_mysql.py
```

Para desligar o servidor: `docker compose down`.
