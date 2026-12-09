"""Adapter.

Problema: um controle novo tem uma interface diferente da que o jogo usa.
Solução: um adaptador traduz uma interface para a outra.
"""

from abc import ABC, abstractmethod


class Controle(ABC):
    """Interface que o jogo conhece."""

    @abstractmethod
    def cima(self) -> str:
        """Move para cima."""

    @abstractmethod
    def baixo(self) -> str:
        """Move para baixo."""


class ControlePadrao(Controle):
    """Controle comum."""

    def cima(self) -> str:
        return 'subindo'

    def baixo(self) -> str:
        return 'descendo'


class ControleDeMovimento:
    """Biblioteca externa, que não podemos mudar."""

    def inclinar(self, graus: int) -> str:
        """Responde à inclinação do aparelho."""
        return f'inclinado {graus} graus'


class AdaptadorDeMovimento(Controle):
    """Faz o controle de movimento parecer um controle comum."""

    def __init__(self, controle: ControleDeMovimento) -> None:
        self._controle = controle

    def cima(self) -> str:
        return self._controle.inclinar(45)

    def baixo(self) -> str:
        return self._controle.inclinar(-45)


def jogar(controle: Controle) -> None:
    """O jogo funciona com qualquer Controle."""
    print(controle.cima(), controle.baixo(), sep=' / ')


if __name__ == '__main__':
    jogar(ControlePadrao())
    jogar(AdaptadorDeMovimento(ControleDeMovimento()))
