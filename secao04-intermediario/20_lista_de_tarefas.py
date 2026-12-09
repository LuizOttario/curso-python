"""Exercício 20: lista de tarefas com desfazer, refazer e JSON."""

import json
import os
from pathlib import Path

ARQUIVO = Path(__file__).parent / 'saida' / 'tarefas.json'


def carregar(arquivo: Path) -> list[str]:
    """Lê as tarefas salvas; começa vazia se o arquivo não existir."""
    try:
        tarefas: list[str] = json.loads(arquivo.read_text(encoding='utf-8'))
    except FileNotFoundError:
        return []
    return tarefas


def salvar(tarefas: list[str], arquivo: Path) -> None:
    """Salva as tarefas em JSON."""
    arquivo.parent.mkdir(parents=True, exist_ok=True)
    arquivo.write_text(
        json.dumps(tarefas, ensure_ascii=False, indent=2), encoding='utf-8'
    )


def listar(tarefas: list[str]) -> None:
    """Mostra todas as tarefas."""
    print('Tarefas:' if tarefas else 'Nenhuma tarefa para listar.')
    for tarefa in tarefas:
        print(f'  {tarefa}')


def mover_ultima(origem: list[str], destino: list[str], aviso: str) -> None:
    """Move a última tarefa de uma lista para outra."""
    if not origem:
        print(aviso)
        return
    destino.append(origem.pop())


def main() -> None:
    """Executa o programa; Ctrl+C ou Ctrl+D encerram."""
    tarefas = carregar(ARQUIVO)
    desfeitas: list[str] = []

    while True:
        print('Comandos: listar, desfazer, refazer, clear')
        entrada = input('Digite uma tarefa ou comando: ').strip()
        if not entrada:
            continue
        if entrada == 'clear':
            os.system('cls' if os.name == 'nt' else 'clear')
            continue
        if entrada == 'listar':
            listar(tarefas)
            continue

        if entrada == 'desfazer':
            mover_ultima(tarefas, desfeitas, 'Nada a desfazer.')
        elif entrada == 'refazer':
            mover_ultima(desfeitas, tarefas, 'Nada a refazer.')
        else:
            tarefas.append(entrada)
            # Uma tarefa nova invalida o histórico de refazer.
            desfeitas.clear()
        listar(tarefas)
        salvar(tarefas, ARQUIVO)


if __name__ == '__main__':
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print('\nAté logo!')
