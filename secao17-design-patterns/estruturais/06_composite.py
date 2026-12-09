"""Composite.

Problema: uma caixa pode ter produtos e outras caixas, e calcular o total
exigiria tratar cada caso.
Solução: produto e caixa têm a mesma interface.
"""

from abc import ABC, abstractmethod


class Item(ABC):
    """Interface comum."""

    @abstractmethod
    def preco(self) -> float:
        """Preço total do item."""


class Produto(Item):
    """Folha da árvore."""

    def __init__(self, nome: str, valor: float) -> None:
        self.nome = nome
        self._valor = valor

    def preco(self) -> float:
        return self._valor


class Caixa(Item):
    """Galho: tem produtos ou outras caixas."""

    def __init__(self, *itens: Item) -> None:
        self._itens = list(itens)

    def adicionar(self, *itens: Item) -> None:
        """Coloca itens na caixa."""
        if self in itens:
            raise ValueError('Uma caixa não pode conter a si mesma')
        self._itens.extend(itens)

    def preco(self) -> float:
        return sum(item.preco() for item in self._itens)


if __name__ == '__main__':
    pequena = Caixa(Produto('Caneta', 2.50), Produto('Lápis', 1.50))
    grande = Caixa(pequena, Produto('Caderno', 20))
    grande.adicionar(Caixa(Produto('Mochila', 150)))
    print(f'Caixa pequena: R$ {pequena.preco():.2f}')
    print(f'Caixa grande: R$ {grande.preco():.2f}')
