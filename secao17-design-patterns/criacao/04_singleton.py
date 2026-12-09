"""Singleton.

Problema: as configurações devem existir em um só lugar na aplicação.
Solução: a classe entrega sempre a mesma instância. Três formas de fazer:
__new__, decorator e metaclass.
"""

from collections.abc import Callable
from functools import cache
from typing import Any


class ConfigNew:
    """Com __new__: o __init__ rodaria a cada chamada, por isso não é usado."""

    _instancia: 'ConfigNew | None' = None
    tema: str

    def __new__(cls) -> 'ConfigNew':
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
            cls._instancia.tema = 'claro'
        return cls._instancia


def singleton[T](classe: Callable[[], T]) -> Callable[[], T]:
    """Decorator: o cache guarda a primeira instância."""
    return cache(classe)


@singleton
class ConfigDecorator:
    """Com decorator."""

    def __init__(self) -> None:
        self.tema = 'claro'


class SingletonMeta(type):
    """Metaclass: controla a chamada que cria a instância."""

    _instancias: dict[type, Any] = {}

    def __call__(cls, *args: Any, **kwargs: Any) -> Any:
        if cls not in cls._instancias:
            cls._instancias[cls] = super().__call__(*args, **kwargs)
        return cls._instancias[cls]


class ConfigMeta(metaclass=SingletonMeta):
    """Com metaclass."""

    def __init__(self) -> None:
        self.tema = 'claro'


if __name__ == '__main__':
    for criar in (ConfigNew, ConfigDecorator, ConfigMeta):
        primeira, segunda = criar(), criar()
        primeira.tema = 'escuro'
        assert primeira is segunda
        print(type(primeira).__name__, '->', segunda.tema)
