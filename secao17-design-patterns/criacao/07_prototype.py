"""Prototype.

Problema: criar objetos parecidos repete trabalho, e copiar a referência faz
um objeto alterar o outro.
Solução: o próprio objeto sabe se clonar, com deepcopy.
"""

from copy import deepcopy
from dataclasses import dataclass, field
from typing import Any, Self


@dataclass
class Endereco:
    """Endereço de uma pessoa."""

    rua: str
    numero: int


@dataclass
class Pessoa:
    """Pessoa que pode ser clonada."""

    nome: str
    sobrenome: str
    enderecos: list[Endereco] = field(default_factory=list)

    def clonar(self, **alteracoes: Any) -> Self:
        """Retorna uma cópia independente, com as alterações pedidas."""
        clone = deepcopy(self)
        for nome, valor in alteracoes.items():
            setattr(clone, nome, valor)
        return clone


if __name__ == '__main__':
    luiz = Pessoa('Luiz', 'Aguiar', [Endereco('Av. Brasil', 21)])
    ana = luiz.clonar(nome='Ana')
    ana.enderecos[0].numero = 999
    print(luiz)
    print(ana)
