"""Exercício 16: deep copy e ordenação de uma lista de produtos."""

from copy import deepcopy
from typing import TypedDict


class Produto(TypedDict):
    """Formato de cada produto."""

    nome: str
    preco: float


produtos: list[Produto] = [
    {'nome': 'Produto 5', 'preco': 10.00},
    {'nome': 'Produto 1', 'preco': 22.32},
    {'nome': 'Produto 3', 'preco': 10.11},
    {'nome': 'Produto 2', 'preco': 105.87},
    {'nome': 'Produto 4', 'preco': 69.90},
]


def aumentar_precos(lista: list[Produto], percentual: float) -> list[Produto]:
    """Retorna uma cópia profunda com os preços reajustados."""
    copia = deepcopy(lista)
    for produto in copia:
        produto['preco'] = round(produto['preco'] * (1 + percentual / 100), 2)
    return copia


def mostrar(titulo: str, lista: list[Produto]) -> None:
    """Imprime um título e os produtos."""
    print(titulo)
    for produto in lista:
        print(f'  {produto["nome"]}: R$ {produto["preco"]:.2f}')


if __name__ == '__main__':
    novos_produtos = aumentar_precos(produtos, 10)
    por_nome = sorted(deepcopy(produtos), key=lambda p: p['nome'], reverse=True)
    por_preco = sorted(deepcopy(produtos), key=lambda p: p['preco'])

    mostrar('Preços com 10% de aumento', novos_produtos)
    mostrar('Nome decrescente', por_nome)
    mostrar('Preço crescente', por_preco)
    mostrar('Lista original', produtos)
