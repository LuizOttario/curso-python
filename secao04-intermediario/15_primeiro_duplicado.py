"""Exercício 15: primeiro número duplicado, pela segunda ocorrência."""


def encontrar_primeiro_duplicado(numeros: list[int]) -> int:
    """Retorna o primeiro número que se repete ou -1 se não houver."""
    vistos: set[int] = set()
    for numero in numeros:
        if numero in vistos:
            return numero
        vistos.add(numero)
    return -1


listas = [
    [1, 2, 3, 3, 2, 1],
    [1, 2, 3, 4, 5, 6],
    [5, 1, 2, 3, 5],
    [9, 1, 8, 9, 9, 7, 2, 1, 6, 8],
    [],
]

if __name__ == '__main__':
    for lista in listas:
        print(lista, '->', encontrar_primeiro_duplicado(lista))
