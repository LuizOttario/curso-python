"""Exercício 6: letra que mais aparece em uma frase, usando while."""

frase = 'O Python é uma linguagem de programação multiparadigma.'


def letra_mais_frequente(texto: str) -> tuple[str, int]:
    """Retorna a letra mais frequente e quantas vezes ela aparece."""
    texto = texto.lower()
    letra_vencedora = ''
    maior_quantidade = 0
    indice = 0

    while indice < len(texto):
        letra = texto[indice]
        indice += 1
        if not letra.isalpha():
            continue
        quantidade = texto.count(letra)
        if quantidade > maior_quantidade:
            letra_vencedora = letra
            maior_quantidade = quantidade

    return letra_vencedora, maior_quantidade


if __name__ == '__main__':
    letra, vezes = letra_mais_frequente(frase)
    print(f'A letra que mais aparece é "{letra}", {vezes} vezes')
