"""Exercício 10: cálculo do primeiro dígito verificador do CPF."""

NOVE_DIGITOS = '746824890'


def calcular_primeiro_digito(nove_digitos: str) -> int:
    """Calcula o primeiro dígito verificador."""
    soma = 0
    for indice, digito in enumerate(nove_digitos):
        soma += int(digito) * (10 - indice)
    resto = soma * 10 % 11
    return 0 if resto > 9 else resto


if __name__ == '__main__':
    digito = calcular_primeiro_digito(NOVE_DIGITOS)
    print(f'O primeiro dígito de {NOVE_DIGITOS} é {digito}')
