"""Exercício 4: informações sobre o nome digitado."""

nome = input('Digite seu nome: ').strip()
idade = input('Digite sua idade: ').strip()

if nome and idade:
    quantidade_letras = len(nome.replace(' ', ''))
    print(f'Seu nome é {nome}')
    print(f'Seu nome invertido é {nome[::-1]}')
    print(f'Seu nome {"" if " " in nome else "NÃO "}contém espaços')
    print(f'Seu nome tem {quantidade_letras} letras')
    print(f'A primeira letra do seu nome é {nome[0]}')
    print(f'A última letra do seu nome é {nome[-1]}')
else:
    print('Desculpe, você deixou campos vazios.')
