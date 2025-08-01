def criar_arquivo_se_nao_existe(nome_arquivo):
    """
    Cria um arquivo com dado nome caso ele não exista
    Se o arquivo já existir, uma mensagem informativa será exibida.
    Caso contrário, o arquivo é criado e uma mensagem de sucesso é exibida.
    :param nome_arquivo: Nome do arquivo a ser criado (deve incluir .txt).
    """
    try:
        open(nome_arquivo,"x")
        print(f'Arquivo {nome_arquivo} criado com sucesso!')
    except FileExistsError:
        print(f'O arquivo de registro já existe, podemos continuar a execução.')
    except Exception as error:
        print(f'ERRO ao criar arquivo: {error}')

def abrir_arquivo(nome_do_arquivo,comando):
    """
    Abre um arquivo com o nome e modo de acesso especificados.
    :param nome_do_arquivo: Nome do arquivo a ser aberto.
    :param comando: Modo de abertura (por exemplo, 'r', 'a', 'w').
    :return: Objeto do arquivo aberto, ou nada em caso de erro.
    """
    try:
        arquivo = open(nome_do_arquivo,comando)
        return arquivo
    except Exception as error:
        print(f'ERRO NA ABERTURA DO ARQUIVO: {error}')

def fechar_arquivo(var_arquivo):
    """
    Fecha um arquivo que foi aberto anteriormente.
    :param var_arquivo: Objeto de arquivo que será fechado.
    """
    try:
        var_arquivo.close()
    except Exception as error:
        print(f'ERRO NO FECHAMENTO DO ARQUIVO: {error}')

def adicionar_pessoa_arquivo(nome_arquivo, nome='desconhecido',idade=0):
    """
    Adiciona o registro de uma pessoa (nome e idade) ao final de um arquivo.
    Os dados são adicionados no formato: Nome,Idade\\n
    :param nome_arquivo: Nome do arquivo onde os dados vão ser salvos.
    :param nome: Nome da pessoa a ser adicionada (padrão: 'desconhecido').
    :param idade: Idade da pessoa a ser adicionada (padrão: 0).
    """
    try:
        arquivo = open(nome_arquivo,'a')
        arquivo.write(f"{nome},{idade}\n")
        return print(f'{nome} adicionado(a) com sucesso.')
    except Exception as error:
        print(f'ERRO ao adicionar pessoa: {error}')
