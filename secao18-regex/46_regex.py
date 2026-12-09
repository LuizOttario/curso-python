"""Exercício 46: expressões regulares com o módulo re."""

import re

TEXTO = """Python é legal. Eu estudo Python todo dia.
Meus números favoritos são 7, 42 e 1999.
python também aparece em minúsculas."""

HTML = '<div><p>Um <b>texto</b> com <b class="x">negrito</b>.</p><br></div>'

OCTETO = r'(?:25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])'

PADROES = {
    'CPF': re.compile(r'[0-9]{3}\.[0-9]{3}\.[0-9]{3}-[0-9]{2}'),
    # Validação prática: a regra completa de e-mail é bem mais complexa.
    'E-mail': re.compile(
        r'[a-z0-9_%+-]+(?:\.[a-z0-9_%+-]+)*@(?:[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\.)+'
        r'[a-z]{2,}',
        re.I,
    ),
    'Telefone': re.compile(r'\([1-9][0-9]\) (?:9[0-9]{4}|[2-5][0-9]{3})-[0-9]{4}'),
    'CEP': re.compile(r'[0-9]{5}-?[0-9]{3}'),
    'IPv4': re.compile(rf'{OCTETO}(?:\.{OCTETO}){{3}}'),
}


def validar(tipo: str, texto: str) -> bool:
    """Confere se o texto inteiro combina com o padrão."""
    return PADROES[tipo].fullmatch(texto) is not None


def trocar_b_por_strong(html: str) -> str:
    """Troca <b> por <strong>, mantendo os atributos."""
    # \1 é a barra do fechamento (ou vazio); \2 são os atributos.
    return re.sub(r'<(/?)b(\s[^>]*)?>', r'<\1strong\2>', html)


def funcoes_basicas() -> None:
    """Mostra search, findall, sub e compile."""
    print('--- Funções ---')
    achado = re.search(r'\d+', TEXTO)
    if achado:
        print('search: ', achado.group(), 'na posição', achado.start())
    print('findall:', re.findall(r'\d+', TEXTO))
    print('sub:    ', re.sub(r'Python', 'PYTHON', TEXTO, count=1).splitlines()[0])
    print('compile:', re.compile(r'\bpython\b', re.I).findall(TEXTO))


def validacoes() -> None:
    """Testa um valor válido e um inválido de cada tipo."""
    print('\n--- Validações ---')
    exemplos = {
        'CPF': ('746.824.890-70', '74682489070'),
        'E-mail': ('luiz.aguiar@example.com.br', 'luiz..aguiar@example'),
        'Telefone': ('(31) 98888-7777', '31 988887777'),
        'CEP': ('30140-000', '3014-000'),
        'IPv4': ('192.168.0.255', '192.168.0.256'),
    }
    for tipo, (valido, invalido) in exemplos.items():
        assert validar(tipo, valido) and not validar(tipo, invalido)
        print(f'{tipo}: {valido} é válido, {invalido} é inválido')


def grupos_quantificadores_e_flags() -> None:
    """Mostra grupos, gulosos, âncoras e flags."""
    print('\n--- Grupos, quantificadores, âncoras e flags ---')
    data = re.search(r'(?P<dia>\d{2})/(?P<mes>\d{2})/(?P<ano>\d{4})', 'Em 20/12/2020')
    if data:
        print('Grupos nomeados:', data.groupdict())
    print('Não capturado:  ', re.findall(r'(?:Sr|Sra)\. (\w+)', 'Sr. Luiz e Sra. Ana'))
    print('Guloso:         ', re.findall(r'<b.*>', HTML))
    print('Não guloso:     ', re.findall(r'<b.*?>', HTML))
    print('^ com re.M:     ', re.findall(r'^\w+', TEXTO, re.M))
    print('$ com re.M:     ', re.findall(r'\w+\.$', TEXTO, re.M))
    print('re.I:           ', re.findall(r'python', TEXTO, re.I))
    com_s = re.search(r'legal.*números', TEXTO, re.S)
    sem_s = re.search(r'legal.*números', TEXTO)
    print('re.S passa de linha?', com_s is not None, '| sem re.S?', sem_s is not None)


def html() -> None:
    """Extrai tags e troca <b> por <strong>."""
    print('\n--- HTML ---')
    print('Tags:', re.findall(r'</?[a-z][^>]*>', HTML, re.I))
    print('Trocado:', trocar_b_por_strong(HTML))


if __name__ == '__main__':
    funcoes_basicas()
    validacoes()
    grupos_quantificadores_e_flags()
    html()
