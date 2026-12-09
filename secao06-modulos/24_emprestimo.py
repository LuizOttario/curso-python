"""Exercício 24: datas e parcelas de um empréstimo."""

from datetime import date
from decimal import ROUND_HALF_UP, Decimal

from dateutil.relativedelta import relativedelta

VALOR = Decimal('1000000.00')
DATA_EMPRESTIMO = date(2020, 12, 20)
QUANTIDADE_PARCELAS = 5 * 12


def formatar_real(valor: Decimal) -> str:
    """Formata no padrão brasileiro: R$ 1.234,56."""
    texto = f'{valor:,.2f}'.translate(str.maketrans(',.', '.,'))
    return f'R$ {texto}'


def gerar_parcelas(
    total: Decimal, inicio: date, quantidade: int
) -> list[tuple[date, Decimal]]:
    """Gera vencimento e valor; a última parcela corrige o arredondamento."""
    valor = (total / quantidade).quantize(Decimal('0.01'), ROUND_HALF_UP)
    parcelas = [
        (inicio + relativedelta(months=numero), valor)
        for numero in range(1, quantidade)
    ]
    ultima = total - valor * (quantidade - 1)
    parcelas.append((inicio + relativedelta(months=quantidade), ultima))
    return parcelas


if __name__ == '__main__':
    parcelas = gerar_parcelas(VALOR, DATA_EMPRESTIMO, QUANTIDADE_PARCELAS)
    for vencimento, valor in parcelas:
        print(f'{vencimento:%d/%m/%Y} {formatar_real(valor)}')

    total_pago = sum((valor for _, valor in parcelas), Decimal())
    print(f'\nTotal pago: {formatar_real(total_pago)}')
    print(f'Bate com o empréstimo? {"Sim" if total_pago == VALOR else "Não"}')
