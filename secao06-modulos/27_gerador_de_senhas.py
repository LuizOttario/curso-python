"""Exercício 27: gerador de senhas e comparação entre random e secrets."""

import argparse
import random
import secrets
import string


def gerar_senha(tamanho: int, grupos: list[str]) -> str:
    """Gera uma senha com pelo menos um caractere de cada grupo."""
    if not grupos:
        raise ValueError('Escolha pelo menos um tipo de caractere')
    if tamanho < len(grupos):
        raise ValueError(f'O tamanho mínimo é {len(grupos)}')
    todos = ''.join(grupos)
    while True:
        senha = ''.join(secrets.choice(todos) for _ in range(tamanho))
        if all(any(letra in grupo for letra in senha) for grupo in grupos):
            return senha


def comparar_random_e_secrets() -> None:
    """Mostra que random é previsível com a mesma semente; secrets não."""
    sequencias = []
    for _ in range(2):
        gerador = random.Random(42)
        sequencias.append([gerador.randint(1, 100) for _ in range(5)])
    print('random, mesma semente:', *sequencias)
    print('secrets:', [secrets.randbelow(100) + 1 for _ in range(5)])
    print('Use random para simulações e secrets para senhas e tokens.')


def main() -> None:
    """Lê as opções e mostra a senha."""
    parser = argparse.ArgumentParser(description='Gerador de senhas.')
    parser.add_argument('-t', '--tamanho', type=int, default=16)
    parser.add_argument('--sem-maiusculas', action='store_true')
    parser.add_argument('--sem-minusculas', action='store_true')
    parser.add_argument('--sem-numeros', action='store_true')
    parser.add_argument('--sem-simbolos', action='store_true')
    args = parser.parse_args()

    opcoes = [
        (args.sem_maiusculas, string.ascii_uppercase),
        (args.sem_minusculas, string.ascii_lowercase),
        (args.sem_numeros, string.digits),
        (args.sem_simbolos, string.punctuation),
    ]
    grupos = [caracteres for desativado, caracteres in opcoes if not desativado]
    try:
        print('Senha:', gerar_senha(args.tamanho, grupos))
    except ValueError as erro:
        parser.error(str(erro))
    comparar_random_e_secrets()


if __name__ == '__main__':
    main()
