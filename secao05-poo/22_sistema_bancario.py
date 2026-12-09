"""Exercício 22: sistema bancário com os pilares da POO."""

from abc import ABC, abstractmethod


class Conta(ABC):
    """Conta bancária abstrata."""

    def __init__(self, agencia: int, numero: int, saldo: float = 0) -> None:
        self._agencia = agencia
        self._numero = numero
        self._saldo = saldo

    @property
    def agencia(self) -> int:
        """Agência da conta."""
        return self._agencia

    @property
    def numero(self) -> int:
        """Número da conta."""
        return self._numero

    @property
    def saldo(self) -> float:
        """Saldo atual (somente leitura)."""
        return self._saldo

    def depositar(self, valor: float) -> None:
        """Deposita um valor positivo."""
        self._validar_valor(valor)
        self._saldo += valor
        self.detalhes(f'Depósito de R$ {valor:.2f}')

    @abstractmethod
    def sacar(self, valor: float) -> bool:
        """Saca o valor e informa se a operação deu certo."""

    def detalhes(self, mensagem: str = '') -> None:
        """Mostra os dados da conta."""
        print(f'{self!r} {mensagem}'.strip())

    def _sacar_ate(self, valor: float, disponivel: float) -> bool:
        self._validar_valor(valor)
        if valor > disponivel:
            self.detalhes(f'Saque de R$ {valor:.2f} NEGADO')
            return False
        self._saldo -= valor
        self.detalhes(f'Saque de R$ {valor:.2f}')
        return True

    @staticmethod
    def _validar_valor(valor: float) -> None:
        if valor <= 0:
            raise ValueError('O valor deve ser maior que zero')

    def __repr__(self) -> str:
        return (
            f'{type(self).__name__}(agencia={self.agencia}, '
            f'numero={self.numero}, saldo={self.saldo:.2f})'
        )


class ContaPoupanca(Conta):
    """Conta que só permite saque com saldo."""

    def sacar(self, valor: float) -> bool:
        return self._sacar_ate(valor, self.saldo)


class ContaCorrente(Conta):
    """Conta com limite extra para saque."""

    def __init__(
        self, agencia: int, numero: int, saldo: float = 0, limite: float = 0
    ) -> None:
        super().__init__(agencia, numero, saldo)
        self._limite = limite

    @property
    def limite(self) -> float:
        """Limite extra (somente leitura)."""
        return self._limite

    def sacar(self, valor: float) -> bool:
        return self._sacar_ate(valor, self.saldo + self.limite)


class Pessoa:
    """Pessoa com nome e idade."""

    def __init__(self, nome: str, idade: int) -> None:
        self.nome = nome
        self.idade = idade

    @property
    def nome(self) -> str:
        """Nome da pessoa."""
        return self._nome

    @nome.setter
    def nome(self, nome: str) -> None:
        if not nome.strip():
            raise ValueError('O nome não pode ser vazio')
        self._nome = nome.strip()

    @property
    def idade(self) -> int:
        """Idade da pessoa."""
        return self._idade

    @idade.setter
    def idade(self, idade: int) -> None:
        if idade < 0:
            raise ValueError('A idade não pode ser negativa')
        self._idade = idade


class Cliente(Pessoa):
    """Pessoa que pode ter uma conta."""

    def __init__(self, nome: str, idade: int, conta: Conta | None = None) -> None:
        super().__init__(nome, idade)
        self.conta = conta


class Banco:
    """Guarda agências, clientes e contas."""

    def __init__(
        self, agencias: list[int], clientes: list[Cliente], contas: list[Conta]
    ) -> None:
        self.agencias = agencias
        self.clientes = clientes
        self.contas = contas

    def autenticar(self, cliente: Cliente, conta: Conta) -> bool:
        """Confere agência, cliente, conta e o dono da conta."""
        return (
            conta.agencia in self.agencias
            and cliente in self.clientes
            and conta in self.contas
            and cliente.conta is conta
        )


def operar(banco: Banco, cliente: Cliente, conta: Conta) -> None:
    """Deposita e saca somente se o banco autenticar o cliente."""
    if not banco.autenticar(cliente, conta):
        print(f'{cliente.nome}: acesso NEGADO à conta {conta.numero}')
        return
    print(f'{cliente.nome}: acesso autorizado')
    conta.depositar(100)
    conta.sacar(250)
    conta.sacar(1000)


if __name__ == '__main__':
    corrente = ContaCorrente(agencia=111, numero=222, saldo=100, limite=100)
    poupanca = ContaPoupanca(agencia=112, numero=223, saldo=100)
    de_fora = ContaPoupanca(agencia=999, numero=224, saldo=100)

    luiz = Cliente('Luiz', 27, corrente)
    maria = Cliente('Maria', 33, poupanca)
    joao = Cliente('João', 41, de_fora)

    banco = Banco([111, 112], [luiz, maria], [corrente, poupanca])

    operar(banco, luiz, corrente)
    operar(banco, maria, poupanca)
    operar(banco, luiz, poupanca)
    operar(banco, joao, de_fora)

    try:
        corrente.depositar(-10)
    except ValueError as erro:
        print(erro)
