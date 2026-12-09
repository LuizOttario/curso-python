"""Exercício 32.1: executa um comando do sistema e mostra a saída."""

import platform
import subprocess

if platform.system() == 'Windows':
    comando = ['cmd', '/c', 'dir']
else:
    comando = ['ls', '-lah']

if __name__ == '__main__':
    processo = subprocess.run(comando, capture_output=True, text=True, check=False)
    print('Comando:', ' '.join(comando))
    print('Código de saída:', processo.returncode)
    print(processo.stdout or processo.stderr)
