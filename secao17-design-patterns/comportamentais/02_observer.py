"""Observer.

Problema: vários aparelhos precisam saber quando o clima muda, sem ficar
perguntando o tempo todo.
Solução: a estação avisa todos os observadores inscritos.
"""

from abc import ABC, abstractmethod


class Observador(ABC):
    """Quem recebe os avisos."""

    @abstractmethod
    def atualizar(self, estado: str) -> None:
        """Recebe o novo estado."""


class EstacaoMeteorologica:
    """Observável."""

    def __init__(self) -> None:
        self._observadores: list[Observador] = []
        self._estado = ''

    @property
    def estado(self) -> str:
        """Clima atual."""
        return self._estado

    @estado.setter
    def estado(self, novo: str) -> None:
        if novo != self._estado:
            self._estado = novo
            self._notificar()

    def inscrever(self, observador: Observador) -> None:
        """Passa a avisar o observador."""
        if observador not in self._observadores:
            self._observadores.append(observador)

    def cancelar(self, observador: Observador) -> None:
        """Deixa de avisar o observador."""
        if observador in self._observadores:
            self._observadores.remove(observador)

    def _notificar(self) -> None:
        # Copia a lista, pois um observador pode se cancelar durante o aviso.
        for observador in self._observadores.copy():
            observador.atualizar(self._estado)


class Smartphone(Observador):
    """Celular que mostra o clima."""

    def __init__(self, dono: str) -> None:
        self._dono = dono

    def atualizar(self, estado: str) -> None:
        print(f'Celular de {self._dono}: {estado}')


if __name__ == '__main__':
    estacao = EstacaoMeteorologica()
    luiz, maria = Smartphone('Luiz'), Smartphone('Maria')
    estacao.inscrever(luiz)
    estacao.inscrever(maria)

    estacao.estado = 'sol'
    estacao.estado = 'sol'
    estacao.cancelar(maria)
    estacao.estado = 'chuva'
