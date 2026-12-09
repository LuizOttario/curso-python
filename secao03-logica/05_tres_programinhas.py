"""Exercício 5: par ou ímpar, saudação pela hora e tamanho do nome."""


def par_ou_impar(texto: str) -> str:
    """Diz se o número inteiro digitado é par ou ímpar."""
    try:
        numero = int(texto)
    except ValueError:
        return f'"{texto}" não é um número inteiro'
    return f'{numero} é {"par" if numero % 2 == 0 else "ímpar"}'


def saudacao(texto: str) -> str:
    """Retorna a saudação adequada para a hora (0 a 23)."""
    try:
        hora = int(texto)
    except ValueError:
        return 'Digite a hora como um número inteiro'
    if 0 <= hora <= 11:
        return 'Bom dia'
    if 12 <= hora <= 17:
        return 'Boa tarde'
    if 18 <= hora <= 23:
        return 'Boa noite'
    return 'A hora deve estar entre 0 e 23'


def tamanho_do_nome(nome: str) -> str:
    """Classifica o nome de acordo com a quantidade de letras."""
    if not nome:
        return 'Você não digitou um nome'
    if len(nome) <= 4:
        return 'Seu nome é curto'
    if len(nome) <= 6:
        return 'Seu nome é normal'
    return 'Seu nome é muito grande'


if __name__ == '__main__':
    print(par_ou_impar(input('Digite um número inteiro: ')))
    print(saudacao(input('Que horas são (0-23)? ')))
    print(tamanho_do_nome(input('Digite seu primeiro nome: ').strip()))
