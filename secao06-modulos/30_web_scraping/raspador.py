"""Exercício 30: web scraping com requests e BeautifulSoup.

Em outro terminal: python -m http.server --directory site
"""

import csv
import sys
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

URL_PADRAO = 'http://localhost:8000'
ARQUIVO_CSV = Path(__file__).parent / 'saida' / 'resultado.csv'


def baixar(url: str) -> BeautifulSoup:
    """Baixa a página; os bytes deixam o BeautifulSoup detectar o encoding."""
    resposta = requests.get(url, timeout=10)
    resposta.raise_for_status()
    return BeautifulSoup(resposta.content, 'html.parser')


def extrair(pagina: BeautifulSoup, url: str) -> list[tuple[str, str, str]]:
    """Retorna linhas (tipo, texto, link) com o conteúdo da página."""
    linhas = []
    for elemento in pagina.select('h1, h2, h3, p, a[href]'):
        texto = ' '.join(elemento.get_text().split())
        if elemento.name == 'a':
            linhas.append(('link', texto, urljoin(url, str(elemento['href']))))
        else:
            tipo = 'paragrafo' if elemento.name == 'p' else 'titulo'
            linhas.append((tipo, texto, ''))
    return linhas


def main() -> None:
    """Extrai os dados da URL e salva em CSV."""
    url = sys.argv[1] if len(sys.argv) > 1 else URL_PADRAO
    try:
        linhas = extrair(baixar(url), url)
    except requests.RequestException as erro:
        sys.exit(f'Não foi possível baixar a página: {erro}')

    ARQUIVO_CSV.parent.mkdir(exist_ok=True)
    with ARQUIVO_CSV.open('w', encoding='utf-8', newline='') as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(['tipo', 'texto', 'link'])
        escritor.writerows(linhas)
    for linha in linhas:
        print(linha)


if __name__ == '__main__':
    main()
