"""Produtos e variações."""

from decimal import Decimal
from typing import Any

from django.core.validators import MinValueValidator
from django.db import models
from django.urls import reverse
from django.utils.text import slugify
from utils.imagens import redimensionar_imagem

LARGURA_IMAGEM = 800


class Preco(models.DecimalField):
    """Campo de preço, que não aceita valor negativo."""

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('max_digits', 10)
        kwargs.setdefault('decimal_places', 2)
        kwargs.setdefault('validators', [MinValueValidator(0)])
        super().__init__(*args, **kwargs)


class Produto(models.Model):
    """Produto da loja; o preço de venda fica nas variações."""

    class Tipo(models.TextChoices):
        VARIAVEL = 'V', 'Variável'
        SIMPLES = 'S', 'Simples'

    nome = models.CharField(max_length=255)
    descricao_curta = models.TextField('descrição curta', max_length=255)
    descricao_longa = models.TextField('descrição longa')
    imagem = models.ImageField(upload_to='produtos/%Y/%m/', blank=True)
    slug = models.SlugField(unique=True, blank=True, max_length=255)
    preco_marketing = Preco('preço')
    preco_marketing_promocional = Preco(
        'preço promocional', default=0, help_text='Zero para não ter promoção.'
    )
    tipo = models.CharField(max_length=1, choices=Tipo, default=Tipo.VARIAVEL)

    def __str__(self) -> str:
        return self.nome

    def save(self, *args: Any, **kwargs: Any) -> None:
        """Gera o slug e redimensiona a imagem quando ela muda."""
        if not self.slug:
            self.slug = self._gerar_slug()
        nome_antes = self.imagem.name
        super().save(*args, **kwargs)
        # Ao salvar um upload novo, o nome ganha a pasta do upload_to.
        if self.imagem and self.imagem.name != nome_antes:
            redimensionar_imagem(self.imagem, LARGURA_IMAGEM)

    def _gerar_slug(self) -> str:
        base = slugify(self.nome)[:240] or 'produto'
        slug, numero = base, 2
        while Produto.objects.filter(slug=slug).exists():
            slug = f'{base}-{numero}'
            numero += 1
        return slug

    def get_absolute_url(self) -> str:
        """Página do produto."""
        return reverse('produto:detalhe', args=[self.slug])


class Variacao(models.Model):
    """Variação de um produto, com preço e estoque próprios."""

    produto = models.ForeignKey(
        Produto, on_delete=models.CASCADE, related_name='variacoes'
    )
    nome = models.CharField(max_length=50, blank=True)
    preco = Preco('preço')
    preco_promocional = Preco(
        'preço promocional', default=0, help_text='Zero para não ter promoção.'
    )
    estoque = models.PositiveIntegerField(default=1)

    class Meta:
        verbose_name = 'variação'
        verbose_name_plural = 'variações'

    def __str__(self) -> str:
        return self.nome or self.produto.nome

    @property
    def preco_final(self) -> Decimal:
        """Preço promocional, se houver, ou o preço normal."""
        return self.preco_promocional or self.preco
