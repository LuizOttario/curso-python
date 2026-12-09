"""Exercício 21: salva os dados das instâncias em JSON."""

import json

from pessoa import ARQUIVO, Pessoa

pessoas = [Pessoa('Luiz', 27), Pessoa('Maria', 33), Pessoa('João', 41)]

if __name__ == '__main__':
    ARQUIVO.parent.mkdir(exist_ok=True)
    dados = [vars(pessoa) for pessoa in pessoas]
    with ARQUIVO.open('w', encoding='utf-8') as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=2)
    print(f'{len(dados)} pessoas salvas em {ARQUIVO.name}')
