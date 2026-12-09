"""Classe criada com TDD, que depende de uma requisição HTTP."""

import requests

URL = 'https://example.com/'


class Pessoa:
    """Pessoa que busca seus dados na internet."""

    def __init__(self, nome: str, sobrenome: str) -> None:
        self.nome = nome
        self.sobrenome = sobrenome
        self.dados_obtidos = False

    def obter_todos_os_dados(self) -> str:
        """Faz a requisição e registra se ela deu certo."""
        resposta = requests.get(URL, timeout=10)
        self.dados_obtidos = resposta.ok
        return 'CONECTADO' if resposta.ok else 'ERRO 404'
