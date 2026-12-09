"""Validadores de campos."""

from django.core.exceptions import ValidationError
from django.db.models.fields.files import FieldFile


def validar_png(imagem: FieldFile) -> None:
    """Aceita apenas arquivos .png."""
    if not imagem.name.lower().endswith('.png'):
        raise ValidationError('A imagem deve ser PNG.')
