"""Exercício 12: multiplicação com *args e par ou ímpar."""

import math


def multiplicar(*args: float) -> float:
    """Multiplica todos os argumentos recebidos."""
    return math.prod(args)


def par_ou_impar(numero: int) -> str:
    """Diz se o número é par ou ímpar."""
    return 'par' if numero % 2 == 0 else 'ímpar'


if __name__ == '__main__':
    total = multiplicar(1, 2, 3, 4, 5)
    print(total)
    print(f'{total} é {par_ou_impar(int(total))}')
    print(f'7 é {par_ou_impar(7)}')
