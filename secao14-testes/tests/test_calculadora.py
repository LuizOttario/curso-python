"""Testes da calculadora (exercício 7)."""

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from tests.carregar import carregar

calculadora = carregar('secao03-logica/07_calculadora.py')


class TesteCalculadora(unittest.TestCase):
    """Testa as contas e o programa em loop."""

    def test_contas(self) -> None:
        casos = [(2, '+', 3, 5), (2, '-', 3, -1), (2, '*', 3, 6), (3, '/', 2, 1.5)]
        for numero_1, operador, numero_2, esperado in casos:
            with self.subTest(operador=operador):
                resultado = calculadora.calcular(numero_1, operador, numero_2)
                self.assertEqual(resultado, esperado)

    def test_decimais(self) -> None:
        self.assertAlmostEqual(calculadora.calcular(0.1, '+', 0.2), 0.3)

    def test_operador_invalido(self) -> None:
        for operador in ('', '++', '+-', '%', 'a'):
            with self.subTest(operador=operador), self.assertRaises(ValueError):
                calculadora.calcular(1, operador, 1)

    def test_divisao_por_zero(self) -> None:
        with self.assertRaises(ZeroDivisionError):
            calculadora.calcular(1, '/', 0)

    def test_programa(self) -> None:
        entradas = ['x', '1', '0', '/', '2', '3', '+', 's']
        saida = io.StringIO()
        with patch('builtins.input', side_effect=entradas), redirect_stdout(saida):
            calculadora.main()
        self.assertIn('inválidos', saida.getvalue())
        self.assertIn('dividir por zero', saida.getvalue())
        self.assertIn('2 + 3 = 5', saida.getvalue())
