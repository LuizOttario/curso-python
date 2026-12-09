"""Janela principal da calculadora."""

from pathlib import Path

from componentes import Display, GradeDeBotoes
from motor import OPERADORES, calcular, converter, formatar, numero_em_digitacao
from PySide6.QtCore import Qt, Slot
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QLabel, QMainWindow, QMessageBox, QVBoxLayout, QWidget

ICONE = Path(__file__).parent / 'icone.png'


class JanelaPrincipal(QMainWindow):
    """Liga o display, os botões e as regras de cálculo."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle('Calculadora')
        self.setWindowIcon(QIcon(str(ICONE)))

        self._esquerda: float | None = None
        self._operador = ''
        self._mostrando_resultado = False

        self.conta = QLabel()
        self.conta.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.display = Display()
        botoes = GradeDeBotoes()

        central = QWidget()
        layout = QVBoxLayout(central)
        layout.addWidget(self.conta)
        layout.addWidget(self.display)
        layout.addWidget(botoes)
        self.setCentralWidget(central)

        self.display.tecla_pressionada.connect(self.processar)
        botoes.botao_clicado.connect(self.processar)

        self.adjustSize()
        self.setFixedSize(self.size())
        self.display.setFocus()

    @Slot(str)
    def processar(self, tecla: str) -> None:
        """Executa a ação de um botão ou tecla."""
        if tecla == 'C':
            self._limpar()
        elif tecla == '◀':
            self.display.setText(self.display.text()[:-1])
            self._mostrando_resultado = False
        elif tecla == 'N':
            self._inverter_sinal()
        elif tecla == '=':
            self._igual()
        elif tecla in OPERADORES:
            self._escolher_operador(tecla)
        else:
            self._digitar(tecla)

    def _limpar(self) -> None:
        self._esquerda = None
        self._operador = ''
        self._mostrando_resultado = False
        self.display.clear()
        self.conta.clear()

    def _digitar(self, caractere: str) -> None:
        texto = '' if self._mostrando_resultado else self.display.text()
        if numero_em_digitacao(texto + caractere):
            self.display.setText(texto + caractere)
            self._mostrando_resultado = False

    def _inverter_sinal(self) -> None:
        texto = self.display.text()
        self.display.setText(texto[1:] if texto.startswith('-') else f'-{texto}')

    def _escolher_operador(self, operador: str) -> None:
        numero = converter(self.display.text())
        if self._esquerda is not None and numero is not None:
            # Conta encadeada: 2 + 3 + ... resolve 2 + 3 primeiro.
            if not self._igual():
                return
            numero = converter(self.display.text())
        if numero is not None:
            self._esquerda = numero
        if self._esquerda is None:
            return
        self._operador = operador
        self._mostrando_resultado = False
        self.conta.setText(f'{self._esquerda} {operador}')
        self.display.clear()

    def _igual(self) -> bool:
        direita = converter(self.display.text())
        if self._esquerda is None or direita is None:
            return False
        try:
            resultado = calcular(self._esquerda, self._operador, direita)
        except ZeroDivisionError:
            self._mostrar_erro('Não é possível dividir por zero.')
            return False
        except OverflowError:
            self._mostrar_erro('O resultado é grande demais.')
            return False
        except ValueError:
            self._mostrar_erro('Essa conta não tem resultado real.')
            return False
        self.conta.setText(f'{self._esquerda} {self._operador} {direita}')
        self.display.setText(formatar(resultado))
        self._esquerda = None
        self._operador = ''
        self._mostrando_resultado = True
        return True

    def _mostrar_erro(self, mensagem: str) -> None:
        QMessageBox.critical(self, 'Erro', mensagem)
