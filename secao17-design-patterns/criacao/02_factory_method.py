"""Factory Method.

Problema: cada zona da cidade tem veículos diferentes.
Solução: a classe base define o uso e as subclasses decidem o que criar.
"""

from abc import ABC, abstractmethod


class Veiculo(ABC):
    """Veículo do app de transporte."""

    @abstractmethod
    def buscar_cliente(self) -> str:
        """Descreve a corrida."""


class CarroLuxo(Veiculo):
    """Carro de luxo."""

    def buscar_cliente(self) -> str:
        return 'Carro de luxo buscando o cliente'


class CarroPopular(Veiculo):
    """Carro popular."""

    def buscar_cliente(self) -> str:
        return 'Carro popular buscando o cliente'


class Moto(Veiculo):
    """Moto."""

    def buscar_cliente(self) -> str:
        return 'Moto buscando o cliente'


class Zona(ABC):
    """Criadora: usa o veículo sem saber a classe dele."""

    def atender(self, tipo: str) -> str:
        """Cria um veículo e busca o cliente."""
        return f'{type(self).__name__}: {self.criar_veiculo(tipo).buscar_cliente()}'

    @abstractmethod
    def criar_veiculo(self, tipo: str) -> Veiculo:
        """Este é o factory method."""


class ZonaNorte(Zona):
    """Tem carros de luxo, carros populares e motos."""

    def criar_veiculo(self, tipo: str) -> Veiculo:
        tipos: dict[str, type[Veiculo]] = {
            'luxo': CarroLuxo,
            'popular': CarroPopular,
            'moto': Moto,
        }
        return tipos[tipo]()


class ZonaSul(Zona):
    """Só tem carros populares."""

    def criar_veiculo(self, tipo: str) -> Veiculo:
        return CarroPopular()


if __name__ == '__main__':
    zonas: list[Zona] = [ZonaNorte(), ZonaSul()]
    for zona in zonas:
        for tipo_pedido in ('luxo', 'moto'):
            print(zona.atender(tipo_pedido))
