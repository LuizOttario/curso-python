"""Admin dos produtos."""

from django.contrib import admin
from utils.dinheiro import formatar_real

from .models import Produto, Variacao


class VariacaoInline(admin.TabularInline):
    """Variações dentro do produto."""

    model = Variacao
    min_num = 1
    extra = 0


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    """Lista de produtos."""

    list_display = 'nome', 'descricao_curta', 'preco_formatado'
    search_fields = ('nome',)
    inlines = (VariacaoInline,)

    @admin.display(description='preço', ordering='preco_marketing')
    def preco_formatado(self, produto: Produto) -> str:
        """Preço no formato brasileiro."""
        return formatar_real(produto.preco_marketing)
