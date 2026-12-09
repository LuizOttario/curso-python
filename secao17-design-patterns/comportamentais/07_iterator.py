"""Iterator.

Problema: percorrer uma coleção sem expor como ela guarda os itens.
Solução: um objeto separado cuida da posição e da direção.
"""

from collections.abc import Iterable, Iterator, Sequence
from typing import Self


class IteradorNormal[T](Iterator[T]):
    """Percorre do primeiro ao último."""

    def __init__(self, itens: Sequence[T]) -> None:
        self._itens = itens
        self._indice = 0

    def __next__(self) -> T:
        if self._indice >= len(self._itens):
            raise StopIteration
        item = self._itens[self._indice]
        self._indice += 1
        return item


class IteradorReverso[T](Iterator[T]):
    """Percorre do último ao primeiro."""

    def __init__(self, itens: Sequence[T]) -> None:
        self._itens = itens
        self._indice = len(itens)

    def __next__(self) -> T:
        if self._indice <= 0:
            raise StopIteration
        self._indice -= 1
        return self._itens[self._indice]


class Colecao[T](Iterable[T]):
    """Coleção com dois jeitos de percorrer."""

    def __init__(self) -> None:
        self._itens: list[T] = []

    def adicionar(self, item: T) -> Self:
        """Adiciona um item."""
        self._itens.append(item)
        return self

    def __iter__(self) -> Iterator[T]:
        return IteradorNormal(self._itens)

    def __reversed__(self) -> Iterator[T]:
        return IteradorReverso(self._itens)


if __name__ == '__main__':
    colecao = Colecao[str]().adicionar('Luiz').adicionar('Maria').adicionar('João')
    print('Normal: ', *colecao)
    print('Reverso:', *reversed(colecao))
