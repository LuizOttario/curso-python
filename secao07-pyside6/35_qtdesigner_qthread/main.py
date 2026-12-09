"""Exercício 35: janela do Qt Designer, eventFilter e QThread.

Depois de editar janela.ui: pyside6-uic janela.ui -o ui_janela.py
"""

import sys
import time

from PySide6.QtCore import QEvent, QObject, Qt, QThread, Signal, Slot
from PySide6.QtGui import QCloseEvent, QKeyEvent
from PySide6.QtWidgets import QApplication, QMainWindow
from ui_janela import Ui_JanelaPrincipal


class Trabalhador(QObject):
    """Faz a tarefa demorada fora da thread da interface."""

    progresso = Signal(int, int)
    terminado = Signal()

    def __init__(self, passos: int) -> None:
        super().__init__()
        self._passos = passos

    @Slot()
    def executar(self) -> None:
        """Simula uma tarefa demorada."""
        for passo in range(1, self._passos + 1):
            if QThread.currentThread().isInterruptionRequested():
                break
            time.sleep(1)
            self.progresso.emit(passo, self._passos)
        self.terminado.emit()


class JanelaPrincipal(QMainWindow, Ui_JanelaPrincipal):
    """Janela desenhada no Qt Designer."""

    def __init__(self) -> None:
        super().__init__()
        self.setupUi(self)
        self._thread: QThread | None = None
        self._trabalhador: Trabalhador | None = None
        self.botao.clicked.connect(self.iniciar)
        self.campo.installEventFilter(self)

    def eventFilter(self, objeto: QObject, evento: QEvent) -> bool:
        """Enter inicia a tarefa, Esc limpa e letras são bloqueadas."""
        if objeto is self.campo and isinstance(evento, QKeyEvent):
            if evento.type() == QEvent.Type.KeyPress:
                if evento.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
                    self.botao.click()
                    return True
                if evento.key() == Qt.Key.Key_Escape:
                    self.campo.clear()
                    return True
                if evento.text().isalpha():
                    return True
        return super().eventFilter(objeto, evento)

    @Slot()
    def iniciar(self) -> None:
        """Cria a thread e move o trabalhador para ela."""
        texto = self.campo.text().strip()
        if not texto.isdecimal() or not 1 <= int(texto) <= 60:
            self.rotulo.setText('Digite um número inteiro de 1 a 60.')
            return

        self.botao.setEnabled(False)
        self.rotulo.setText('Começando... a janela continua respondendo.')

        self._thread = QThread(self)
        self._trabalhador = Trabalhador(int(texto))
        self._trabalhador.moveToThread(self._thread)
        self._thread.started.connect(self._trabalhador.executar)
        self._trabalhador.progresso.connect(self.mostrar_progresso)
        # Direta: encerra a thread mesmo se a janela já estiver fechando.
        self._trabalhador.terminado.connect(
            self._thread.quit, Qt.ConnectionType.DirectConnection
        )
        self._thread.finished.connect(self.terminar)
        self._thread.start()

    @Slot(int, int)
    def mostrar_progresso(self, passo: int, total: int) -> None:
        """Atualiza o texto da janela."""
        self.rotulo.setText(f'Passo {passo} de {total}')

    @Slot()
    def terminar(self) -> None:
        """Libera a thread e reativa o botão."""
        if self._thread is not None:
            self._thread.deleteLater()
        self._thread = None
        self._trabalhador = None
        self.rotulo.setText('Tarefa concluída!')
        self.botao.setEnabled(True)

    def closeEvent(self, evento: QCloseEvent) -> None:
        """Espera a thread terminar antes de fechar."""
        if self._thread is not None:
            self._thread.requestInterruption()
            self._thread.quit()
            self._thread.wait()
        super().closeEvent(evento)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    janela = JanelaPrincipal()
    janela.show()
    sys.exit(app.exec())
