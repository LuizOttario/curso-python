"""Filtros de template da loja."""

from collections.abc import Iterable
from decimal import Decimal

from django import template
from pedido.carrinho import Item
from utils.dinheiro import formatar_real

register = template.Library()


@register.filter
def preco(valor: Decimal) -> str:
    """Formata o preço: R$ 1.234,56."""
    return formatar_real(valor)


@register.filter
def quantidade_total(itens: Iterable[Item]) -> int:
    """Soma as quantidades dos itens do carrinho."""
    return sum(item.quantidade for item in itens)


@register.filter
def valor_total(itens: Iterable[Item]) -> Decimal:
    """Soma os subtotais dos itens do carrinho."""
    return sum((item.subtotal for item in itens), Decimal())
