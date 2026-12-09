"""Mediator.

Problema: se cada pessoa conhecer todas as outras, tudo fica acoplado.
Solução: elas só conhecem a sala, que entrega as mensagens.
"""


class Sala:
    """Mediador do chat."""

    def __init__(self) -> None:
        self._pessoas: dict[str, Pessoa] = {}

    def entrar(self, pessoa: 'Pessoa') -> None:
        """Coloca uma pessoa na sala."""
        self._pessoas[pessoa.nome] = pessoa
        pessoa.sala = self
        self.transmitir('sala', f'{pessoa.nome} entrou')

    def transmitir(self, remetente: str, texto: str) -> None:
        """Envia para todos, menos para quem mandou."""
        for pessoa in self._pessoas.values():
            if pessoa.nome != remetente:
                pessoa.receber(remetente, texto)

    def enviar_direto(self, remetente: str, destino: str, texto: str) -> None:
        """Envia para uma pessoa só."""
        if destino in self._pessoas:
            self._pessoas[destino].receber(f'{remetente} (particular)', texto)
        else:
            self._pessoas[remetente].receber('sala', f'{destino} não está aqui')


class Pessoa:
    """Participante que só conhece a sala."""

    def __init__(self, nome: str) -> None:
        self.nome = nome
        self.sala: Sala | None = None

    def falar(self, texto: str, destino: str = '') -> None:
        """Fala com todos ou com uma pessoa."""
        if self.sala is None:
            print(f'{self.nome} não está em uma sala')
        elif destino:
            self.sala.enviar_direto(self.nome, destino, texto)
        else:
            self.sala.transmitir(self.nome, texto)

    def receber(self, remetente: str, texto: str) -> None:
        """Mostra uma mensagem recebida."""
        print(f'[tela de {self.nome}] {remetente}: {texto}')


if __name__ == '__main__':
    luiz, maria, joao = Pessoa('Luiz'), Pessoa('Maria'), Pessoa('João')
    luiz.falar('alguém aí?')

    sala = Sala()
    for participante in (luiz, maria, joao):
        sala.entrar(participante)
    luiz.falar('Oi, pessoal!')
    maria.falar('Oi, Luiz', destino='Luiz')
    joao.falar('Cadê você?', destino='Ana')
