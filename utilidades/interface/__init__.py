def imprimir_separador():
    """
    Imprime uma linha separadora composta por 30 hifens ('-').
    """
    print('-'*30)

def imprimir_titulo(frase=' ',colorido = False):
    """
    Imprime um título centralizado com separadores acima e abaixo.
    Pode opcionalmente exibir o título em rosa, utilizando códigos de escape ANSI
    :param frase: Frase principal do título a ser exibido (' ' por padrão)
    :param colorido: Booleano se será impresso em rosa ou não (False por padrão)
    """
    imprimir_separador()
    if colorido:
        print(f'\033[35m{frase:^30}\033[m')
    else:
        print(f'{frase:^30}')
    imprimir_separador()


def imprimir_menu(lista):
    """
    Exibe um menu numerado a partir de uma lista de opções.
    O título 'MENU PRINCIPAL' é exibido com destaque, e cada item da lista é numerado
    e formatado com cores.
    :param lista: Lista de strings contendo quais opções terão no menu principal.
    """
    imprimir_titulo('MENU PRINCIPAL')
    c=1
    for item in lista:
        print(f'\033[33m{c}\033[m - \033[34m{item}\033[m')
        c+=1
    imprimir_separador()