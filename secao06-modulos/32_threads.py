"""Exercício 32.2: tarefas simultâneas e venda de ingressos com Lock."""

import time
from threading import Lock, Thread


class Bilheteria:
    """Estoque de ingressos protegido por um Lock."""

    def __init__(self, estoque: int) -> None:
        self.estoque = estoque
        self._lock = Lock()

    def vender(self, quantidade: int) -> bool:
        """Vende se houver estoque; só uma thread por vez."""
        with self._lock:
            if self.estoque < quantidade:
                print(f'Não há {quantidade} ingresso(s). Restam {self.estoque}.')
                return False
            # A pausa deixaria o erro de concorrência evidente sem o Lock.
            time.sleep(0.05)
            self.estoque -= quantidade
            print(f'{quantidade} ingresso(s) vendidos. Restam {self.estoque}.')
            return True


def tarefa_demorada(nome: str, segundos: float) -> None:
    """Simula uma tarefa demorada."""
    print(f'{nome} começou')
    time.sleep(segundos)
    print(f'{nome} terminou em {segundos}s')


def executar(threads: list[Thread]) -> None:
    """Inicia todas as threads e espera terminarem."""
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()


if __name__ == '__main__':
    inicio = time.perf_counter()
    executar([
        Thread(target=tarefa_demorada, args=(f'Tarefa {numero}', segundos))
        for numero, segundos in enumerate((1.5, 1, 0.5), start=1)
    ])
    print(f'As 3 tarefas levaram {time.perf_counter() - inicio:.1f}s no total\n')

    bilheteria = Bilheteria(estoque=10)
    executar([
        Thread(target=bilheteria.vender, args=(quantidade,))
        for quantidade in (3, 2, 4, 2, 1)
    ])
    print('Estoque final:', bilheteria.estoque)
