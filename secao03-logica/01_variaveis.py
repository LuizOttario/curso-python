"""Exercício 1: variáveis e tipos de dados."""

from datetime import date

nome: str = 'Luiz'
sobrenome: str = 'Aguiar'
idade: int = 27
ano_nascimento: int = date.today().year - idade
maior_de_idade: bool = idade >= 18
altura_metros: float = 1.80

print(f'Nome: {nome}')
print(f'Sobrenome: {sobrenome}')
print(f'Idade: {idade}')
print(f'Ano de nascimento: {ano_nascimento}')
print(f'É maior de idade? {maior_de_idade}')
print(f'Altura em metros: {altura_metros:.2f}')
