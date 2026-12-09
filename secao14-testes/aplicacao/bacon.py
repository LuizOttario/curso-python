"""Função criada com TDD."""


def bacon_com_ovos(n: int) -> str:
    """Decide o café da manhã de acordo com os múltiplos de 3 e de 5."""
    # bool é subclasse de int, mas não faz sentido aqui.
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError('n deve ser um número inteiro')
    if n % 3 == 0 and n % 5 == 0:
        return 'Bacon com ovos'
    if n % 3 == 0:
        return 'Bacon'
    if n % 5 == 0:
        return 'Ovos'
    return 'Passar fome'
