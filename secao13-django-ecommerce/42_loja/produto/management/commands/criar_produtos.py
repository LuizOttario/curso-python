"""Cria produtos de exemplo: python manage.py criar_produtos"""

from decimal import Decimal
from typing import Any

from django.core.management.base import BaseCommand
from django.db import transaction
from produto.models import Produto, Variacao

# nome, descrição, variações (nome, preço, preço promocional, estoque)
PRODUTOS = [
    ('Camiseta básica', 'Camiseta de algodão.', [
        ('P', '59.90', '0', 10), ('M', '59.90', '49.90', 5), ('G', '64.90', '0', 0),
    ]),
    ('Caneca de cerâmica', 'Caneca de 300 ml.', [('', '39.90', '29.90', 20)]),
    ('Mochila', 'Mochila para notebook de 15 polegadas.', [
        ('Preta', '249.90', '0', 3), ('Azul', '259.90', '219.90', 2),
    ]),
    ('Teclado mecânico', 'Teclado ABNT2 com fio.', [('', '1299.00', '0', 4)]),
]


class Command(BaseCommand):
    """Comando que cria os produtos de exemplo."""

    help = 'Cria produtos de exemplo.'

    @transaction.atomic
    def handle(self, *args: Any, **options: Any) -> None:
        for nome, descricao, variacoes in PRODUTOS:
            if Produto.objects.filter(nome=nome).exists():
                continue
            _, preco, promocional, _ = variacoes[0]
            produto = Produto.objects.create(
                nome=nome,
                descricao_curta=descricao,
                descricao_longa=descricao,
                preco_marketing=Decimal(preco),
                preco_marketing_promocional=Decimal(promocional),
                tipo='V' if len(variacoes) > 1 else 'S',
            )
            for nome_variacao, preco, promocional, estoque in variacoes:
                Variacao.objects.create(
                    produto=produto,
                    nome=nome_variacao,
                    preco=Decimal(preco),
                    preco_promocional=Decimal(promocional),
                    estoque=estoque,
                )
        self.stdout.write('Produtos criados.')
