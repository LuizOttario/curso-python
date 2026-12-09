"""Exercício 36: CRUD com SQLite."""

import sqlite3
from contextlib import closing
from pathlib import Path

ARQUIVO = Path(__file__).parent / 'db.sqlite3'

CRIAR_TABELA = """
    CREATE TABLE IF NOT EXISTS customers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        weight REAL NOT NULL
    )
"""
INSERIR = 'INSERT INTO customers (name, weight) VALUES (?, ?)'
INSERIR_NOMEADO = 'INSERT INTO customers (name, weight) VALUES (:nome, :peso)'


def mostrar(titulo: str, linhas: list[tuple[int, str, float]]) -> None:
    """Imprime um título e os registros."""
    print(titulo)
    for identificador, nome, peso in linhas:
        print(f'  {identificador}: {nome}, {peso} kg')


def main() -> None:
    """Executa todas as operações; closing garante o fechamento."""
    with (
        closing(sqlite3.connect(ARQUIVO)) as conexao,
        closing(conexao.cursor()) as cursor,
    ):
        cursor.execute(CRIAR_TABELA)
        # Recomeça do zero a cada execução, inclusive o id.
        cursor.execute('DELETE FROM customers')
        cursor.execute('DELETE FROM sqlite_sequence WHERE name = ?', ('customers',))

        cursor.execute(INSERIR, ('Luiz', 80))
        cursor.executemany(INSERIR, [('Maria', 62.5), ('João', 91.3)])
        cursor.executemany(
            INSERIR_NOMEADO,
            [{'nome': 'Helena', 'peso': 55}, {'nome': 'Joana', 'peso': 70.2}],
        )
        conexao.commit()

        cursor.execute('SELECT id, name, weight FROM customers')
        mostrar('Todos (fetchall):', cursor.fetchall())

        cursor.execute('SELECT id, name, weight FROM customers WHERE id = ?', (2,))
        mostrar('Um (fetchone):', [cursor.fetchone()])

        cursor.execute('SELECT id, name, weight FROM customers WHERE weight > ?', (75,))
        mostrar('Mais de 75 kg (WHERE):', cursor.fetchall())

        cursor.execute(
            'UPDATE customers SET name = ?, weight = ? WHERE id = ?',
            ('Maria Silva', 61, 2),
        )
        cursor.execute('DELETE FROM customers WHERE id = ?', (3,))
        conexao.commit()

        cursor.execute('SELECT id, name, weight FROM customers')
        mostrar('Depois do UPDATE e do DELETE:', cursor.fetchall())


if __name__ == '__main__':
    main()
