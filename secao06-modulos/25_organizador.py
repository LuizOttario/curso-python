"""Exercício 25: organiza os arquivos de uma pasta pela extensão.

Uso: python 25_organizador.py origem destino [--mover] [--limpar]
"""

import argparse
import os
import shutil
from pathlib import Path


def formatar_tamanho(tamanho: float) -> str:
    """Converte bytes para B, KB, MB, GB ou TB."""
    for unidade in ('B', 'KB', 'MB', 'GB'):
        if tamanho < 1024:
            return f'{tamanho:.2f} {unidade}'
        tamanho /= 1024
    return f'{tamanho:.2f} TB'


def caminho_livre(caminho: Path) -> Path:
    """Evita sobrescrever arquivos de mesmo nome."""
    candidato = caminho
    numero = 1
    while candidato.exists():
        candidato = caminho.with_stem(f'{caminho.stem}_{numero}')
        numero += 1
    return candidato


def organizar(origem: Path, destino: Path, mover: bool) -> int:
    """Copia ou move os arquivos e retorna a quantidade."""
    quantidade = 0
    for raiz, _, nomes in os.walk(origem):
        for nome in nomes:
            arquivo = Path(raiz) / nome
            if arquivo.is_symlink():
                continue
            print(nome, arquivo, formatar_tamanho(os.path.getsize(arquivo)), sep=' | ')

            pasta = destino / (arquivo.suffix.lower().lstrip('.') or 'sem_extensao')
            pasta.mkdir(parents=True, exist_ok=True)
            novo = caminho_livre(pasta / nome)
            if mover:
                shutil.move(arquivo, novo)
            else:
                shutil.copy(arquivo, novo)
            quantidade += 1
    return quantidade


def main() -> None:
    """Lê os argumentos, confere as pastas e organiza."""
    parser = argparse.ArgumentParser(description='Organiza arquivos pela extensão.')
    parser.add_argument('origem', type=Path)
    parser.add_argument('destino', type=Path)
    parser.add_argument('--mover', action='store_true', help='move em vez de copiar')
    parser.add_argument('--limpar', action='store_true', help='apaga o destino antes')
    args = parser.parse_args()

    origem, destino = args.origem.resolve(), args.destino.resolve()
    if not origem.is_dir():
        parser.error(f'a pasta {origem} não existe')
    # Uma pasta dentro da outra faria o script copiar (ou apagar) a si mesmo.
    if origem.is_relative_to(destino) or destino.is_relative_to(origem):
        parser.error('origem e destino não podem estar um dentro do outro')

    if args.limpar and destino.exists():
        resposta = input(f'Apagar tudo em {destino}? [s/N] ')
        if resposta.strip().lower() != 's':
            parser.exit(message='Cancelado.\n')
        shutil.rmtree(destino)

    total = organizar(origem, destino, args.mover)
    print(f'{total} arquivo(s) {"movidos" if args.mover else "copiados"}.')


if __name__ == '__main__':
    main()
