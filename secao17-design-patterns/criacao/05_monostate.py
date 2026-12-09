"""Monostate (Borg).

Problema: várias instâncias precisam ter sempre os mesmos dados.
Solução: todas usam o mesmo dicionário de atributos.
"""

from typing import Any


class Configuracao:
    """As instâncias são diferentes, mas o estado é um só."""

    tema: str
    idioma: str
    _estado: dict[str, Any] = {}

    def __init__(self, **dados: Any) -> None:
        self.__dict__ = self._estado
        self.__dict__.update(dados)


if __name__ == '__main__':
    primeira = Configuracao(tema='claro')
    segunda = Configuracao(idioma='pt-BR')
    segunda.tema = 'escuro'

    print('Mesma instância?', primeira is segunda)
    print('primeira:', vars(primeira))
    print('segunda: ', vars(segunda))
