"""Command.

Problema: o controle remoto não deve saber como cada lâmpada funciona, e
precisa desfazer o que fez.
Solução: cada ação é um objeto com executar e desfazer.
"""

from abc import ABC, abstractmethod


class Lampada:
    """Quem faz o trabalho de verdade (receiver)."""

    def __init__(self, nome: str) -> None:
        self.nome = nome
        self.ligada = False
        self.cor = 'branca'

    def mudar(self, ligada: bool) -> None:
        """Liga ou desliga."""
        self.ligada = ligada
        print(f'{self.nome}: {"ligada" if ligada else "desligada"}')

    def mudar_cor(self, cor: str) -> None:
        """Muda a cor."""
        self.cor = cor
        print(f'{self.nome}: cor {cor}')


class Comando(ABC):
    """Interface dos comandos."""

    @abstractmethod
    def executar(self) -> None:
        """Faz a ação."""

    @abstractmethod
    def desfazer(self) -> None:
        """Volta ao estado anterior."""


class Ligar(Comando):
    """Liga uma lâmpada."""

    def __init__(self, lampada: Lampada) -> None:
        self._lampada = lampada

    def executar(self) -> None:
        self._lampada.mudar(True)

    def desfazer(self) -> None:
        self._lampada.mudar(False)


class MudarCor(Comando):
    """Muda a cor e lembra a anterior."""

    def __init__(self, lampada: Lampada, cor: str) -> None:
        self._lampada = lampada
        self._cor = cor
        self._cor_anterior = lampada.cor

    def executar(self) -> None:
        self._cor_anterior = self._lampada.cor
        self._lampada.mudar_cor(self._cor)

    def desfazer(self) -> None:
        self._lampada.mudar_cor(self._cor_anterior)


class ControleRemoto:
    """Executa comandos sem conhecer as lâmpadas (invoker)."""

    def __init__(self) -> None:
        self._botoes: dict[str, Comando] = {}
        self._historico: list[Comando] = []

    def configurar(self, botao: str, comando: Comando) -> None:
        """Associa um comando a um botão."""
        self._botoes[botao] = comando

    def apertar(self, botao: str) -> None:
        """Executa o comando do botão."""
        comando = self._botoes[botao]
        comando.executar()
        self._historico.append(comando)

    def desfazer(self) -> None:
        """Desfaz a última ação."""
        if self._historico:
            self._historico.pop().desfazer()


if __name__ == '__main__':
    sala = Lampada('Sala')
    controle = ControleRemoto()
    controle.configurar('A', Ligar(sala))
    controle.configurar('B', MudarCor(sala, 'azul'))

    controle.apertar('A')
    controle.apertar('B')
    print('Desfazendo:')
    controle.desfazer()
    controle.desfazer()
    controle.desfazer()
