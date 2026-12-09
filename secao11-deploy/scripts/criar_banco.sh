#!/usr/bin/env bash
# Cria o usuário e o banco da Agenda no PostgreSQL. Uso: sudo ./criar_banco.sh
set -euo pipefail

if [[ $EUID -ne 0 ]]; then
    echo 'Rode com sudo.' >&2
    exit 1
fi

sudo -u postgres createuser agenda
echo 'Digite a senha do usuário agenda no banco:'
sudo -u postgres psql -c '\password agenda'
sudo -u postgres createdb --owner=agenda --encoding=UTF8 --template=template0 agenda
echo 'Banco criado.'
