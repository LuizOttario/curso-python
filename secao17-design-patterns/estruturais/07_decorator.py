"""Decorator (GoF, diferente do decorator do Python).

Problema: uma classe para cada combinação de ingredientes seria inviável.
Solução: cada ingrediente embrulha o lanche e soma nome e preço.
"""

from abc import ABC, abstractmethod


class HotDog(ABC):
    """Interface comum ao lanche e aos ingredientes."""

    @property
    @abstractmethod
    def nome(self) -> str:
        """Descrição do lanche."""

    @property
    @abstractmethod
    def preco(self) -> float:
        """Preço do lanche."""

    def __str__(self) -> str:
        return f'{self.nome}: R$ {self.preco:.2f}'


class HotDogSimples(HotDog):
    """Lanche básico."""

    @property
    def nome(self) -> str:
        return 'Hot dog'

    @property
    def preco(self) -> float:
        return 10.0


class Ingrediente(HotDog):
    """Decorator: embrulha qualquer hot dog."""

    def __init__(self, hot_dog: HotDog, nome: str, preco: float) -> None:
        self._hot_dog = hot_dog
        self._nome = nome
        self._preco = preco

    @property
    def nome(self) -> str:
        return f'{self._hot_dog.nome} + {self._nome}'

    @property
    def preco(self) -> float:
        return self._hot_dog.preco + self._preco


class Bacon(Ingrediente):
    """Acrescenta bacon."""

    def __init__(self, hot_dog: HotDog) -> None:
        super().__init__(hot_dog, 'bacon', 4.0)


class Queijo(Ingrediente):
    """Acrescenta queijo."""

    def __init__(self, hot_dog: HotDog) -> None:
        super().__init__(hot_dog, 'queijo', 3.0)


class Pure(Ingrediente):
    """Acrescenta purê."""

    def __init__(self, hot_dog: HotDog) -> None:
        super().__init__(hot_dog, 'purê', 2.5)


if __name__ == '__main__':
    print(HotDogSimples())
    print(Bacon(Queijo(HotDogSimples())))
    print(Bacon(Bacon(Pure(HotDogSimples()))))
