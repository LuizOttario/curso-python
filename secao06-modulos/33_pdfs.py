"""Exercício 33.1: junta, separa e extrai dados de PDFs.

Usa o pypdf, sucessor oficial do PyPDF2 (que foi descontinuado).
"""

from pathlib import Path

from PIL import Image
from pypdf import PdfReader, PdfWriter
from pypdf.generic import DecodedStreamObject, DictionaryObject, NameObject

PASTA = Path(__file__).parent / 'saida' / 'pdfs'


def criar_pdf_de_texto(destino: Path, textos: list[str]) -> None:
    """Cria um PDF de exemplo com um texto por página."""
    escritor = PdfWriter()
    fonte = DictionaryObject({
        NameObject('/Type'): NameObject('/Font'),
        NameObject('/Subtype'): NameObject('/Type1'),
        NameObject('/BaseFont'): NameObject('/Helvetica'),
    })
    for texto in textos:
        pagina = escritor.add_blank_page(width=595, height=842)
        pagina[NameObject('/Resources')] = DictionaryObject({
            NameObject('/Font'): DictionaryObject({NameObject('/F1'): fonte}),
        })
        conteudo = DecodedStreamObject()
        conteudo.set_data(f'BT /F1 24 Tf 72 720 Td ({texto}) Tj ET'.encode('ascii'))
        pagina[NameObject('/Contents')] = escritor._add_object(conteudo)
    escritor.write(destino)


def criar_pdf_de_imagem(destino: Path) -> None:
    """Cria um PDF de exemplo com uma imagem."""
    Image.new('RGB', (400, 300), 'steelblue').save(destino)


def juntar(origens: list[Path], destino: Path) -> None:
    """Junta vários PDFs em um só."""
    with PdfWriter() as escritor:
        for origem in origens:
            escritor.append(origem)
        escritor.write(destino)


def separar(origem: Path, pasta: Path) -> None:
    """Salva cada página em um arquivo."""
    for numero, pagina in enumerate(PdfReader(origem).pages, start=1):
        with PdfWriter() as escritor:
            escritor.add_page(pagina)
            escritor.write(pasta / f'pagina_{numero}.pdf')


def extrair(origem: Path, pasta: Path) -> None:
    """Mostra o texto e salva as imagens de cada página."""
    for numero, pagina in enumerate(PdfReader(origem).pages, start=1):
        print(f'Página {numero}: {pagina.extract_text()!r}')
        for imagem in pagina.images:
            # O nome vem de dentro do PDF: usa só a parte final, por segurança.
            destino = pasta / f'pagina_{numero}_{Path(imagem.name).name}'
            destino.write_bytes(imagem.data)
            print(f'  imagem salva: {destino.name}')


if __name__ == '__main__':
    PASTA.mkdir(parents=True, exist_ok=True)
    pdf_texto, pdf_imagem = PASTA / 'texto.pdf', PASTA / 'imagem.pdf'
    criar_pdf_de_texto(pdf_texto, ['Primeira pagina', 'Segunda pagina'])
    criar_pdf_de_imagem(pdf_imagem)

    pdf_unido = PASTA / 'unido.pdf'
    juntar([pdf_texto, pdf_imagem], pdf_unido)
    separar(pdf_unido, PASTA)
    extrair(pdf_unido, PASTA)
