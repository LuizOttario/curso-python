"""Bridge.

Problema: combinar 2 controles com 2 aparelhos por herança exigiria 4 classes,
e esse número cresce a cada novidade.
Solução: separar em duas hierarquias ligadas por composição.
"""

from abc import ABC, abstractmethod


class Dispositivo(ABC):
    """Implementação: como o aparelho funciona."""

    def __init__(self) -> None:
        self.ligado = False
        self.volume = 10

    @property
    @abstractmethod
    def nome(self) -> str:
        """Nome do aparelho."""

    def __str__(self) -> str:
        situacao = 'ligado' if self.ligado else 'desligado'
        return f'{self.nome}: {situacao}, volume {self.volume}'


class TV(Dispositivo):
    """Televisão."""

    @property
    def nome(self) -> str:
        return 'TV'


class Radio(Dispositivo):
    """Rádio."""

    @property
    def nome(self) -> str:
        return 'Rádio'


class Controle:
    """Abstração: o que o usuário faz."""

    def __init__(self, dispositivo: Dispositivo) -> None:
        self._dispositivo = dispositivo

    def ligar_desligar(self) -> None:
        """Alterna entre ligado e desligado."""
        self._dispositivo.ligado = not self._dispositivo.ligado

    def aumentar_volume(self) -> None:
        """Aumenta o volume até 100."""
        self._dispositivo.volume = min(100, self._dispositivo.volume + 10)


class ControleComMudo(Controle):
    """Controle mais completo, que serve em qualquer aparelho."""

    def mudo(self) -> None:
        """Zera o volume."""
        self._dispositivo.volume = 0


if __name__ == '__main__':
    tv, radio = TV(), Radio()

    controle_tv = ControleComMudo(tv)
    controle_tv.ligar_desligar()
    controle_tv.mudo()

    controle_radio = Controle(radio)
    controle_radio.ligar_desligar()
    controle_radio.aumentar_volume()

    print(tv, radio, sep='\n')
