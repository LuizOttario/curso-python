"""Testes do validador de CPF (exercício 11)."""

import unittest

from tests.carregar import carregar

cpf = carregar('secao03-logica/11_cpf_validador_gerador.py')


class TesteCpf(unittest.TestCase):
    """Testa a validação e a geração de CPF."""

    def test_validos(self) -> None:
        for valor in ('746.824.890-70', '74682489070', '529.982.247-25'):
            with self.subTest(cpf=valor):
                self.assertTrue(cpf.validar_cpf(valor))

    def test_invalidos(self) -> None:
        invalidos = ('746.824.890-71', '111.111.111-11', '123', '', 'abc.def.ghi-jk')
        for valor in invalidos:
            with self.subTest(cpf=valor):
                self.assertFalse(cpf.validar_cpf(valor))

    def test_digito(self) -> None:
        self.assertEqual(cpf.calcular_digito('746824890'), 7)
        self.assertEqual(cpf.calcular_digito('7468248907'), 0)

    def test_gerados_sao_validos(self) -> None:
        for _ in range(200):
            gerado = cpf.gerar_cpf()
            self.assertRegex(gerado, r'^\d{3}\.\d{3}\.\d{3}-\d{2}$')
            self.assertTrue(cpf.validar_cpf(gerado), gerado)
