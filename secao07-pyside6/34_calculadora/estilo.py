"""Tema escuro em QSS."""

ESTILO = """
QWidget { background-color: #1e1e2e; color: #cdd6f4; }
QLineEdit { border: 1px solid #45475a; border-radius: 8px; padding: 8px; }
QLineEdit:focus { border-color: #1e81b0; }
QPushButton {
    background-color: #313244; border: none; border-radius: 8px; font-size: 22px;
}
QPushButton:hover { background-color: #45475a; }
QPushButton:pressed { background-color: #585b70; }
QPushButton[especial="true"] { background-color: #1e81b0; color: #ffffff; }
QPushButton[especial="true"]:hover { background-color: #16658a; }
QPushButton[especial="true"]:pressed { background-color: #115270; }
"""
