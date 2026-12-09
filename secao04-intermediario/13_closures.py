"""Exercício 13: duplicar, triplicar e quadruplicar com closures."""

from collections.abc import Callable


def criar_multiplicador(multiplicador: int) -> Callable[[int], int]:
    """Cria uma função que multiplica um número pelo multiplicador."""
    def multiplicar(numero: int) -> int:
        return numero * multiplicador
    return multiplicar


duplicar = criar_multiplicador(2)
triplicar = criar_multiplicador(3)
quadruplicar = criar_multiplicador(4)

if __name__ == '__main__':
    print(duplicar(2))
    print(triplicar(2))
    print(quadruplicar(2))
