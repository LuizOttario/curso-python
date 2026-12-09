# Curso de Python 3

Minhas soluções para os 50 exercícios e projetos do *Curso de Python 3 do básico ao avançado*: de variáveis até sites completos em Django.

## Destaques

- [Loja virtual](secao13-django-ecommerce/42_loja/): e-commerce em Django com carrinho, estoque e pedidos
- [Blog](secao12-django-blog/41_blog/): Django, PostgreSQL e Docker, com editor de texto no admin
- [Agenda](secao10-django-agenda/39_agenda/): contatos com busca, foto e controle de acesso
- [Calculadora](secao07-pyside6/34_calculadora/): aplicativo de desktop com PySide6
- [Landing page](secao21-landing-page/49_landing_page/): página responsiva em HTML, CSS e JavaScript ([ver no ar](https://luizottario.github.io/curso-python/secao21-landing-page/49_landing_page/))

## Tecnologias

- **Linguagem:** Python 3.12, com type hints
- **Web:** Django, HTML, CSS e JavaScript
- **Desktop:** PySide6
- **Bancos de dados:** SQLite, MySQL e PostgreSQL
- **Automação:** Selenium, Requests e BeautifulSoup
- **Qualidade:** unittest, mypy e ruff
- **Deploy:** Docker, Nginx, Gunicorn e systemd

## Como rodar

É preciso ter o Python 3.12 ou mais novo.

```bash
git clone https://github.com/LuizOttario/curso-python.git
cd curso-python
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Depois, rode o exercício que quiser:

```bash
python secao03-logica/07_calculadora.py
```

Os projetos maiores têm um `README.md` próprio com o passo a passo.

## Testes

```bash
cd secao14-testes && python -m unittest
```

Cada projeto Django roda os seus com `python manage.py test`.

## Exercícios

| Nº | Exercício | Seção |
|---|---|---|
| 1 | [Variáveis e tipos](secao03-logica/01_variaveis.py) | 3: Lógica de programação |
| 2 | [Cálculo do IMC](secao03-logica/02_imc.py) | 3: Lógica de programação |
| 3 | [Maior número](secao03-logica/03_maior_numero.py) | 3: Lógica de programação |
| 4 | [Teste de conhecimento](secao03-logica/04_teste_conhecimento.py) | 3: Lógica de programação |
| 5 | [Três programinhas](secao03-logica/05_tres_programinhas.py) | 3: Lógica de programação |
| 6 | [Letra mais frequente](secao03-logica/06_letra_mais_frequente.py) | 3: Lógica de programação |
| 7 | [Calculadora](secao03-logica/07_calculadora.py) | 3: Lógica de programação |
| 8 | [Palavra secreta](secao03-logica/08_palavra_secreta.py) | 3: Lógica de programação |
| 9 | [Lista de compras](secao03-logica/09_lista_de_compras.py) | 3: Lógica de programação |
| 10 | [Primeiro dígito do CPF](secao03-logica/10_cpf_primeiro_digito.py) | 3: Lógica de programação |
| 11 | [Validador e gerador de CPF](secao03-logica/11_cpf_validador_gerador.py) | 3: Lógica de programação |
| 12 | [Funções](secao04-intermediario/12_funcoes.py) | 4: Intermediário |
| 13 | [Closures](secao04-intermediario/13_closures.py) | 4: Intermediário |
| 14 | [Perguntas e respostas](secao04-intermediario/14_perguntas_e_respostas.py) | 4: Intermediário |
| 15 | [Primeiro duplicado](secao04-intermediario/15_primeiro_duplicado.py) | 4: Intermediário |
| 16 | [Produtos](secao04-intermediario/16_produtos.py) | 4: Intermediário |
| 17 | [Adiando a execução](secao04-intermediario/17_adiando_execucao.py) | 4: Intermediário |
| 18 | [Unir listas](secao04-intermediario/18_unir_listas.py) | 4: Intermediário |
| 19 | [Somar listas](secao04-intermediario/19_somar_listas.py) | 4: Intermediário |
| 20 | [Lista de tarefas](secao04-intermediario/20_lista_de_tarefas.py) | 4: Intermediário |
| 21 | [Classe em JSON](secao05-poo/21_classe_em_json) | 5: Orientação a objetos |
| 22 | [Sistema bancário](secao05-poo/22_sistema_bancario.py) | 5: Orientação a objetos |
| 23 | [Exercícios de SQL](secao19-sql/23_exercicios.sql) | 19: SQL |
| 24 | [Parcelas de empréstimo](secao06-modulos/24_emprestimo.py) | 6: Módulos |
| 25 | [Organizador de arquivos](secao06-modulos/25_organizador.py) | 6: Módulos |
| 26 | [JSON e CSV](secao06-modulos/26_json_e_csv.py) | 6: Módulos |
| 27 | [Gerador de senhas](secao06-modulos/27_gerador_de_senhas.py) | 6: Módulos |
| 28 | [E-mail automático](secao06-modulos/28_email) | 6: Módulos |
| 29 | [Compactador](secao06-modulos/29_zipador.py) | 6: Módulos |
| 30 | [Web scraping](secao06-modulos/30_web_scraping) | 6: Módulos |
| 31 | [Selenium](secao06-modulos/31_selenium.py) | 6: Módulos |
| 32 | [subprocess](secao06-modulos/32_subprocess.py) | 6: Módulos |
| 32 | [Threads](secao06-modulos/32_threads.py) | 6: Módulos |
| 32 | [deque](secao06-modulos/32_deque.py) | 6: Módulos |
| 33 | [PDFs](secao06-modulos/33_pdfs.py) | 6: Módulos |
| 33 | [Planilhas](secao06-modulos/33_planilhas.py) | 6: Módulos |
| 33 | [Imagens](secao06-modulos/33_imagens.py) | 6: Módulos |
| 34 | [**Calculadora**](secao07-pyside6/34_calculadora) | 7: PySide6 |
| 35 | [Qt Designer e QThread](secao07-pyside6/35_qtdesigner_qthread) | 7: PySide6 |
| 36 | [CRUD com SQLite](secao08-banco-de-dados/36_crud_sqlite.py) | 8: Bancos de dados |
| 37 | [CRUD com MySQL](secao08-banco-de-dados/37_mysql) | 8: Bancos de dados |
| 38 | [**Site simples**](secao09-django-basico/38_site_simples) | 9: Django básico |
| 39 | [**Agenda de contatos**](secao10-django-agenda/39_agenda) | 10: Django: Agenda |
| 40 | [**Guia e scripts de deploy**](secao11-deploy/40_guia_deploy.md) | 11: Deploy |
| 41 | [**Blog com Docker**](secao12-django-blog/41_blog) | 12: Django: Blog |
| 42 | [**Loja virtual**](secao13-django-ecommerce/42_loja) | 13: Django: E-commerce |
| 43 | [Testes e TDD](secao14-testes/) | 14: Testes |
| 44 | [Type hints](secao15-16-python310/44_type_hints.py) | 15 e 16: Python 3.10 |
| 44 | [Pattern matching](secao15-16-python310/44_pattern_matching.py) | 15 e 16: Python 3.10 |
| 45 | [Padrões de criação](secao17-design-patterns/criacao) | 17: Design patterns |
| 45 | [Padrões comportamentais](secao17-design-patterns/comportamentais) | 17: Design patterns |
| 45 | [Padrões estruturais](secao17-design-patterns/estruturais) | 17: Design patterns |
| 46 | [Regex](secao18-regex/46_regex.py) | 18: Expressões regulares |
| 47 | [Consultas extras](secao19-sql/47_consultas_extras.sql) | 19: SQL |
| 48 | [Página pessoal](secao20-html-css/48_pagina_pessoal) | 20: HTML e CSS |
| 49 | [**Landing page**](secao21-landing-page/49_landing_page) | 21: Landing page |
| 50 | [Guia e scripts](secao22-linux/50_guia_linux.md) | 22: Linux |
