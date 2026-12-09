"""Configurações do site."""

from typing import Any

from django.db import models
from utils.images import redimensionar_imagem
from utils.validators import validar_png

LARGURA_FAVICON = 32


class SiteSetup(models.Model):
    """Configuração geral (o admin permite apenas uma)."""

    title = models.CharField('título', max_length=65)
    description = models.CharField('descrição', max_length=255)
    show_header = models.BooleanField('mostrar cabeçalho', default=True)
    show_search = models.BooleanField('mostrar busca', default=True)
    show_menu = models.BooleanField('mostrar menu', default=True)
    show_description = models.BooleanField('mostrar descrição', default=True)
    show_pagination = models.BooleanField('mostrar paginação', default=True)
    show_footer = models.BooleanField('mostrar rodapé', default=True)
    favicon = models.ImageField(
        upload_to='favicon/%Y/%m/', blank=True, validators=[validar_png]
    )

    class Meta:
        verbose_name = 'configuração do site'
        verbose_name_plural = 'configurações do site'

    def __str__(self) -> str:
        return self.title

    def save(self, *args: Any, **kwargs: Any) -> None:
        """Redimensiona o favicon quando ele muda."""
        nome_antes = self.favicon.name
        super().save(*args, **kwargs)
        # Ao salvar um upload novo, o nome ganha a pasta do upload_to.
        if self.favicon and self.favicon.name != nome_antes:
            redimensionar_imagem(self.favicon, LARGURA_FAVICON)


class MenuLink(models.Model):
    """Link do menu."""

    text = models.CharField('texto', max_length=50)
    url_or_path = models.CharField('URL ou caminho', max_length=2048)
    new_tab = models.BooleanField('abrir em nova aba', default=False)
    site_setup = models.ForeignKey(
        SiteSetup,
        verbose_name='configuração do site',
        on_delete=models.CASCADE,
        related_name='menu',
    )

    class Meta:
        verbose_name = 'link do menu'
        verbose_name_plural = 'links do menu'

    def __str__(self) -> str:
        return self.text
