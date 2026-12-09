"""Testes da calculadora: python -m unittest."""

import os
import unittest
from unittest.mock import patch

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from janela import JanelaPrincipal  # noqa: E402
from PySide6.QtCore import Qt  # noqa: E402
from PySide6.QtTest import QTest  # noqa: E402
from PySide6.QtWidgets import QApplication, QPushButton  # noqa: E402

app = QApplication.instance() or QApplication([])


class TesteCalculadora(unittest.TestCase):
    """Usa a calculadora como o usuário usaria."""

    def setUp(self) -> None:
        self.janela = JanelaPrincipal()

    def clicar(self, teclas: str) -> str:
        """Clica nos botões e retorna o texto do display."""
        botoes = {b.text(): b for b in self.janela.findChildren(QPushButton)}
        for tecla in teclas:
            botoes[tecla].click()
        return self.janela.display.text()

    def test_contas(self) -> None:
        casos = {
            '2+3=': '5', '9-12=': '-3', '6*7=': '42', '8/5=': '1.6',
            '2^10=': '1024', '2+3*4=': '20', '2+3=*2=': '10', '2+3=7': '7',
            '1.5.2+1=': '2.52', '5N+2=': '-3', '12◀+1=': '2', '2+3C': '',
            '2+-1=': '1', '+5': '5', '.1+.2=': '0.3', '2+=': '',
        }
        for teclas, esperado in casos.items():
            with self.subTest(teclas=teclas):
                self.janela.processar('C')
                self.assertEqual(self.clicar(teclas), esperado)

    def test_mostra_a_conta(self) -> None:
        self.clicar('2+3=')
        self.assertEqual(self.janela.conta.text(), '2.0 + 3.0')

    def test_erros_mostram_aviso(self) -> None:
        for teclas in ('5/0=', '99^999=', '4N^.5=', '5/0+'):
            with self.subTest(teclas=teclas):
                self.janela.processar('C')
                with patch('janela.QMessageBox.critical') as aviso:
                    self.clicar(teclas)
                aviso.assert_called_once()

    def test_teclado(self) -> None:
        QTest.keyClicks(self.janela.display, '12,5*2x')
        QTest.keyClick(self.janela.display, Qt.Key.Key_Return)
        self.assertEqual(self.janela.display.text(), '25')
        QTest.keyClick(self.janela.display, Qt.Key.Key_Backspace)
        self.assertEqual(self.janela.display.text(), '2')
        QTest.keyClick(self.janela.display, Qt.Key.Key_Escape)
        self.assertEqual(self.janela.display.text(), '')


if __name__ == '__main__':
    unittest.main()
