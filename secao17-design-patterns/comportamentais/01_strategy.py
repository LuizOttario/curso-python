"""Strategy.

Problema: um pedido com vários descontos vira uma cadeia de if/elif.
Solução: cada desconto é uma estratégia que pode ser trocada.
"""

from abc import ABC, abstractmethod


class Desconto(ABC):
    """Estratégia de desconto."""

    @abstractmethod
    def calcular(self, valor: float) -> float:
        """Retorna o valor com desconto."""


class SemDesconto(Desconto):
    """Mantém o valor."""

    def calcular(self, valor: float) -> float:
        return valor


class VintePorCento(Desconto):
    """Desconto de 20%."""

    def calcular(self, valor: float) -> float:
        return valor * 0.8


class CinquentaPorCento(Desconto):
    """Desconto de 50%."""

    def calcular(self, valor: float) -> float:
        return valor * 0.5


class DescontoPersonalizado(Desconto):
    """Desconto com percentual livre."""

    def __init__(self, percentual: float) -> None:
        if not 0 <= percentual <= 100:
            raise ValueError('O percentual deve estar entre 0 e 100')
        self._percentual = percentual

    def calcular(self, valor: float) -> float:
        return valor * (1 - self._percentual / 100)


class Pedido:
    """Pedido que delega o cálculo para a estratégia."""

    def __init__(self, total: float, desconto: Desconto) -> None:
        self.total = total
        self.desconto = desconto

    @property
    def total_com_desconto(self) -> float:
        """Total depois do desconto."""
        return self.desconto.calcular(self.total)


if __name__ == '__main__':
    descontos: list[Desconto] = [
        SemDesconto(),
        VintePorCento(),
        CinquentaPorCento(),
        DescontoPersonalizado(5),
    ]
    for estrategia in descontos:
        pedido = Pedido(1000, estrategia)
        print(f'{type(estrategia).__name__}: R$ {pedido.total_com_desconto:.2f}')
