"""Exercício 17: adiando a execução de funções."""

from collections.abc import Callable

Operacao = Callable[[int, int], int]


def soma(x: int, y: int) -> int:
    """Soma dois números."""
    return x + y


def multiplica(x: int, y: int) -> int:
    """Multiplica dois números."""
    return x * y


def criar_funcao(funcao: Operacao, x: int) -> Callable[[int], int]:
    """Fixa o primeiro argumento e espera o segundo."""
    def interna(y: int) -> int:
        return funcao(x, y)
    return interna


if __name__ == '__main__':
    soma_com_cinco = criar_funcao(soma, 5)
    multiplica_por_dez = criar_funcao(multiplica, 10)
    print(soma_com_cinco(10))
    print(multiplica_por_dez(10))
