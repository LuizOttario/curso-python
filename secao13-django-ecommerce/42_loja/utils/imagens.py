"""Redimensionamento de imagens."""

from django.db.models.fields.files import ImageFieldFile
from PIL import Image


def redimensionar_imagem(campo: ImageFieldFile, largura: int) -> None:
    """Reduz a imagem, mantendo a proporção, se ela for mais larga."""
    with Image.open(campo.path) as imagem:
        if imagem.width <= largura:
            return
        altura = max(1, round(imagem.height * largura / imagem.width))
        nova = imagem.resize((largura, altura), Image.Resampling.LANCZOS)
        nova.save(campo.path, imagem.format, optimize=True, quality=80)
