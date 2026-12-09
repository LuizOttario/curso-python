"""Geração de slugs únicos."""

from django.db.models import Model
from django.utils.text import slugify


def gerar_slug(objeto: Model, texto: str) -> str:
    """Gera um slug único para o model (ex.: titulo, titulo-2)."""
    base = slugify(texto)[:180] or 'item'
    outros = type(objeto)._default_manager.exclude(pk=objeto.pk)
    slug, numero = base, 2
    while outros.filter(slug=slug).exists():
        slug = f'{base}-{numero}'
        numero += 1
    return slug
