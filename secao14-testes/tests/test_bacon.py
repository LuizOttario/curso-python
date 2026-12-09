"""Testes de bacon_com_ovos, escritos antes da função."""

import unittest

from aplicacao.bacon import bacon_com_ovos


class TesteBaconComOvos(unittest.TestCase):
    """Testa as combinações de múltiplos."""

    def test_resultados(self) -> None:
        casos = {
            'Bacon com ovos': (15, 30, 45, 0),
            'Bacon': (3, 6, 9, 12),
            'Ovos': (5, 10, 20, 25),
            'Passar fome': (1, 2, 4, 7, 8),
        }
        for esperado, numeros in casos.items():
            for numero in numeros:
                with self.subTest(numero=numero):
                    self.assertEqual(bacon_com_ovos(numero), esperado)

    def test_recusa_o_que_nao_e_inteiro(self) -> None:
        for valor in ('15', 1.5, None, True):
            with self.subTest(valor=valor), self.assertRaises(TypeError):
                bacon_com_ovos(valor)  # type: ignore[arg-type]
