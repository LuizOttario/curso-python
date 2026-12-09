"""Exercício 7: calculadora em loop com validação de entrada."""

OPERADORES = '+-*/'


def calcular(numero_1: float, operador: str, numero_2: float) -> float:
    """Faz a conta; levanta ValueError se o operador for inválido."""
    if len(operador) != 1 or operador not in OPERADORES:
        raise ValueError(f'Operador inválido: {operador!r}')
    if operador == '+':
        return numero_1 + numero_2
    if operador == '-':
        return numero_1 - numero_2
    if operador == '*':
        return numero_1 * numero_2
    return numero_1 / numero_2


def main() -> None:
    """Executa a calculadora até o usuário pedir para sair."""
    while True:
        try:
            numero_1 = float(input('Primeiro número: '))
            numero_2 = float(input('Segundo número: '))
        except ValueError:
            print('Um ou ambos os números são inválidos.')
            continue

        operador = input('Operador (+ - * /): ')
        try:
            resultado = calcular(numero_1, operador, numero_2)
        except ValueError as erro:
            print(erro)
            continue
        except ZeroDivisionError:
            print('Não é possível dividir por zero.')
            continue

        print(f'{numero_1:g} {operador} {numero_2:g} = {resultado:g}')

        if input('Quer sair? [s]im: ').strip().lower().startswith('s'):
            break


if __name__ == '__main__':
    main()
