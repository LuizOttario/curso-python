"""Memento.

Problema: desfazer alterações sem expor os detalhes internos do objeto.
Solução: o objeto gera "fotos" do seu estado e outro guarda essas fotos.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Memento:
    """Foto do estado; congelada para ninguém alterar."""

    nome: str
    largura: int
    altura: int


class EditorDeImagem:
    """Quem tem o estado (originator)."""

    def __init__(self, nome: str, largura: int, altura: int) -> None:
        self.nome = nome
        self.largura = largura
        self.altura = altura

    def redimensionar(self, largura: int, altura: int) -> None:
        """Muda o tamanho."""
        self.largura, self.altura = largura, altura

    def converter(self, formato: str) -> None:
        """Muda a extensão."""
        self.nome = f'{self.nome.rsplit(".", 1)[0]}.{formato}'

    def salvar_estado(self) -> Memento:
        """Cria uma foto do estado."""
        return Memento(self.nome, self.largura, self.altura)

    def restaurar(self, memento: Memento) -> None:
        """Volta para o estado da foto."""
        self.nome = memento.nome
        self.largura = memento.largura
        self.altura = memento.altura

    def __str__(self) -> str:
        return f'{self.nome} ({self.largura}x{self.altura})'


class Historico:
    """Quem guarda as fotos (caretaker)."""

    def __init__(self, editor: EditorDeImagem) -> None:
        self._editor = editor
        self._mementos: list[Memento] = []

    def guardar(self) -> None:
        """Guarda o estado atual."""
        self._mementos.append(self._editor.salvar_estado())

    def desfazer(self) -> None:
        """Volta para o último estado guardado."""
        if self._mementos:
            self._editor.restaurar(self._mementos.pop())


if __name__ == '__main__':
    imagem = EditorDeImagem('foto.png', 1920, 1080)
    historico = Historico(imagem)

    historico.guardar()
    imagem.redimensionar(640, 360)
    historico.guardar()
    imagem.converter('jpg')
    print(imagem)

    for _ in range(3):
        historico.desfazer()
        print('Desfez:', imagem)
