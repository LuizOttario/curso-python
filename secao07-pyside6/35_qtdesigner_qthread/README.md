# Qt Designer + QThread

Janela desenhada no Qt Designer que executa uma tarefa demorada sem travar.

- `janela.ui`: desenho da janela, editável no Qt Designer
- `ui_janela.py`: gerado com `pyside6-uic janela.ui -o ui_janela.py`
- `main.py`: filtro de eventos (Enter, Esc e bloqueio de letras) e thread

## Como rodar

```bash
pip install PySide6
python main.py
```
