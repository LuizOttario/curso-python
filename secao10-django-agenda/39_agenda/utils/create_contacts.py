"""Popula o banco com contatos falsos: python utils/create_contacts.py"""

import os
import random
import sys
from pathlib import Path

import django

sys.path.append(str(Path(__file__).resolve().parent.parent))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'project.settings')
django.setup()

from contact.models import Category, Contact  # noqa: E402
from faker import Faker  # noqa: E402

QUANTIDADE = 100
CATEGORIAS = 'Amigos', 'Família', 'Trabalho'

if __name__ == '__main__':
    fake = Faker('pt_BR')
    categorias = [Category.objects.get_or_create(name=n)[0] for n in CATEGORIAS]
    Contact.objects.bulk_create(
        Contact(
            first_name=fake.first_name(),
            last_name=fake.last_name(),
            phone=fake.cellphone_number(),
            email=fake.safe_email(),
            description=fake.text(max_nb_chars=100),
            category=random.choice(categorias),
        )
        for _ in range(QUANTIDADE)
    )
    print(f'{QUANTIDADE} contatos criados.')
