"""Exercício 44.1: exercícios 15, 16 e 17 com type hints completos.

Para conferir: mypy --strict 44_type_hints.py
"""

from collections.abc import Callable, Hashable, Iterable
from typing import Optional, TypeVar

T = TypeVar('T', bound=Hashable)
X = TypeVar('X')
Y = TypeVar('Y')
R = TypeVar('R')

Precos = dict[str, float]


def primeiro_duplicado(itens: Iterable[T]) -> Optional[T]:  # noqa: UP045
    """Retorna o primeiro item que se repete (exercício 15)."""
    vistos: set[T] = set()
    for item in itens:
        if item in vistos:
            return item
        vistos.add(item)
    return None


def aumentar_precos(precos: Precos, percentual: float) -> Precos:
    """Retorna um novo dicionário com os preços reajustados (exercício 16)."""
    return {
        nome: round(preco * (1 + percentual / 100), 2)
        for nome, preco in precos.items()
    }


def criar_funcao(funcao: Callable[[X, Y], R], x: X) -> Callable[[Y], R]:
    """Fixa o primeiro argumento de uma função (exercício 17)."""
    def interna(y: Y) -> R:
        return funcao(x, y)
    return interna


def repetir(texto: str, vezes: int) -> str:
    """Repete um texto."""
    return texto * vezes


if __name__ == '__main__':
    listas: list[list[int]] = [[1, 2, 3, 3, 2, 1], [1, 2, 3], [5, 1, 5]]
    for lista in listas:
        print(lista, '->', primeiro_duplicado(lista))
    print('banana', '->', primeiro_duplicado('banana'))

    print(aumentar_precos({'Produto 1': 22.32, 'Produto 2': 105.87}, 10))

    repetir_ola: Callable[[int], str] = criar_funcao(repetir, 'olá ')
    print(repetir_ola(3))
