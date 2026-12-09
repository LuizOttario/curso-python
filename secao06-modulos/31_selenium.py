"""Exercício 31: pesquisa automática com Selenium.

Uso: python 31_selenium.py [termo] [--headless]
O Selenium Manager baixa o driver do Firefox automaticamente.
"""

import argparse
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as condicao
from selenium.webdriver.support.ui import WebDriverWait

URL = 'https://duckduckgo.com/'
ESPERA_MAXIMA = 15
SEGUNDOS_ABERTO = 5
SELETOR_RESULTADO = 'article[data-testid="result"] h2 a'


def pesquisar(termo: str, headless: bool) -> None:
    """Pesquisa o termo e abre o primeiro resultado."""
    opcoes = webdriver.FirefoxOptions()
    if headless:
        opcoes.add_argument('-headless')

    with webdriver.Firefox(options=opcoes) as navegador:
        espera = WebDriverWait(navegador, ESPERA_MAXIMA)
        navegador.get(URL)

        campo = espera.until(condicao.element_to_be_clickable((By.NAME, 'q')))
        campo.send_keys(termo, Keys.ENTER)

        resultado = espera.until(
            condicao.element_to_be_clickable((By.CSS_SELECTOR, SELETOR_RESULTADO))
        )
        print('Primeiro resultado:', resultado.text)
        resultado.click()

        espera.until_not(condicao.url_contains('duckduckgo.com'))
        print('Página aberta:', navegador.title)
        time.sleep(SEGUNDOS_ABERTO)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Pesquisa no DuckDuckGo.')
    parser.add_argument('termo', nargs='?', default='documentação Python')
    parser.add_argument('--headless', action='store_true', help='sem abrir a janela')
    args = parser.parse_args()
    pesquisar(args.termo, args.headless)
