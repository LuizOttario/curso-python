"""Quantidade de itens do carrinho, para o cabeçalho."""

from django.http import HttpRequest

from .carrinho import obter_quantidades


def carrinho(request: HttpRequest) -> dict[str, int]:
    """Disponibiliza o total de unidades no carrinho."""
    return {'itens_no_carrinho': sum(obter_quantidades(request).values())}
