"""Exercício 37: CRUD com MySQL usando PyMySQL."""

import os
import sys
from pathlib import Path

import pymysql
from dotenv import load_dotenv
from pymysql.cursors import DictCursor, SSCursor

load_dotenv(Path(__file__).parent / '.env')

CRIAR_TABELA = """
    CREATE TABLE IF NOT EXISTS customers (
        id INT NOT NULL AUTO_INCREMENT,
        nome VARCHAR(50) NOT NULL,
        idade INT NOT NULL,
        PRIMARY KEY (id)
    ) DEFAULT CHARSET = utf8mb4
"""
INSERIR = 'INSERT INTO customers (nome, idade) VALUES (%s, %s)'
INSERIR_NOMEADO = 'INSERT INTO customers (nome, idade) VALUES (%(nome)s, %(idade)s)'


def conectar() -> pymysql.Connection:
    """Abre a conexão com os dados do .env."""
    try:
        return pymysql.connect(
            host=os.environ['MYSQL_HOST'],
            port=int(os.getenv('MYSQL_PORT', '3306')),
            user=os.environ['MYSQL_USER'],
            password=os.environ['MYSQL_PASSWORD'],
            database=os.environ['MYSQL_DATABASE'],
            charset='utf8mb4',
            cursorclass=DictCursor,
        )
    except KeyError as erro:
        sys.exit(f'Falta {erro} no .env. Copie o .env.example e preencha.')
    except pymysql.err.OperationalError as erro:
        sys.exit(f'Não foi possível conectar ao MySQL: {erro}')


def main() -> None:
    """Executa todas as operações do CRUD."""
    with conectar() as conexao:
        with conexao.cursor() as cursor:
            cursor.execute(CRIAR_TABELA)
            cursor.execute('TRUNCATE TABLE customers')

            cursor.execute(INSERIR, ('Luiz', 27))
            cursor.execute(INSERIR_NOMEADO, {'nome': 'Maria', 'idade': 33})
            cursor.executemany(INSERIR, [('João', 41), ('Helena', 19)])
            cursor.executemany(
                INSERIR_NOMEADO,
                [{'nome': 'Joana', 'idade': 52}, {'nome': 'Rose', 'idade': 38}],
            )
        conexao.commit()

        with conexao.cursor() as cursor:
            cursor.execute('SELECT * FROM customers WHERE idade > %s', (30,))
            print('Mais de 30 anos (DictCursor):')
            for cliente in cursor.fetchall():
                print(' ', cliente)

        # SSCursor busca linha a linha, sem carregar tudo na memória.
        with conexao.cursor(SSCursor) as cursor:
            cursor.execute('SELECT id, nome FROM customers')
            print('Todos (SSCursor):')
            for linha in cursor.fetchall_unbuffered():
                print(' ', linha)

        with conexao.cursor() as cursor:
            cursor.execute(
                'UPDATE customers SET nome = %s, idade = %s WHERE id = %s',
                ('Maria Silva', 34, 2),
            )
            print('Atualizados:', cursor.rowcount)
            cursor.execute('DELETE FROM customers WHERE id = %(id)s', {'id': 3})
            print('Apagados:', cursor.rowcount)
        conexao.commit()


if __name__ == '__main__':
    main()
