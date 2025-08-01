def leiaString(frase):
    """
    Lê uma string do usuário, semelhante ao input(), mas não permite entrada vazia.
    Exibe uma mensagem de erro se a entrada estiver vazia, solicitando nova tentativa.
    :param frase: Mensagem a ser exibida para solicitar a entrada.
    :return: String digitada pelo usuário (não vazia).
    """
    while True:
        texto = str(input(frase)).strip()
        if len(texto)==0:
            print('\033[31mERRO! O nome não pode ser vazio.\033[m')
        else:
            return texto


def leiaInt(frase):
    """
    Lê um número inteiro do usuário, tratando erros de tipo.
    Exibe uma mensagem de erro se a entrada não puder ser convertida para inteiro.
    :param frase: Mensagem a ser exibida para solicitar a entrada.
    :return: Inteiro digitado pelo usuário.
    """
    while True:
        try:
            n = int(input(frase))
            return n
        except ValueError:
            print('\033[31mEntrada de inteiro inválida! Tente novamente.\033[m')