"""Testes de Pessoa, sem acessar a internet."""

import unittest
from unittest.mock import patch

from aplicacao.pessoa import Pessoa


class TestePessoa(unittest.TestCase):
    """Simula a requisição com patch."""

    def setUp(self) -> None:
        self.pessoa = Pessoa('Luiz', 'Aguiar')

    def test_atributos(self) -> None:
        self.assertEqual(self.pessoa.nome, 'Luiz')
        self.assertEqual(self.pessoa.sobrenome, 'Aguiar')
        self.assertFalse(self.pessoa.dados_obtidos)

    def test_sucesso(self) -> None:
        with patch('aplicacao.pessoa.requests.get') as requisicao:
            requisicao.return_value.ok = True
            self.assertEqual(self.pessoa.obter_todos_os_dados(), 'CONECTADO')
        requisicao.assert_called_once()
        self.assertTrue(self.pessoa.dados_obtidos)

    def test_falha_depois_de_sucesso(self) -> None:
        with patch('aplicacao.pessoa.requests.get') as requisicao:
            requisicao.return_value.ok = True
            self.pessoa.obter_todos_os_dados()
            requisicao.return_value.ok = False
            self.assertEqual(self.pessoa.obter_todos_os_dados(), 'ERRO 404')
        self.assertFalse(self.pessoa.dados_obtidos)
