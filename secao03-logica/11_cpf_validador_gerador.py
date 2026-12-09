"""Exercício 11: segundo dígito, validador e gerador de CPF."""

import random
import re


def calcular_digito(digitos: str) -> int:
    """Calcula o próximo dígito verificador (1º ou 2º) do CPF."""
    peso_inicial = len(digitos) + 1
    soma = sum(
        int(digito) * peso
        for digito, peso in zip(digitos, range(peso_inicial, 1, -1), strict=True)
    )
    resto = soma * 10 % 11
    return 0 if resto > 9 else resto


def completar_cpf(nove_digitos: str) -> str:
    """Acrescenta os dois dígitos verificadores aos nove primeiros."""
    dez_digitos = f'{nove_digitos}{calcular_digito(nove_digitos)}'
    return f'{dez_digitos}{calcular_digito(dez_digitos)}'


def validar_cpf(cpf: str) -> bool:
    """Valida um CPF com ou sem pontos e traço."""
    if not re.fullmatch(r'[0-9]{3}\.?[0-9]{3}\.?[0-9]{3}-?[0-9]{2}', cpf.strip()):
        return False
    digitos = re.sub(r'[^0-9]', '', cpf)
    if len(set(digitos)) == 1:
        return False
    return digitos == completar_cpf(digitos[:9])


def formatar_cpf(digitos: str) -> str:
    """Formata 11 dígitos como 000.000.000-00."""
    return f'{digitos[:3]}.{digitos[3:6]}.{digitos[6:9]}-{digitos[9:]}'


def gerar_cpf() -> str:
    """Gera um CPF válido aleatório, já formatado."""
    while True:
        nove_digitos = ''.join(random.choices('0123456789', k=9))
        if len(set(nove_digitos)) > 1:
            return formatar_cpf(completar_cpf(nove_digitos))


if __name__ == '__main__':
    cpf_digitado = input('Digite um CPF: ')
    print(f'{cpf_digitado} é {"válido" if validar_cpf(cpf_digitado) else "inválido"}')
    print(f'Um CPF válido aleatório: {gerar_cpf()}')
