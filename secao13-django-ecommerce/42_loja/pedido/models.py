"""Pedidos e seus itens."""

from decimal import Decimal

from django.conf import settings
from django.db import models
from produto.models import Preco


class Pedido(models.Model):
    """Pedido de um usuário."""

    class Status(models.TextChoices):
        APROVADO = 'A', 'Aprovado'
        CRIADO = 'C', 'Criado'
        REPROVADO = 'R', 'Reprovado'
        PENDENTE = 'P', 'Pendente'
        ENVIADO = 'E', 'Enviado'
        FINALIZADO = 'F', 'Finalizado'

    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        verbose_name='usuário',
        on_delete=models.CASCADE,
        related_name='pedidos',
    )
    total = Preco()
    quantidade_total = models.PositiveIntegerField()
    status = models.CharField(max_length=1, choices=Status, default=Status.CRIADO)

    def __str__(self) -> str:
        return f'Pedido nº {self.pk}'


class ItemPedido(models.Model):
    """Cópia dos dados do produto no momento da compra."""

    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name='itens')
    produto = models.CharField(max_length=255)
    produto_id = models.PositiveIntegerField()
    variacao = models.CharField('variação', max_length=255)
    variacao_id = models.PositiveIntegerField()
    preco = Preco('preço')
    preco_promocional = Preco('preço promocional', default=0)
    quantidade = models.PositiveIntegerField()
    imagem = models.CharField(max_length=2000, blank=True)

    class Meta:
        verbose_name = 'item do pedido'
        verbose_name_plural = 'itens do pedido'

    def __str__(self) -> str:
        return f'{self.quantidade}x {self.produto}'

    @property
    def subtotal(self) -> Decimal:
        """Preço pago pelo item."""
        return (self.preco_promocional or self.preco) * self.quantidade
