"""Classe e caminho do arquivo usados para salvar e carregar."""

from pathlib import Path

ARQUIVO = Path(__file__).parent / 'saida' / 'pessoas.json'


class Pessoa:
    """Pessoa com nome e idade."""

    def __init__(self, nome: str, idade: int) -> None:
        self.nome = nome
        self.idade = idade

    def __repr__(self) -> str:
        return f'Pessoa(nome={self.nome!r}, idade={self.idade!r})'
