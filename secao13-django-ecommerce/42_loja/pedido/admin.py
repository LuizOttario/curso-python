"""Admin dos pedidos."""

from django.contrib import admin

from .models import ItemPedido, Pedido


class ItemPedidoInline(admin.TabularInline):
    """Itens dentro do pedido."""

    model = ItemPedido
    extra = 0


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    """Lista de pedidos."""

    list_display = 'id', 'usuario', 'total', 'status'
    list_filter = ('status',)
    inlines = (ItemPedidoInline,)
