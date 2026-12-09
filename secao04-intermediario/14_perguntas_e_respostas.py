"""Exercício 14: sistema de perguntas e respostas."""

from typing import TypedDict


class Pergunta(TypedDict):
    """Formato de cada pergunta."""

    Pergunta: str
    Opções: list[str]
    Resposta: str


perguntas: list[Pergunta] = [
    {'Pergunta': 'Quanto é 2+2?', 'Opções': ['1', '3', '4', '5'], 'Resposta': '4'},
    {'Pergunta': 'Quanto é 5*5?', 'Opções': ['25', '55', '10', '51'], 'Resposta': '25'},
    {'Pergunta': 'Quanto é 10/2?', 'Opções': ['4', '5', '2', '1'], 'Resposta': '5'},
]


def main() -> None:
    """Faz as perguntas e mostra o total de acertos."""
    acertos = 0
    for pergunta in perguntas:
        print(f'Pergunta: {pergunta["Pergunta"]}')
        opcoes = pergunta['Opções']
        for indice, opcao in enumerate(opcoes):
            print(f'{indice}) {opcao}')

        escolha = input('Escolha uma opção: ').strip()
        acertou = (
            escolha.isdecimal()
            and int(escolha) < len(opcoes)
            and opcoes[int(escolha)] == pergunta['Resposta']
        )
        if acertou:
            acertos += 1
        print('Acertou!' if acertou else 'Errou!', end='\n\n')

    print(f'Você acertou {acertos} de {len(perguntas)} perguntas.')


if __name__ == '__main__':
    main()
