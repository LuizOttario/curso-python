# Exercício 43: testes e TDD

- `aplicacao/`: funções e classes criadas com TDD
- `tests/`: testes delas, do validador de CPF e da calculadora da seção 3

## Como rodar

Dentro desta pasta:

```bash
pip install requests
python -m unittest
python aplicacao/conversoes.py   # asserts e doctests
mypy --strict aplicacao          # type hints
```
