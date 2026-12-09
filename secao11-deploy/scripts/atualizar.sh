#!/usr/bin/env bash
# Atualiza o site depois de um push. Uso: ./atualizar.sh (com o usuário deploy)
set -euo pipefail

RAIZ=/srv/curso-python
PROJETO="$RAIZ/secao10-django-agenda/39_agenda"
PYTHON="$RAIZ/.venv/bin/python"

cd "$RAIZ"
git pull --ff-only
"$PYTHON" -m pip install -r secao11-deploy/requirements-producao.txt

cd "$PROJETO"
"$PYTHON" manage.py migrate --noinput
"$PYTHON" manage.py collectstatic --noinput
"$PYTHON" manage.py check --deploy

sudo systemctl restart agenda
systemctl is-active agenda
