"""Carrinho guardado na sessão.

A sessão só tem {id da variação: quantidade}. Os preços vêm sempre do banco,
então o cliente nunca compra por um preço desatualizado.
"""

from dataclasses import dataclass
from decimal import Decimal

from django.http import HttpRequest
from produto.models import Variacao

CHAVE = 'carrinho'


@dataclass
class Item:
    """Item do carrinho."""

    variacao: Variacao
    quantidade: int

    @property
    def subtotal(self) -> Decimal:
        """Preço final multiplicado pela quantidade."""
        return self.variacao.preco_final * self.quantidade


def obter_quantidades(request: HttpRequest) -> dict[str, int]:
    """Retorna {id da variação: quantidade}."""
    return request.session.get(CHAVE, {})


def definir_quantidade(
    request: HttpRequest, variacao_id: int, quantidade: int
) -> None:
    """Muda a quantidade; zero remove o item."""
    quantidades = obter_quantidades(request)
    if quantidade > 0:
        quantidades[str(variacao_id)] = quantidade
    else:
        quantidades.pop(str(variacao_id), None)
    request.session[CHAVE] = quantidades


def limpar(request: HttpRequest) -> None:
    """Esvazia o carrinho."""
    request.session.pop(CHAVE, None)


def obter_itens(request: HttpRequest, bloquear: bool = False) -> list[Item]:
    """Busca os itens no banco; bloquear trava as linhas até o fim da transação."""
    quantidades = obter_quantidades(request)
    variacoes = Variacao.objects.select_related('produto').filter(pk__in=quantidades)
    if bloquear:
        # A ordem fixa evita deadlock entre dois pedidos simultâneos.
        variacoes = variacoes.select_for_update(of=('self',))
    return [
        Item(variacao, quantidades[str(variacao.pk)])
        for variacao in variacoes.order_by('pk')
    ]
