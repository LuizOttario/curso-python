"""Proxy (virtual, com cache).

Problema: buscar todos os dados de um usuário é lento e nem sempre necessário.
Solução: o proxy tem a mesma interface, mas só busca quando alguém pede e
guarda o resultado.
"""

import time
from abc import ABC, abstractmethod


class Usuario(ABC):
    """Interface comum ao objeto real e ao proxy."""

    nome: str

    @abstractmethod
    def obter_enderecos(self) -> list[str]:
        """Retorna os endereços."""


class UsuarioReal(Usuario):
    """Objeto pesado: a criação simula uma busca lenta."""

    def __init__(self, nome: str) -> None:
        print(f'(buscando os dados de {nome} no banco...)')
        time.sleep(1)
        self.nome = nome
        self._enderecos = ['Av. Brasil, 21', 'Rua das Flores, 54']

    def obter_enderecos(self) -> list[str]:
        return self._enderecos


class UsuarioProxy(Usuario):
    """Só cria o usuário real quando precisa."""

    def __init__(self, nome: str) -> None:
        self.nome = nome
        self._real: UsuarioReal | None = None

    def obter_enderecos(self) -> list[str]:
        if self._real is None:
            self._real = UsuarioReal(self.nome)
        return self._real.obter_enderecos()


if __name__ == '__main__':
    usuario = UsuarioProxy('Luiz')
    print('Nome, sem esperar:', usuario.nome)
    for tentativa in ('Primeira vez', 'Segunda vez'):
        inicio = time.perf_counter()
        enderecos = usuario.obter_enderecos()
        print(f'{tentativa} ({time.perf_counter() - inicio:.1f}s): {enderecos}')
