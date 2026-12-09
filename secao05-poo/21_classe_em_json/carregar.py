"""Exercício 21: recria as instâncias a partir do JSON."""

import json

from pessoa import ARQUIVO, Pessoa

if __name__ == '__main__':
    try:
        with ARQUIVO.open(encoding='utf-8') as arquivo:
            pessoas = [Pessoa(**dados) for dados in json.load(arquivo)]
    except FileNotFoundError:
        print('Rode salvar.py antes de carregar.')
    else:
        for pessoa in pessoas:
            print(pessoa)
