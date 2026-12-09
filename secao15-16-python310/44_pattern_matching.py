"""Exercício 44.2: interpretador de comandos com match/case."""

import shlex
from pathlib import Path
from typing import Any


class Interpretador:
    """Navega pelas pastas sem mudar a pasta do processo."""

    def __init__(self) -> None:
        self.pasta = Path.cwd()

    def executar(self, comando: list[str] | dict[str, Any]) -> str:
        """Executa um comando em lista ou dicionário."""
        match comando:
            case ['ls']:
                return self._listar(self.pasta)
            case ['ls', str(pasta)] | {'comando': 'ls', 'diretorio': str(pasta)}:
                return self._listar(self.pasta / pasta)
            case ['ls' | 'cd', _, _, *_]:
                return f'"{comando[0]}" aceita apenas uma pasta. Use aspas se preciso.'
            case ['cd', str(pasta)] | {'comando': 'cd', 'diretorio': str(pasta)} if (
                self.pasta / pasta
            ).is_dir():
                self.pasta = (self.pasta / pasta).resolve()
                return str(self.pasta)
            case ['cd', str(pasta)] | {'comando': 'cd', 'diretorio': str(pasta)}:
                return f'A pasta "{pasta}" não existe.'
            # Dicionários casam mesmo com chaves a mais; por isso este vem depois.
            case {'comando': 'ls'}:
                return self._listar(self.pasta)
            case []:
                return ''
            case _:
                return f'Comando desconhecido: {comando}'

    @staticmethod
    def _listar(pasta: Path) -> str:
        try:
            nomes = sorted(
                item.name + ('/' if item.is_dir() else '') for item in pasta.iterdir()
            )
        except OSError as erro:
            return f'Não foi possível listar "{pasta}": {erro.strerror}.'
        return '\n'.join(nomes)


def main() -> None:
    """Lê comandos até o usuário digitar sair."""
    interpretador = Interpretador()
    print(interpretador.executar({'comando': 'cd', 'diretorio': '/'}))
    print('Comandos: ls, ls <pasta>, cd <pasta>, sair')

    while True:
        try:
            partes = shlex.split(input(f'{interpretador.pasta}> '))
        except ValueError:
            print('Aspas não fechadas.')
            continue
        except (EOFError, KeyboardInterrupt):
            break
        match partes:
            case ['sair']:
                break
            case _:
                print(interpretador.executar(partes))


if __name__ == '__main__':
    main()
