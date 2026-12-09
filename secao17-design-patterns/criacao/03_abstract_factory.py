"""Abstract Factory.

Problema: é preciso criar famílias de objetos que combinam entre si.
Solução: uma fábrica por família, todas com a mesma interface.
"""

from abc import ABC, abstractmethod


class Veiculo(ABC):
    """Veículo de uma zona."""

    def __init__(self, zona: str) -> None:
        self.zona = zona

    @abstractmethod
    def buscar_cliente(self) -> str:
        """Descreve a corrida."""


class VeiculoLuxo(Veiculo):
    """Veículo de luxo."""

    def buscar_cliente(self) -> str:
        return f'Veículo de luxo da zona {self.zona}'


class VeiculoPopular(Veiculo):
    """Veículo popular."""

    def buscar_cliente(self) -> str:
        return f'Veículo popular da zona {self.zona}'


class LuxoZonaNorte(VeiculoLuxo):
    """Luxo da zona norte."""

    def __init__(self) -> None:
        super().__init__('norte')


class PopularZonaNorte(VeiculoPopular):
    """Popular da zona norte."""

    def __init__(self) -> None:
        super().__init__('norte')


class LuxoZonaSul(VeiculoLuxo):
    """Luxo da zona sul."""

    def __init__(self) -> None:
        super().__init__('sul')


class PopularZonaSul(VeiculoPopular):
    """Popular da zona sul."""

    def __init__(self) -> None:
        super().__init__('sul')


class VeiculoFactory(ABC):
    """Fábrica abstrata."""

    @abstractmethod
    def criar_luxo(self) -> VeiculoLuxo:
        """Cria o veículo de luxo da família."""

    @abstractmethod
    def criar_popular(self) -> VeiculoPopular:
        """Cria o veículo popular da família."""


class ZonaNorteFactory(VeiculoFactory):
    """Família da zona norte."""

    def criar_luxo(self) -> VeiculoLuxo:
        return LuxoZonaNorte()

    def criar_popular(self) -> VeiculoPopular:
        return PopularZonaNorte()


class ZonaSulFactory(VeiculoFactory):
    """Família da zona sul."""

    def criar_luxo(self) -> VeiculoLuxo:
        return LuxoZonaSul()

    def criar_popular(self) -> VeiculoPopular:
        return PopularZonaSul()


def atender(fabrica: VeiculoFactory) -> None:
    """Usa qualquer família sem conhecer as classes concretas."""
    print(fabrica.criar_luxo().buscar_cliente())
    print(fabrica.criar_popular().buscar_cliente())


if __name__ == '__main__':
    atender(ZonaNorteFactory())
    atender(ZonaSulFactory())
