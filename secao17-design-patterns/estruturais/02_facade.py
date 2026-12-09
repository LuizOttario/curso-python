"""Façade.

Problema: para usar a estação meteorológica (Observer) é preciso criar e ligar
várias classes.
Solução: uma fachada com uma interface simples esconde essa montagem.
"""

from abc import ABC, abstractmethod


class Observador(ABC):
    """Quem recebe os avisos."""

    @abstractmethod
    def atualizar(self, estado: str) -> None:
        """Recebe o novo estado."""


class Smartphone(Observador):
    """Celular que mostra o clima."""

    def __init__(self, dono: str) -> None:
        self._dono = dono

    def atualizar(self, estado: str) -> None:
        print(f'Celular de {self._dono}: {estado}')


class EstacaoMeteorologica:
    """Observável."""

    def __init__(self) -> None:
        self._observadores: list[Observador] = []

    def inscrever(self, observador: Observador) -> None:
        """Passa a avisar o observador."""
        self._observadores.append(observador)

    def cancelar(self, observador: Observador) -> None:
        """Deixa de avisar o observador."""
        self._observadores.remove(observador)

    def mudar_estado(self, estado: str) -> None:
        """Avisa todos."""
        for observador in self._observadores:
            observador.atualizar(estado)


class ClimaFacade:
    """Interface simples para todo o sistema."""

    def __init__(self) -> None:
        self._estacao = EstacaoMeteorologica()
        self._celulares: dict[str, Smartphone] = {}

    def adicionar_pessoa(self, nome: str) -> None:
        """Cria e inscreve o celular da pessoa."""
        if nome not in self._celulares:
            self._celulares[nome] = Smartphone(nome)
            self._estacao.inscrever(self._celulares[nome])

    def remover_pessoa(self, nome: str) -> None:
        """Cancela os avisos da pessoa."""
        celular = self._celulares.pop(nome, None)
        if celular is not None:
            self._estacao.cancelar(celular)

    def anunciar(self, clima: str) -> None:
        """Avisa todos sobre o clima."""
        self._estacao.mudar_estado(clima)


if __name__ == '__main__':
    clima = ClimaFacade()
    clima.adicionar_pessoa('Luiz')
    clima.adicionar_pessoa('Maria')
    clima.anunciar('sol')
    clima.remover_pessoa('Maria')
    clima.anunciar('chuva')
