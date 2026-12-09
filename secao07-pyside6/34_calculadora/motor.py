"""Regras de cálculo, sem depender da interface."""

import math
import re

OPERADORES = '+-*/^'
TAMANHO_MAXIMO = 18


def numero_em_digitacao(texto: str) -> bool:
    """Diz se o texto pode virar um número (ex.: '', '-', '2.')."""
    return (
        len(texto) <= TAMANHO_MAXIMO
        and re.fullmatch(r'-?[0-9]*\.?[0-9]*', texto) is not None
    )


def converter(texto: str) -> float | None:
    """Converte para float ou retorna None se não for um número."""
    try:
        return float(texto)
    except ValueError:
        return None


def calcular(esquerda: float, operador: str, direita: float) -> float:
    """Faz a conta; levanta ArithmeticError ou ValueError se for impossível."""
    match operador:
        case '+':
            resultado = esquerda + direita
        case '-':
            resultado = esquerda - direita
        case '*':
            resultado = esquerda * direita
        case '/':
            resultado = esquerda / direita
        case '^':
            resultado = math.pow(esquerda, direita)
        case _:
            raise ValueError(f'Operador inválido: {operador!r}')
    if not math.isfinite(resultado):
        raise OverflowError('Resultado grande demais')
    return resultado


def formatar(valor: float) -> str:
    """Mostra o número sem casas decimais desnecessárias."""
    return f'{valor:.12g}'
