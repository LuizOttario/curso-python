"""Exercício 18: une duas listas em tuplas (zipper)."""

from collections.abc import Sequence
from itertools import zip_longest

cidades = ['Salvador', 'Ubatuba', 'Belo Horizonte']
estados = ['BA', 'SP', 'MG', 'RJ']


def zipper(lista_a: Sequence[str], lista_b: Sequence[str]) -> list[tuple[str, str]]:
    """Une as listas, sem zip, pelo tamanho da menor."""
    tamanho = min(len(lista_a), len(lista_b))
    return [(lista_a[indice], lista_b[indice]) for indice in range(tamanho)]


if __name__ == '__main__':
    print('Sem zip:    ', zipper(cidades, estados))
    print('Com zip:    ', list(zip(cidades, estados)))
    print('zip_longest:', list(zip_longest(cidades, estados, fillvalue='Sem cidade')))
