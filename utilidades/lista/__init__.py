def limpar_quebra_de_linha(lista_de_strings):
    """
    Remove quebras de linha, ('\n') de todas as strings contidas na lista diretamente
    :param lista_de_strings: lista de strings que serão limpas
    """
    for i in range(len(lista_de_strings)):
        lista_de_strings[i] = lista_de_strings[i].replace('\n','')

def organizar_lista(lista):
    """
    Faz a conversão de uma dada lista em uma lista de dicionários com chaves 'Nome' e 'Idade'.
    Os perfis devem ser separados por vírgula para pleno funcionamento.
    :param lista: Lista de strings representando pessoas no formato 'Nome,Idade'.
    :return: lista de dicionários com todos os dados organizados.
    """
    limpar_quebra_de_linha(lista)
    organizada = []
    perfil = {}
    for pessoa in lista:
        dados = pessoa.split(',')
        perfil['Nome'] =dados[0]
        perfil['Idade'] = dados[1]

        organizada.append(perfil.copy())
        perfil.clear()
    return organizada
    
def imprimir_tabulado(lista_de_strings):
    """
    Imprime todos os dados de uma dada lista de strings (todas em formato 'Nome,Idade') os formatando em colunas
    Caso a lista esteja vazia, exibe uma mensagem.
    :param lista_de_strings: Lista de strings contendo nome e idade separados por uma vírgula
    """
    impressao = organizar_lista(lista_de_strings)
    if not lista_de_strings:
        print('Nenhum registro para exibir')
        return
    for perfil in impressao:
        print(f'{(perfil["Nome"]):<20}{(perfil["Idade"]):>3} anos')
