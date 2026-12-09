"""Exercício 33.2: cria, lê e altera uma planilha com openpyxl."""

from pathlib import Path

from openpyxl import Workbook, load_workbook

ARQUIVO = Path(__file__).parent / 'saida' / 'alunos.xlsx'

alunos: list[tuple[str, int, float]] = [
    ('João', 14, 5.5),
    ('Maria', 13, 9.7),
    ('Luiz', 15, 8.8),
]


def criar() -> None:
    """Cria a planilha com cabeçalho e alunos."""
    pasta_de_trabalho = Workbook()
    planilha = pasta_de_trabalho.create_sheet('Alunos', 0)
    del pasta_de_trabalho['Sheet']
    planilha.append(['Nome', 'Idade', 'Nota'])
    for aluno in alunos:
        planilha.append(aluno)
    pasta_de_trabalho.save(ARQUIVO)


def mostrar() -> None:
    """Imprime todas as linhas da planilha."""
    for linha in load_workbook(ARQUIVO)['Alunos'].iter_rows(values_only=True):
        print(*linha, sep='\t')


def alterar_nota(nome: str, nota: float) -> None:
    """Altera a nota de um aluno e salva de novo."""
    pasta_de_trabalho = load_workbook(ARQUIVO)
    for linha in pasta_de_trabalho['Alunos'].iter_rows(min_row=2):
        if linha[0].value == nome:
            linha[2].value = nota
    pasta_de_trabalho.save(ARQUIVO)


if __name__ == '__main__':
    ARQUIVO.parent.mkdir(exist_ok=True)
    criar()
    mostrar()
    alterar_nota('João', 7.5)
    print('\nDepois de alterar a nota de João:')
    mostrar()
