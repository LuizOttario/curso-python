"""Builder.

Problema: criar um usuário com muitos dados opcionais deixa o __init__ confuso.
Solução: um builder monta o objeto passo a passo, e um director guarda as
receitas mais usadas.
"""

from dataclasses import dataclass, field
from typing import Self


@dataclass
class User:
    """Usuário montado pelo builder."""

    nome: str = ''
    sobrenome: str = ''
    idade: int | None = None
    enderecos: list[str] = field(default_factory=list)
    telefones: list[str] = field(default_factory=list)


class UserBuilder:
    """Monta um User; os métodos retornam self para encadear."""

    def __init__(self) -> None:
        self._user = User()

    def com_nome(self, nome: str, sobrenome: str) -> Self:
        """Define o nome completo."""
        self._user.nome = nome
        self._user.sobrenome = sobrenome
        return self

    def com_idade(self, idade: int) -> Self:
        """Define a idade."""
        self._user.idade = idade
        return self

    def com_endereco(self, endereco: str) -> Self:
        """Acrescenta um endereço."""
        self._user.enderecos.append(endereco)
        return self

    def com_telefone(self, telefone: str) -> Self:
        """Acrescenta um telefone."""
        self._user.telefones.append(telefone)
        return self

    def construir(self) -> User:
        """Entrega o usuário e deixa o builder pronto para outro."""
        user, self._user = self._user, User()
        return user


class UserDirector:
    """Receitas prontas."""

    def __init__(self, builder: UserBuilder) -> None:
        self._builder = builder

    def com_idade(self, nome: str, sobrenome: str, idade: int) -> User:
        """Usuário com nome e idade."""
        return self._builder.com_nome(nome, sobrenome).com_idade(idade).construir()

    def com_contato(
        self, nome: str, sobrenome: str, endereco: str, telefone: str
    ) -> User:
        """Usuário com nome, endereço e telefone."""
        return (
            self._builder.com_nome(nome, sobrenome)
            .com_endereco(endereco)
            .com_telefone(telefone)
            .construir()
        )


if __name__ == '__main__':
    director = UserDirector(UserBuilder())
    print(director.com_idade('Luiz', 'Aguiar', 27))
    print(director.com_contato('Maria', 'Silva', 'Av. Brasil, 21', '3198888-7777'))
