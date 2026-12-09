#!/usr/bin/env bash
# Instala os pacotes do sistema. Uso: sudo ./instalar_dependencias.sh
set -euo pipefail

if [[ $EUID -ne 0 ]]; then
    echo 'Rode com sudo.' >&2
    exit 1
fi

apt-get update
apt-get upgrade -y
apt-get install -y git nginx postgresql python3-venv certbot python3-certbot-nginx ufw

# Libera o SSH antes de ligar o firewall, para não perder o acesso.
ufw allow OpenSSH
ufw allow 'Nginx Full'
ufw --force enable
