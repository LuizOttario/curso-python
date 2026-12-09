"""State (pedido).

Problema: o que um pedido pode fazer depende da situação dele, e os if/elif
se espalham por todos os métodos.
Solução: cada situação é uma classe, e o pedido delega para ela.
"""


class Estado:
    """Por padrão, nenhuma mudança é permitida."""

    def aprovar(self) -> 'Estado':
        """Tenta aprovar."""
        return self._recusar('aprovar')

    def reprovar(self) -> 'Estado':
        """Tenta reprovar."""
        return self._recusar('reprovar')

    def voltar_a_pendente(self) -> 'Estado':
        """Tenta voltar a pendente."""
        return self._recusar('voltar a pendente')

    def _recusar(self, acao: str) -> 'Estado':
        print(f'Pedido {self} não pode {acao}')
        return self

    def __str__(self) -> str:
        return type(self).__name__.lower()


class Pendente(Estado):
    """Pode ser aprovado ou reprovado."""

    def aprovar(self) -> Estado:
        return Aprovado()

    def reprovar(self) -> Estado:
        return Reprovado()


class Aprovado(Estado):
    """Pode voltar a pendente."""

    def voltar_a_pendente(self) -> Estado:
        return Pendente()


class Reprovado(Estado):
    """Estado final."""


class Pedido:
    """Pedido que muda de comportamento."""

    def __init__(self) -> None:
        self.estado: Estado = Pendente()

    def aprovar(self) -> None:
        """Aprova o pedido."""
        self._mudar(self.estado.aprovar())

    def reprovar(self) -> None:
        """Reprova o pedido."""
        self._mudar(self.estado.reprovar())

    def voltar_a_pendente(self) -> None:
        """Volta o pedido para pendente."""
        self._mudar(self.estado.voltar_a_pendente())

    def _mudar(self, novo: Estado) -> None:
        if novo is not self.estado:
            print(f'{self.estado} -> {novo}')
            self.estado = novo


if __name__ == '__main__':
    pedido = Pedido()
    pedido.aprovar()
    pedido.reprovar()
    pedido.voltar_a_pendente()
    pedido.reprovar()
    pedido.aprovar()
