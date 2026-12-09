"""Chain of Responsibility.

Problema: quem envia um pedido não deveria saber quem consegue tratá-lo.
Solução: o pedido passa por uma corrente até alguém tratar.
"""

from typing import Optional


class Handler:
    """Elo da corrente."""

    def __init__(
        self, nome: str, letras: str, proximo: Optional['Handler'] = None
    ) -> None:
        self._nome = nome
        self._letras = letras
        self._proximo = proximo

    def tratar(self, letra: str) -> str:
        """Trata a letra ou passa para o próximo."""
        if letra in self._letras:
            return f'{self._nome} tratou {letra}'
        if self._proximo is not None:
            return self._proximo.tratar(letra)
        return f'Ninguém soube tratar {letra}'


class HandlerDesconhecido(Handler):
    """Último elo: trata tudo o que sobrou."""

    def __init__(self) -> None:
        super().__init__('HandlerDesconhecido', '')

    def tratar(self, letra: str) -> str:
        return f'{self._nome}: não conheço {letra}'


if __name__ == '__main__':
    handler_def = Handler('HandlerDEF', 'DEF', HandlerDesconhecido())
    corrente = Handler('HandlerABC', 'ABC', handler_def)
    for letra_atual in 'ABDFX':
        print(corrente.tratar(letra_atual))
