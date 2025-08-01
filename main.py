#   Esse é um pequeno sistema que reúne diversos dos conhecimentos adquiridos 
#no Curso em Vídeo de Python, Mundo 1,2 e 3.
#   Ele traz organização e reaproveitamento de código por modularização, trata as 
#entradas, manipula arquivos e também variáveis compostas.
#   O sistema é capaz de registrar pessoas, salvar perfis em um arquivo de texto
#e exibir em tela, de forma tabulada, todos os perfis até então cadastrados, sem
#perder informações com o tempo.

from utilidades import interface
from utilidades import arquivo
from utilidades import leitores
from utilidades import lista
from time import sleep

nome_do_arquivo = 'ExFinal.txt'
opcoes = ['Ver Pessoas Cadastradas', 'Cadastrar nova pessoa','Sair do Programa']
arquivo.criar_arquivo_se_nao_existe(nome_do_arquivo)
lista_perfis = []

while True:
    try:
        interface.imprimir_menu(opcoes)
        opcao = leitores.leiaInt('Sua opção:')
        sleep(0.2)

        if opcao<1 or opcao>len(opcoes):
            print('\033[31mERRO! Digite uma opção válida do nosso menu.\033[m')

        if opcao==1:
            interface.imprimir_titulo(opcoes[opcao-1],True)
            arquivo_teste = arquivo.abrir_arquivo(nome_do_arquivo,'r')
            lista_perfis= arquivo_teste.readlines()
            lista.imprimir_tabulado(lista_perfis)
            arquivo.fechar_arquivo(arquivo_teste)
        elif opcao==2:
            interface.imprimir_titulo(opcoes[opcao-1],True)
            nome = leitores.leiaString('Insira o nome da pessoa: ')
            while True:
                idade = leitores.leiaInt('Insira a idade da pessoa: ')
                if idade<=0:
                    print('Idade negativa é um valor inválido.')
                else:
                    break
            arquivo.adicionar_pessoa_arquivo(nome_do_arquivo,nome,idade)
        elif opcao==3:
            interface.imprimir_titulo(opcoes[opcao-1],True)
            break
        sleep(1)

    except Exception as error:
        sleep(0.2)
        print(f'\033[31mERRO! Algo inesperado reportou: {error}\033[m')

lista_perfis.clear()
print('\033[37mFIM DO PROGRAMA. OBRIGADO!\033[m')
