"""Simple Factory.

Problema: o app de transporte não deve conhecer cada classe de veículo.
Solução: uma única fábrica decide qual classe criar.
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


class VeiculoFactory:
    """Para um veículo novo, basta registrar a classe aqui."""

    _tipos: dict[str, type[Veiculo]] = {'luxo': CarroLuxo, 'popular': CarroPopular}

    @classmethod
    def criar(cls, tipo: str) -> Veiculo:
        """Cria o veículo do tipo pedido."""
        try:
            return cls._tipos[tipo]()
        except KeyError:
            raise ValueError(f'Tipo de veículo desconhecido: {tipo}') from None


if __name__ == '__main__':
    for tipo_pedido in ('luxo', 'popular'):
        print(VeiculoFactory.criar(tipo_pedido).buscar_cliente())
