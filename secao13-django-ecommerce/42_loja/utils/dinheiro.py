"""Formatação de valores."""

from decimal import Decimal


def formatar_real(valor: Decimal) -> str:
    """Formata no padrão brasileiro: R$ 1.234,56."""
    texto = f'{valor:,.2f}'.translate(str.maketrans(',.', '.,'))
    return f'R$ {texto}'
