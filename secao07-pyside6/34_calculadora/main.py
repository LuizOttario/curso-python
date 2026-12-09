"""Exercício 34: calculadora com PySide6."""

import sys

from estilo import ESTILO
from janela import JanelaPrincipal
from PySide6.QtWidgets import QApplication

if __name__ == '__main__':
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    app.setStyleSheet(ESTILO)
    janela = JanelaPrincipal()
    janela.show()
    sys.exit(app.exec())
