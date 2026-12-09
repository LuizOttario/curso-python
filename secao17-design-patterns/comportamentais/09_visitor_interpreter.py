"""Visitor e Interpreter.

Problema: uma expressão em árvore precisa de várias operações (calcular,
mostrar), e cada uma nova obrigaria a mudar todas as classes da árvore.
Solução: o Interpreter representa a gramática como objetos e o Visitor põe
cada operação em uma classe separada.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass


class Visitor[R](ABC):
    """Operação sobre a árvore."""

    @abstractmethod
    def visitar_numero(self, no: 'Numero') -> R:
        """Visita um número."""

    @abstractmethod
    def visitar_soma(self, no: 'Soma') -> R:
        """Visita uma soma."""

    @abstractmethod
    def visitar_multiplicacao(self, no: 'Multiplicacao') -> R:
        """Visita uma multiplicação."""


class Expressao(ABC):
    """Nó da árvore."""

    @abstractmethod
    def aceitar[R](self, visitor: Visitor[R]) -> R:
        """Chama o método do visitor que combina com este nó."""


@dataclass(frozen=True)
class Numero(Expressao):
    """Folha da árvore."""

    valor: float

    def aceitar[R](self, visitor: Visitor[R]) -> R:
        return visitor.visitar_numero(self)


@dataclass(frozen=True)
class Soma(Expressao):
    """Soma de duas expressões."""

    esquerda: Expressao
    direita: Expressao

    def aceitar[R](self, visitor: Visitor[R]) -> R:
        return visitor.visitar_soma(self)


@dataclass(frozen=True)
class Multiplicacao(Expressao):
    """Multiplicação de duas expressões."""

    esquerda: Expressao
    direita: Expressao

    def aceitar[R](self, visitor: Visitor[R]) -> R:
        return visitor.visitar_multiplicacao(self)


class Calcular(Visitor[float]):
    """Calcula o resultado."""

    def visitar_numero(self, no: Numero) -> float:
        return no.valor

    def visitar_soma(self, no: Soma) -> float:
        return no.esquerda.aceitar(self) + no.direita.aceitar(self)

    def visitar_multiplicacao(self, no: Multiplicacao) -> float:
        return no.esquerda.aceitar(self) * no.direita.aceitar(self)


class Mostrar(Visitor[str]):
    """Escreve a expressão."""

    def visitar_numero(self, no: Numero) -> str:
        return f'{no.valor:g}'

    def visitar_soma(self, no: Soma) -> str:
        return f'({no.esquerda.aceitar(self)} + {no.direita.aceitar(self)})'

    def visitar_multiplicacao(self, no: Multiplicacao) -> str:
        return f'({no.esquerda.aceitar(self)} * {no.direita.aceitar(self)})'


if __name__ == '__main__':
    arvore = Multiplicacao(Soma(Numero(2), Numero(3)), Numero(4))
    print(arvore.aceitar(Mostrar()), '=', arvore.aceitar(Calcular()))
