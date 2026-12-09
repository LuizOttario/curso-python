"""Exercício 19: soma os valores de mesma posição de duas listas."""

lista_a = [1, 2, 3, 4, 5, 6, 7]
lista_b = [1, 2, 3, 4]


def somar_com_laco(primeira: list[int], segunda: list[int]) -> list[int]:
    """Soma as listas usando um laço."""
    resultado = []
    for indice in range(min(len(primeira), len(segunda))):
        resultado.append(primeira[indice] + segunda[indice])
    return resultado


def somar_com_zip(primeira: list[int], segunda: list[int]) -> list[int]:
    """Soma as listas usando list comprehension e zip."""
    return [x + y for x, y in zip(primeira, segunda)]


if __name__ == '__main__':
    print(somar_com_laco(lista_a, lista_b))
    print(somar_com_zip(lista_a, lista_b))
