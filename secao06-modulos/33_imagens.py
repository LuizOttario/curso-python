"""Exercício 33.3: redimensiona e otimiza uma imagem com Pillow.

Uso: python 33_imagens.py [imagem] [--largura 640]
"""

import argparse
from pathlib import Path

from PIL import Image, ImageOps

PASTA = Path(__file__).parent / 'saida'


def redimensionar(origem: Path, destino: Path, largura: int) -> None:
    """Redimensiona mantendo a proporção e salva otimizada em JPEG."""
    with Image.open(origem) as imagem:
        # Aplica a rotação do EXIF, que se perde ao salvar.
        corrigida = ImageOps.exif_transpose(imagem).convert('RGB')
    altura = max(1, round(corrigida.height * largura / corrigida.width))
    nova = corrigida.resize((largura, altura), Image.Resampling.LANCZOS)
    nova.save(destino, optimize=True, quality=70)
    print(f'{corrigida.size} -> {nova.size}')
    print(f'{origem.stat().st_size} B -> {destino.stat().st_size} B')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Redimensiona uma imagem.')
    parser.add_argument('imagem', type=Path, nargs='?')
    parser.add_argument('--largura', type=int, default=640)
    args = parser.parse_args()

    PASTA.mkdir(exist_ok=True)
    caminho = args.imagem
    if caminho is None:
        caminho = PASTA / 'original.jpg'
        Image.radial_gradient('L').resize((1920, 1080)).save(caminho, quality=100)
    redimensionar(caminho, PASTA / f'{caminho.stem}_reduzida.jpg', args.largura)
