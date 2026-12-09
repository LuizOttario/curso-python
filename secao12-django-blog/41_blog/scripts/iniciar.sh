#!/bin/sh
# Comando de início do container do Django.
set -e

cd djangoapp
python manage.py migrate --noinput
python manage.py collectstatic --noinput

if [ "$DEBUG" = "1" ]; then
    exec python manage.py runserver 0.0.0.0:8000
fi
exec gunicorn --bind 0.0.0.0:8000 --workers 3 project.wsgi:application
