"""Exercício 3: compara dois números."""


def comparar(primeiro: float, segundo: float) -> str:
    """Diz qual número é o maior ou se são iguais."""
    if primeiro > segundo:
        return f'{primeiro:g} é maior que {segundo:g}'
    if segundo > primeiro:
        return f'{segundo:g} é maior que {primeiro:g}'
    return 'Os dois números são iguais'


if __name__ == '__main__':
    try:
        numero_1 = float(input('Primeiro número: '))
        numero_2 = float(input('Segundo número: '))
    except ValueError:
        print('Digite apenas números.')
    else:
        print(comparar(numero_1, numero_2))
