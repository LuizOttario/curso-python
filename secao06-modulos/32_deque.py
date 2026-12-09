"""Exercício 32.3: guarda os cinco últimos comandos digitados."""

from collections import deque


def main() -> None:
    """Lê comandos até o usuário digitar sair."""
    historico: deque[str] = deque(maxlen=5)
    while True:
        comando = input('Comando (sair para encerrar): ').strip()
        if comando == 'sair':
            break
        if comando:
            historico.append(comando)
        print('Últimos comandos:', list(historico))


if __name__ == '__main__':
    main()
