"""Exercício 29: compactador de linha de comando.

Uso:
  python 29_zipador.py compactar pasta saida.zip
  python 29_zipador.py descompactar arquivo.zip pasta_destino
  python 29_zipador.py listar arquivo.zip
"""

import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, BadZipFile, ZipFile


def compactar(pasta: Path, saida: Path) -> None:
    """Compacta todos os arquivos da pasta."""
    if not pasta.is_dir():
        raise NotADirectoryError(f'a pasta {pasta} não existe')
    # A lista é feita antes: o zip pode ser criado dentro da própria pasta.
    arquivos = [
        arquivo
        for arquivo in sorted(pasta.rglob('*'))
        if arquivo.is_file() and arquivo.resolve() != saida.resolve()
    ]
    with ZipFile(saida, 'w', ZIP_DEFLATED) as arquivo_zip:
        for arquivo in arquivos:
            arquivo_zip.write(arquivo, arquivo.relative_to(pasta))
    print(f'{len(arquivos)} arquivo(s) compactados em {saida}')


def descompactar(arquivo: Path, destino: Path) -> None:
    """Extrai o conteúdo do zip no destino."""
    with ZipFile(arquivo) as arquivo_zip:
        arquivo_zip.extractall(destino)
        print(f'{len(arquivo_zip.namelist())} item(ns) extraídos em {destino}')


def listar(arquivo: Path) -> None:
    """Mostra o nome e o tamanho de cada item do zip."""
    with ZipFile(arquivo) as arquivo_zip:
        for item in arquivo_zip.infolist():
            print(f'{item.file_size:>10} B  {item.filename}')


def main() -> None:
    """Lê os argumentos e executa o comando escolhido."""
    parser = argparse.ArgumentParser(description='Compacta e descompacta arquivos.')
    comandos = parser.add_subparsers(dest='comando', required=True)

    comando = comandos.add_parser('compactar', help='compacta uma pasta')
    comando.add_argument('pasta', type=Path)
    comando.add_argument('saida', type=Path)

    comando = comandos.add_parser('descompactar', help='extrai um zip')
    comando.add_argument('arquivo', type=Path)
    comando.add_argument('destino', type=Path)

    comando = comandos.add_parser('listar', help='lista o conteúdo de um zip')
    comando.add_argument('arquivo', type=Path)

    args = parser.parse_args()
    try:
        if args.comando == 'compactar':
            compactar(args.pasta, args.saida)
        elif args.comando == 'descompactar':
            descompactar(args.arquivo, args.destino)
        else:
            listar(args.arquivo)
    except BadZipFile:
        parser.error(f'{args.arquivo} não é um arquivo zip válido')
    except OSError as erro:
        parser.error(str(erro))


if __name__ == '__main__':
    main()
