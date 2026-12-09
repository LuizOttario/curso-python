"""Funções simples testadas com assert e doctest."""

import doctest


def celsius_para_fahrenheit(celsius: float) -> float:
    """Converte graus Celsius para Fahrenheit.

    >>> celsius_para_fahrenheit(0)
    32.0
    >>> celsius_para_fahrenheit(100)
    212.0
    >>> celsius_para_fahrenheit('quente')
    Traceback (most recent call last):
    ...
    TypeError: a temperatura deve ser um número
    """
    if not isinstance(celsius, int | float):
        raise TypeError('a temperatura deve ser um número')
    return celsius * 9 / 5 + 32


def inverter(texto: str) -> str:
    """Inverte um texto.

    >>> inverter('Python')
    'nohtyP'
    """
    return texto[::-1]


if __name__ == '__main__':
    assert celsius_para_fahrenheit(-40) == -40
    assert inverter('') == ''
    print(doctest.testmod())
