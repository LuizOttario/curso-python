"""Flyweight.

Problema: muitos clientes com o mesmo endereço gastam memória repetindo dados.
Solução: compartilhar a parte igual (intrínseca) e deixar fora o que muda
(extrínseca), como o número e o complemento.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Endereco:
    """Parte compartilhada; congelada porque vários clientes usam a mesma."""

    rua: str
    bairro: str
    cep: str


class EnderecoFactory:
    """Entrega sempre o mesmo objeto para o mesmo endereço."""

    def __init__(self) -> None:
        self._enderecos: dict[tuple[str, str, str], Endereco] = {}

    def obter(self, rua: str, bairro: str, cep: str) -> Endereco:
        """Reaproveita ou cria um endereço."""
        chave = (rua, bairro, cep)
        if chave not in self._enderecos:
            self._enderecos[chave] = Endereco(rua, bairro, cep)
        return self._enderecos[chave]

    def __len__(self) -> int:
        return len(self._enderecos)


@dataclass
class Cliente:
    """Guarda o endereço compartilhado e os dados que são só seus."""

    nome: str
    endereco: Endereco
    numero: str
    complemento: str = ''


if __name__ == '__main__':
    fabrica = EnderecoFactory()
    clientes = [
        Cliente('Luiz', fabrica.obter('Av. Brasil', 'Centro', '30140-000'), '50'),
        Cliente('Maria', fabrica.obter('Av. Brasil', 'Centro', '30140-000'), '250A'),
        Cliente('João', fabrica.obter('Rua B', 'Savassi', '30112-000'), '7', 'ap. 2'),
    ]
    for cliente in clientes:
        print(cliente.nome, cliente.endereco.rua, cliente.numero, cliente.complemento)
    print('Mesmo objeto?', clientes[0].endereco is clientes[1].endereco)
    print(f'{len(clientes)} clientes, {len(fabrica)} endereços na memória')
