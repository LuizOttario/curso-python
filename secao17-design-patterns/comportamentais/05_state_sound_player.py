"""State (sound player).

Problema: o mesmo botão faz coisas diferentes se a música toca ou está pausada.
Solução: cada estado sabe como reagir a cada botão.
"""

from abc import ABC, abstractmethod


class SoundPlayer:
    """Aparelho que delega os botões para o estado atual."""

    def __init__(self, musicas: list[str]) -> None:
        self.musicas = musicas
        self.indice = 0
        self.estado: Estado = Parado(self)

    @property
    def musica(self) -> str:
        """Música atual."""
        return self.musicas[self.indice]

    def apertar_play(self) -> None:
        """Botão de play e pausa."""
        self.estado.play()

    def apertar_stop(self) -> None:
        """Botão de parar."""
        self.estado.stop()

    def apertar_proxima(self) -> None:
        """Botão de próxima música."""
        self.estado.proxima()


class Estado(ABC):
    """Estado do aparelho."""

    def __init__(self, player: SoundPlayer) -> None:
        self._player = player

    @abstractmethod
    def play(self) -> None:
        """Reage ao play."""

    def stop(self) -> None:
        """Para a música."""
        print('Parado')
        self._player.estado = Parado(self._player)

    def proxima(self) -> None:
        """Passa para a próxima música."""
        self._player.indice = (self._player.indice + 1) % len(self._player.musicas)
        print(f'Selecionada: {self._player.musica}')


class Parado(Estado):
    """Nenhuma música tocando."""

    def play(self) -> None:
        print(f'Tocando: {self._player.musica}')
        self._player.estado = Tocando(self._player)

    def stop(self) -> None:
        print('Já está parado')


class Tocando(Estado):
    """Música tocando."""

    def play(self) -> None:
        print('Pausado')
        self._player.estado = Pausado(self._player)

    def proxima(self) -> None:
        super().proxima()
        print(f'Tocando: {self._player.musica}')


class Pausado(Estado):
    """Música pausada."""

    def play(self) -> None:
        print(f'Continuando: {self._player.musica}')
        self._player.estado = Tocando(self._player)


if __name__ == '__main__':
    aparelho = SoundPlayer(['Faixa 1', 'Faixa 2'])
    aparelho.apertar_stop()
    aparelho.apertar_play()
    aparelho.apertar_proxima()
    aparelho.apertar_play()
    aparelho.apertar_play()
    aparelho.apertar_stop()
