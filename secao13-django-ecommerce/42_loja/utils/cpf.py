"""Validação de CPF."""

import re

from django.core.exceptions import ValidationError


def _digito(digitos: str) -> str:
    pesos = range(len(digitos) + 1, 1, -1)
    soma = sum(int(numero) * peso for numero, peso in zip(digitos, pesos))
    resto = soma * 10 % 11
    return '0' if resto > 9 else str(resto)


def limpar_cpf(cpf: str) -> str:
    """Valida o CPF e retorna só os dígitos."""
    digitos = re.sub(r'[.\-\s]', '', cpf)
    if re.fullmatch(r'[0-9]{11}', digitos) and len(set(digitos)) > 1:
        nove = digitos[:9]
        dez = nove + _digito(nove)
        if digitos == dez + _digito(dez):
            return digitos
    raise ValidationError('Digite um CPF válido.')
