"""Exercício 9: lista de compras com inserir, apagar e listar."""


def listar(lista: list[str]) -> None:
    """Mostra o índice e o nome de cada item."""
    if not lista:
        print('A lista está vazia.')
    for indice, item in enumerate(lista):
        print(indice, item)


def apagar(lista: list[str]) -> None:
    """Pede um índice e apaga o item correspondente."""
    listar(lista)
    if not lista:
        return
    try:
        indice = int(input('Índice para apagar: '))
        if indice < 0:
            raise IndexError
        removido = lista.pop(indice)
    except ValueError:
        print('Digite um número inteiro.')
    except IndexError:
        print('Esse índice não existe na lista.')
    else:
        print(f'"{removido}" foi apagado.')


def main() -> None:
    """Executa o menu; Ctrl+C ou Ctrl+D encerram o programa."""
    lista: list[str] = []
    while True:
        opcao = input('[i]nserir [a]pagar [l]istar: ').strip().lower()
        if opcao == 'i':
            item = input('Item: ').strip()
            if item:
                lista.append(item)
            else:
                print('O nome do item não pode ser vazio.')
        elif opcao == 'a':
            apagar(lista)
        elif opcao == 'l':
            listar(lista)
        else:
            print('Opção inválida. Escolha i, a ou l.')


if __name__ == '__main__':
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print('\nAté logo!')
