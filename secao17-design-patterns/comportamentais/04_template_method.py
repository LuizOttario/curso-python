"""Template Method.

Problema: todas as pizzas seguem os mesmos passos, mas alguns mudam.
Solução: a classe base fixa a ordem e as subclasses preenchem os passos.
"""

from abc import ABC, abstractmethod
from typing import final


class Pizza(ABC):
    """Define o preparo."""

    @final
    def preparar(self) -> None:
        """Template method: a ordem dos passos não muda."""
        print(f'--- {type(self).__name__} ---')
        self.abrir_massa()
        self.adicionar_ingredientes()
        self.antes_de_assar()
        self.assar()

    def abrir_massa(self) -> None:
        """Passo igual para todas."""
        print('Abrindo a massa')

    @abstractmethod
    def adicionar_ingredientes(self) -> None:
        """Passo obrigatório."""

    def antes_de_assar(self) -> None:  # noqa: B027
        """Gancho: passo opcional."""

    def assar(self) -> None:
        """Passo com um padrão, que pode mudar."""
        print('Assando por 15 minutos')


class Mussarela(Pizza):
    """Usa todos os padrões."""

    def adicionar_ingredientes(self) -> None:
        print('Adicionando molho, mussarela e tomate')


class Portuguesa(Pizza):
    """Muda o gancho e o tempo de forno."""

    def adicionar_ingredientes(self) -> None:
        print('Adicionando molho, presunto, ovo, cebola e mussarela')

    def antes_de_assar(self) -> None:
        print('Colocando borda recheada')

    def assar(self) -> None:
        print('Assando por 20 minutos')


if __name__ == '__main__':
    Mussarela().preparar()
    Portuguesa().preparar()
