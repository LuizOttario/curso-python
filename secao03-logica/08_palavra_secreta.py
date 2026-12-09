"""Exercício 8: jogo da palavra secreta."""

PALAVRA_SECRETA = 'perfume'


def mascarar(palavra: str, letras_acertadas: set[str]) -> str:
    """Troca por * as letras que ainda não foram descobertas."""
    return ''.join(letra if letra in letras_acertadas else '*' for letra in palavra)


def main() -> None:
    """Executa o jogo até a palavra ser descoberta."""
    letras_acertadas: set[str] = set()
    tentativas = 0

    while True:
        letra = input('Digite uma letra: ').strip().lower()
        if len(letra) != 1 or not letra.isalpha():
            print('Digite apenas uma letra.')
            continue

        tentativas += 1
        if letra in PALAVRA_SECRETA:
            letras_acertadas.add(letra)

        palavra_formada = mascarar(PALAVRA_SECRETA, letras_acertadas)
        print(f'Palavra: {palavra_formada}')

        if palavra_formada == PALAVRA_SECRETA:
            print('VOCÊ GANHOU!')
            print(f'Tentativas: {tentativas}')
            break


if __name__ == '__main__':
    main()
