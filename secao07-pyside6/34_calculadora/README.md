# Calculadora com PySide6

Calculadora com interface gráfica, tema escuro e suporte a teclado.

## Como rodar

```bash
pip install -r requirements.txt
python main.py
```

## Teclado

| Tecla | Ação |
|---|---|
| números, `.` ou `,` | digita |
| `+ - * /` e `^` ou `P` | operadores |
| `Enter` ou `=` | calcula |
| `Backspace` ou `Delete` | apaga o último caractere |
| `Esc` ou `C` | limpa tudo |
| `N` | inverte o sinal |

## Organização

- `motor.py`: regras de cálculo, sem interface
- `componentes.py`: display e grade de botões
- `janela.py`: janela principal
- `estilo.py`: tema em QSS

## Testes

```bash
python -m unittest
```

## Gerar o executável

```bash
pip install pyinstaller
pyinstaller --noconfirm --windowed --name calculadora --icon icone.png --add-data "icone.png:." main.py
```

O resultado fica em `dist/calculadora/`.
