#O meu projeto está organizado em vários ficheiros. Cada ficheiro corresponde a uma tarefa do projeto, exceto as tarefas
#T2 e T4, ambas colocadas neste ficheiro.

from Class_veiculo_T1 import Veiculo #T1-Classe Veiculo
from Class_parque_T3 import Parque #T3-Classe Parque
from Gestão_de_parque_T5 import menu_gestao_de_parque #T5-Gestão de um parque
from Estatisticas_e_informacoes_T6 import menu_estatisticas #T6-Estatísticas e informações
from rich.console import Console #Biblioteca usada para colocar cores no menú
from rich.text import Text #Biblioteca usada para colocar cores no menú

def ficheiro_para_dicionario():
    #Função que cria um dicionário de veículos a partir de informação guardada num ficheiro
    #O dicionário armazena objetos do tipo Veiculo; tem como chave a matrícula do veículo e valor o objeto correspondente
    #O ficheiro que guarda a informação os veículos tem nome registo(1).txt

    #Inicializa o dicionário vazio
    veiculo_dict = {}
    #Abre o ficheiro e lê linha por linha
    file=open('registo.txt', 'r')
    for line in file:
        #Cria uma lista de "strings" com os atributos dos veículos
        atributos = line.strip().split(',')
        #Verifica se a linha tem o número correto de atributos
        if len(atributos) == 6:
            #Cria um objeto Veiculo usando a lista atributos
            veiculo = Veiculo(matricula=atributos[0], tipo=atributos[1], marca=atributos[2], modelo=atributos[3], proprietario=atributos[4],
                              ano=atributos[5])
            #Insere veículo no dicionário usando a matrícula como chave
            veiculo_dict[veiculo.matricula] = veiculo
        else:
            print(f"Erro: Linha inválida encontrada - {line}")
    return veiculo_dict


def criar_parques(lista_de_parques):
    #Função que cria um novo parque

    nome=input('Nome:')
    if nome=='':#Nenhum nome é inserido
        #Emite erro
        raise ValueError('Nome Invalido')
    #Ciclo que percorre todos os parques na lista_de_parques
    for parque in lista_de_parques:

        if parque.nome ==nome:#O nome inserido pelo utilizador já está na lista_de_parques
        #Se ja existir emitir mensagem de erro
            raise ValueError('Já existe um parque com esse nome.')

    localizacao=input('Localização (latitude,longitude):')
    #Converte o intervalo da localização inserido pelo utilizador num tuple
    localizacao = eval(localizacao)
    if not isinstance(localizacao, tuple):#Localização não foi convertida num tuple
        #Emite erro
        raise ValueError('Localização invalida. Insira (latitude,longitude).')

    latitude = localizacao[0]
    longitude = localizacao[1]
    for parque in lista_de_parques:
        if parque.localizacao ==localizacao:#Localização igual a outra já existente
            raise ValueError('Já há um parque nessa localização')

    if not (-90<=latitude and latitude<=90) :#A latitude não está no intervalo defenido
        #Emite erro
        raise ValueError('Coordenadas Invalidas.Latitude inválida. Deve estar entre -90 e 90.')

    if not (-180<=longitude and longitude<=180):#A longitude não está no intervalo defenido
        #Emite erro
        raise ValueError('Coordenadas Invalidas.Longitude inválida. Deve estar entre -180 e 180.')

    capacidade=int(input('Capacidade:'))
    if capacidade<=0:#A capacidade é negativa ou nula
        #Emite erro
        raise ValueError('Capacidade inválida. Não pode ser nula nem negativa.')
    privacidade=input('Privado(s/n):')
    if privacidade=='s':#Utilizador responder que s
        #Atributo privacidade atualiza para Privado
        privacidade='Privado'

    elif privacidade=='n':#Utilizador responder que n
        #Atributo privacidade atualiza para Público
        privacidade='Público'

    else:#O utilizador escreve qualquer outra coisa sem ser s/n
        #Emite mensagem de erro
        raise ValueError('Opção inválida para privacidade. Escolha "s" ou "n".')

    #Cria o parque com a informação inserida pelo utilizador
    parque = Parque(nome, localizacao, privacidade, capacidade)
    #Imprime ao utilizador o parque que acabou de criar
    print(f'Parque criado: {parque}')
    #Junta o parque criado a lista_de_parques
    lista_de_parques.append(parque)


def remover_parque(lista_de_parques):
    #Função que remove um parque

    if len(lista_de_parques) == 0:#Lista de parques está vazia
        #Emite um erro
        raise ValueError('Não há parques registados')
    #O utilizador insere o parque que quer remover
    nome = input('Nome:')
    #Itera sobre todos os parques existentes
    for parque in lista_de_parques:
        if parque.nome ==nome: #Encontra o parque que o utilizador pretende
            lista_de_parques.remove(parque)
            print(f'{nome} removido ')
            return
    #O nome do parque não está na lista
    #Emite mensagem de erro
    raise ValueError('Não existe um parque com esse nome.')




console=Console()
def menu_gestao_parques():
    #Função que cria um menú interativo que permite ao utilizador fazer várias operações que envolvem parques

    #Cria dicionário de veículos
    veiculo_dict = ficheiro_para_dicionario()
    #Inicializa lista para armazenar os objetos do tipo Parque
    lista_de_parques = [#Parque("Parque Central", (20, 170), "Privado",4 ),
    #Parque("Parque da Cidade", (34, 40), "Público", 10),
    #Parque("Parque do Campo Grande", (-47, 60), "Público", 3),
    #Parque("Parque Eduardo VII", (40.0945, -30), "Público", 30),
                       ]

    #Imprime opções do menú de gestão de parques
    titulo = Text(f"[bold magenta] Menú de Gestão de Parques[/bold magenta]", style="bold magenta",
                  justify="right")
    menu = f"""
    {titulo}
    [bold green]1.[/bold green] Listar parques
    [bold green]2.[/bold green] Gerir parque
    [bold green]3.[/bold green] Criar parque
    [bold green]4.[/bold green] Remover parque
    [bold green]5.[/bold green] Estatísticas e informações
    [bold red]0.[/bold red] Sair """
    console.print(menu)

    opcao = 1
    #Ciclo while que permite ao utilizador navegar no menú até querer sair colocando a opção 0
    while opcao!=0:

        try:
            #Utilizador insere a opção pretendida
            opcao = int(console.input('[bold blue] Selecione a opção pretendida: [/bold blue] '))
        except ValueError:
            #Erro se não é inserido um inteiro
            print("Erro: Insira um número válido.")
            continue

        try:
            if opcao==1: #Listar parques

                try:
                    if len(lista_de_parques)>0: #Lista de parques com pelo menos um parque
                        #Percorre todos os parques e imprime a informação de cada um
                        for parque in lista_de_parques:
                            print(parque)
                    else: #Lista de parques vazia
                        #Emite erro
                        raise ValueError('Não há parques registados.')
                except Exception as e:
                    print(f'Erro: {e}')

            elif opcao==2: #Gerir parque
                try:
                    if len(lista_de_parques) == 0: #Nã há parques registados
                        #Emite erro
                        raise ValueError('Não há parques registados.')

                    #Utilizador insere nome do parque a gerir
                    nome_parque = input('Qual é o nome do parque que pretende gerir: ')
                    #Lista para armazenar os nomes de todos os parques
                    # Itera sobre a lista de parques
                    for parque in lista_de_parques:
                        if parque.nome == nome_parque: # Deteta parque
                            #Chama função de menú de gestão de parque
                            menu_gestao_de_parque(parque, veiculo_dict, lista_de_parques)
                            console.print(menu)
                    # Itera sobre a lista de parques
                    for parque in lista_de_parques:
                        if parque.nome == nome_parque:#há um parque com o nome inserido
                            pass #Passar a frente
                        else: #Não há um parque com o nome inserido
                            #Emite erro
                            raise ValueError('Não há um parque com este nome.')
                except Exception as e:
                    print(f'Erro: {e}')

            elif opcao==3: #Criar parque

                try:
                    #Chama função para criar parque
                    criar_parques(lista_de_parques)
                except Exception as e:
                    print(f'Erro: {e}')

            elif opcao==4: #Remover parque

                try:
                    #Chama função para remover parques
                    remover_parque(lista_de_parques)
                except Exception as e:
                    print(f'Erro: {e}')

            elif opcao==5: #Estatísticas e informações
                #Chama a função qeu leva ao menú das estatísticas
                menu_estatisticas(lista_de_parques)
                console.print(menu)

            elif opcao==0: #Sair do menú
                console.print(f'A sair do {titulo}...')
                break

            else: #Opção inválida
                #Emite erro
                raise ValueError("Opção inválida. Escolha entre 0 e 5.")

        except Exception as e:
            print(f'Erro: {e}')

#Executa o programa
print(menu_gestao_parques())