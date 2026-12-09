"""Display e grade de botões."""

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QKeyEvent
from PySide6.QtWidgets import QGridLayout, QLineEdit, QPushButton, QWidget

TECLAS = (
    ('C', '◀', '^', '/'),
    ('7', '8', '9', '*'),
    ('4', '5', '6', '-'),
    ('1', '2', '3', '+'),
    ('N', '0', '.', '='),
)
TECLAS_ESPECIAIS = {
    Qt.Key.Key_Return: '=',
    Qt.Key.Key_Enter: '=',
    Qt.Key.Key_Backspace: '◀',
    Qt.Key.Key_Delete: '◀',
    Qt.Key.Key_Escape: 'C',
}
# O ^ é tecla morta em teclados brasileiros; P serve de atalho.
ATALHOS = {',': '.', 'p': '^', 'c': 'C', 'n': 'N'}


class Display(QLineEdit):
    """Mostra o número atual e transforma teclas em Signals."""

    tecla_pressionada = Signal(str)

    def __init__(self) -> None:
        super().__init__()
        fonte = self.font()
        fonte.setPixelSize(40)
        self.setFont(fonte)
        self.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.setMinimumHeight(80)
        self.setContextMenuPolicy(Qt.ContextMenuPolicy.NoContextMenu)
        self.setReadOnly(True)
        self.setAccessibleName('Display da calculadora')

    def keyPressEvent(self, evento: QKeyEvent) -> None:
        """Emite a tecla equivalente ao botão; ignora as demais."""
        tecla = TECLAS_ESPECIAIS.get(Qt.Key(evento.key()))
        if tecla is None:
            texto = evento.text().lower()
            tecla = ATALHOS.get(texto, texto)
        if tecla and any(tecla in linha for linha in TECLAS):
            self.tecla_pressionada.emit(tecla)
            evento.accept()
        else:
            evento.ignore()


class GradeDeBotoes(QWidget):
    """Botões da calculadora."""

    botao_clicado = Signal(str)

    def __init__(self) -> None:
        super().__init__()
        grade = QGridLayout(self)
        grade.setContentsMargins(0, 0, 0, 0)
        for linha, textos in enumerate(TECLAS):
            for coluna, texto in enumerate(textos):
                grade.addWidget(self._criar_botao(texto), linha, coluna)

    def _criar_botao(self, texto: str) -> QPushButton:
        botao = QPushButton(texto)
        botao.setMinimumSize(72, 64)
        # Sem foco nos botões, o teclado sempre chega ao display.
        botao.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        botao.setProperty('especial', not (texto.isdigit() or texto == '.'))
        botao.clicked.connect(lambda: self.botao_clicado.emit(texto))
        return botao
