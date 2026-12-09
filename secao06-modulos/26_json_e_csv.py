"""Exercício 26: salva e lê uma lista de dicionários em JSON e CSV."""

import csv
import json
from pathlib import Path

PASTA = Path(__file__).parent / 'saida'
ARQUIVO_JSON = PASTA / 'clientes.json'
ARQUIVO_CSV = PASTA / 'clientes.csv'

clientes: list[dict[str, str | int]] = [
    {'nome': 'Luiz Aguiar', 'endereco': 'Av. Brasil, 21', 'idade': 27},
    {'nome': 'Maria Silva', 'endereco': 'Rua das Flores, 54', 'idade': 33},
    {'nome': 'João "Joca" Conceição', 'endereco': 'Praça da Sé, 1', 'idade': 41},
]

if __name__ == '__main__':
    PASTA.mkdir(exist_ok=True)

    with ARQUIVO_JSON.open('w', encoding='utf-8') as arquivo:
        json.dump(clientes, arquivo, ensure_ascii=False, indent=2)
    with ARQUIVO_JSON.open(encoding='utf-8') as arquivo:
        print('JSON:', *json.load(arquivo), sep='\n  ')

    with ARQUIVO_CSV.open('w', encoding='utf-8', newline='') as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=list(clientes[0]))
        escritor.writeheader()
        escritor.writerows(clientes)
    with ARQUIVO_CSV.open(encoding='utf-8', newline='') as arquivo:
        # No CSV tudo volta como texto, inclusive a idade.
        print('CSV:', *csv.DictReader(arquivo), sep='\n  ')
