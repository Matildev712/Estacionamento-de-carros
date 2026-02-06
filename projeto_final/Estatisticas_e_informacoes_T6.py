import math #Biblioteca usada para o cálculo do raio
import matplotlib.pyplot as plt #Biblioteca usada para criar graficos
from rich.console import Console #Biblioteca usada para colocar cores no menú
from rich.text import Text #Biblioteca usada para colocar cores no menú
import numpy as np #Biblioteca usada para manipular vetores

def desenha_circulos(lista_de_parques):
    #Função que desenha um mapa dos parques. Cada parque é representado por um círculo cujo centro corresponde à
    #localização (latitude, longitude) e o raio é proporcional à capacidade. A cor do círculo está relacionada com a
    #taxa de ocupação do parque.

    #Os eixos do gráfico são escalados para garantir que a representação é feita por círculos e não por elipses e para
    #garantir também que são apenas representadas as gamas de latitudes e longitudes correspondentes aos parques
    #representados. Isto assegura que a representação não tem círculos demasiado pequenos. Ou seja, o gráfico adapta-se
    #à localização dos parques.

    try:
        if len(lista_de_parques) == 0: #A lista de parques está vazia
            #Emite erro
            raise ValueError('Não há parques registados.')

        #Listas que guardam as latitudes e longitudes máximas e mínimas dos círculos não escalados (função dos centros e
        #dos raios)
        max_latitude = [] #Latitudes máximas (uma por parque)
        min_latitude = [] #Latitudes mínimas (uma por parque)
        max_longitude = [] #Longitudes máximas (uma por parque)
        min_longitude = [] #Longitudes mínimas (uma por parque)

        #Itera sobre todos os parques
        for parque in lista_de_parques:
            latitude = parque.localizacao[0] #Latitude do centro
            longitude = parque.localizacao[1] #Longitude do centro
            raio = 3 * math.log(parque.capacidade, 10) #Raio (função da capacidade)
            #Calcula latitudes e longitudes máximas e mínimas e insere nas listas correspondentes
            max_latitude.append(latitude + raio)
            min_latitude.append(latitude - raio)
            max_longitude.append(longitude + raio)
            min_longitude.append(longitude - raio)

        #Calcula os máximos e mínimos absolutos das listas; estes valores serão usados para determinar os limites dos eixos
        latitude_maxima = max(max_latitude)
        latitude_minima = min(min_latitude)
        longitude_maxima = max(max_longitude)
        longitude_minima = min(min_longitude)

        #Garante que os máximos e mínimos estão dentro das gamas das latitudes e longitudes
        x_max = min(latitude_maxima, 90)
        x_min = max(latitude_minima, -90)
        y_max = min(longitude_maxima, 180)
        y_min = max(longitude_minima, -180)

        #Calcula os escalamentos a aplicar às latitudes e longitudes, por forma a que ambas as gamas passem a ser iguais a 1
        escalamento_latitude = 1 / (latitude_maxima - latitude_minima)
        escalamento_longitude = 1 / (longitude_maxima - longitude_minima)

        #Escala os limites do gráfico
        lim_min_x = x_min * escalamento_latitude
        lim_max_x = x_max * escalamento_latitude
        lim_min_y = y_min * escalamento_longitude
        lim_max_y = y_max * escalamento_longitude

        #Inicia o desenho do gráfico, colocando uma margem de 10% entre os círculos e os eixos
        pad = 0.1 #Margem
        fig, ax = plt.subplots()
        ax.set_xlim(lim_min_x - pad, lim_max_x + pad)
        ax.set_ylim(lim_min_y - pad, lim_max_y + pad)
        ax.set_box_aspect(1)

        #Lista de dicionários para armazenar todos os círculos criados
        lista_circulos = []
        #Itera sobre todos os parques
        for parque in lista_de_parques:
            #Inicializa um dicionário vazio
            circulos_dit = {}
            #Define o centro do círculo aplicando o escalamento
            latitude_grafico = parque.localizacao[0] * escalamento_latitude
            longitude_grafico = parque.localizacao[1] * escalamento_longitude
            centro = latitude_grafico, longitude_grafico
            label = parque.nome
            #Define o raio do círculo aplicando o escalamento da latitude
            raio = 3 * math.log(parque.capacidade, 10) * escalamento_latitude
            #Calcula a taxa de ocupação para definir a cor do círculo
            taxa_de_ocupacao = ((len(parque.veiculos_no_parque) * 100) / parque.capacidade)
            if taxa_de_ocupacao < 75:
                cor = 'green'  # Menos de 75% de ocupação
            elif taxa_de_ocupacao < 100:
                cor = 'yellow'  # Entre 75% e 100% de ocupação
            else:
                cor = 'red'  # Parque cheio
            #Insere a informação do círculo no dicionário
            circulos_dit['centro'] = centro
            circulos_dit['raio'] = raio
            circulos_dit['cor'] = cor
            circulos_dit['label'] = label
            lista_circulos.append(circulos_dit)

        #Itera sobre todos os círculos
        for c in lista_circulos:
            #Desenha círculo
            circle = plt.Circle(c['centro'], c['raio'], color=c['cor'], alpha=0.5)
            ax.add_patch(circle)

            #Adiciona uma legenda a cada círculo, contendo o nome do parque correspondente
            #Ajusta o tamanho da fonte em função do raio para o texto não ficar demasiado pequeno ou demasiado grande
            fontsize_proporcional = raio * 1.5
            if fontsize_proporcional < 8:
                fontsize = 8
            elif fontsize_proporcional > 16:
                fontsize = 16
            else:
                fontsize = fontsize_proporcional
            #Adiciona a legenda no centro do círculo
            ax.text(
                c['centro'][0],  #Coordenada x
                c['centro'][1],  #Coordenada y
                c['label'],  #Texto a ser exibido
                color="black",  #Cor do texto
                fontsize=fontsize,  #Tamanho da fonte
                ha="center",  #Alinhamento horizontal (center para centralizar)
                va="center"  #Alinhamento vertical (center para centralizar)
            )

        #Define as legendas dos eixos tendo em conta os escalamentos efetuados; são colocados 5 ticks em cada eixo
        step_ex = (lim_max_x - lim_min_x) / 4 #Distância entre ticks, eixo das latitudes
        init_ex = lim_min_x #Valor inicial, eixo das latitudes
        step_ey = (lim_max_y - lim_min_y) / 4 #Distância entre ticks, eixo das longitudes
        init_ey = lim_min_y #Valor inicial, eixo das longitudes
        #Vetor de ticks, eixo das latitudes
        ticks_x = np.array(
            [init_ex, init_ex + step_ex, init_ex + (2 * step_ex), init_ex + (3 * step_ex), init_ex + (4 * step_ex)])
        #Vetor de ticks, eixo das longitudes
        ticks_y = np.array(
            [init_ey, init_ey + step_ey, init_ey + (2 * step_ey), init_ey + (3 * step_ey), init_ey + (4 * step_ey)])
        step_x = (x_max - x_min) / 4 #Distância entre legendas, eixo das latitudes
        step_y = (y_max - y_min) / 4 #Distância entre legendas, eixo das longitudes
        #Vetor de legendas, eixo das latitudes
        labels_array_x = np.array(
            [x_min, x_min + step_x, x_min + (2 * step_x), x_min + (3 * step_x), x_min + (4 * step_x)])
        labels_x = np.round(labels_array_x, 1) #Arrendonda para 1 casa decimal
        #Vetor de legendas, eixo das longitudes
        labels_array_y = np.array(
            [y_min, y_min + step_y, y_min + (2 * step_y), y_min + (3 * step_y), y_min + (4 * step_y)])
        labels_y = np.round(labels_array_y, 1) #Arrendonda para 1 casa decimal
        #Desenha ticks e legendas
        plt.xticks(ticks_x, labels_x)
        plt.yticks(ticks_y, labels_y)

        #Define legendas para as 3 cores dos círculos, criando 3 círculos que estarão invisíveis
        verde_circle = plt.Circle((0, 0), 1, color='green', alpha=0.5)
        amarelo_circle = plt.Circle((0, 0), 1, color='yellow', alpha=0.5)
        vermelho_circle = plt.Circle((0, 0), 1, color='red', alpha=0.5)

        #Adiciona as legendas
        plt.legend(
            [verde_circle, amarelo_circle, vermelho_circle],  #Círculos que representam as cores
            ['de 0-75% cheio', 'de 75-100% cheio ', '100% cheio'],  #Legendas de cada circulo
            title="Taxa de Ocupação", #Título
            title_fontsize=9,  #Tamanho da fonte do título
            #Posiciona legendas no canto superior direito
            loc='lower right',
            bbox_to_anchor=(1.33, 0.86),
            fontsize=7  #Tamanho da fonte da legenda
        )
        #Adiciona título do gráfico
        plt.title("$Mapa$ $de$ $Parques$")
        #Adiciona legendas dos eixos
        plt.xlabel("Latitude")
        plt.ylabel("Longitude")
        plt.show(block=False)
        print('O gráfico foi criado com sucesso!')
    except Exception as e:
        print(f"Erro:{e}")

def desenha_barras(lista_de_parques):
    #Função que desenha um gráfico de barras. Cada barra corresponde a um ano e o seu valor corresponde ao número
    #de veículo registados nesse ano

    try:
        if len(lista_de_parques) == 0:  # A lista de parques está vazia
            #Emite erro
            raise ValueError('Não há parques registados.')
        ocupacao_total = 0 #Variável que acumula ocupação dos parques
        #Itera sobre a lista de parques
        for parque in lista_de_parques:
            #Acrescenta a ocupação deste parque à ocupação total
            ocupacao_total+=len(parque.veiculos_no_parque)
        if ocupacao_total==0: #Ocupação é nula
            #Emite erro
            raise ValueError('Não há veículos registados nos parques.')

        #Dicionário que tem como chave o ano de registo e tem como valor o número de veículos registados nesse ano
        barras_dict = {}

        #Itera sobre a lista de parques
        for parque in lista_de_parques:
            #Itera sobre a lista de veículos no parque
            for veiculo in parque.veiculos_no_parque:
                #Retira os espaços para que estes sejam bem processados no dicionário
                ano = str(veiculo.ano).strip()
                if ano not in barras_dict:  #Ano não é uma chave do dicionário
                    #Inicializa a chave no dicionário
                    barras_dict[ano] = 1
                else:  #Ano já é uma chave do dicionário
                    #Acrescenta um ao valor do dicionário
                    barras_dict[ano] += 1

        #Cria um grafico de barras onde o eixo do x é o ano de registo e o eixo do y é o número de carros
        #registado em cada ano
        plt.bar(sorted(barras_dict.keys()), barras_dict.values())
        plt.xlabel("Ano")
        plt.ylabel("Quantidade de Veículos")
        plt.title("Veículos por ano de registo")
        #Roda as legendas das barras de modo a que os anos a que cada barra corresponde sejam legíveis
        plt.xticks(rotation=45)
        plt.show(block=False)
        print('O gráfico foi criado com sucesso!')
    except Exception as e:
        print(f"Erro: {e}")



console = Console()
def menu_estatisticas(lista_de_parques):
    #Função que cria um menú interativo que permite ao utilizador fazer as operações que envolvem estatísticas
    #sobre os parques

    #Imprime opções do menú de gestão de parques
    titulo = Text(f"[bold magenta] Menú de Estatísticas[/bold magenta]", style="bold magenta",
                  justify="right")
    menu=f"""
    {titulo}
    [bold green]1.[/bold green]Número total de lugares livres
    [bold green]2.[/bold green]Taxa de ocupação média
    [bold green]3.[/bold green]Número de parques privados
    [bold green]4.[/bold green]Veículos por ano de registo
    [bold green]5.[/bold green]Visualizar mapa de parques
    [bold red]0.[/bold red]Voltar
    """
    console.print(menu)

    opcao=1
    #Ciclo while que permite ao utilizador navegar no menú até querer sair colocando a opção 0
    while opcao != 0:

        try:
            #Utilizador insere a opção pretendida
            opcao = int(console.input('[bold blue] Selecione a opção pretendida: [/bold blue] '))
        except ValueError:
            #Erro se não é inserido um número inteiro
            print("Erro: Insira um número válido.")
            continue

        try:
            if opcao == 1: #Número total de lugares livres
                if len(lista_de_parques)<=0: #Lista de parques está vazia
                    #Emite erro
                    raise ValueError('Não há parques registados.')

                ocupacao=0 #Variável de contagem dos lugares ocupados em cada parque
                capacidade=0 #Variável que acumula a capacidade de todos os parques

                #Itera sobre a lista de parques
                for parque in lista_de_parques:
                    #Acrescenta à variável ocupacao o número de lugares ocupados neste parque
                    ocupacao+=len(parque.veiculos_no_parque)
                    #Acrescenta à variável capacidade a capacidade deste parque
                    capacidade+=parque.capacidade
                #Imprime o número total de lugares livres
                print(f"Total de lugares livres: {capacidade - ocupacao}")

            elif opcao == 2: #Taxa de ocupação média
                try:
                    if len(lista_de_parques)<=0: #Lista de parques  está vazia
                        #Emite erro
                        raise ValueError('Não há parques registados.')
                    ocupacao=0 #Variável de contagem dos lugares ocupados em cada parque
                    capacidade=0 #Variável de contagem do numero de lugares máximos de cada parque

                    #Itera sobre a lista de parques
                    for parque in lista_de_parques:
                        #Acrescenta à variável ocupacao os lugares ocupados nesse parque
                        ocupacao+=len(parque.veiculos_no_parque)
                        #Acrescenta à variável capacidade a capacidade deste parque
                        capacidade+=parque.capacidade

                    #Calcula a taxa de ocupação media
                    taxa_de_ocupacao_media =ocupacao*100/capacidade
                    print(f"Taxa de ocupação média: {taxa_de_ocupacao_media:.2f}%")
                    #.: Indica que vamos especificar o formato dos números.
                    #2: Define o número de casas decimais que serão exibidas (neste caso, 2).
                    #f: Indica que o número é um float (número decimal).
                except Exception as e:
                    print(f"Erro: {e}")

            elif opcao == 3: #Número de parques privados
                numero_privados=0 #Variável de contagem dos parques privados registados

                try:
                    #Itera sobre a lista de parques
                    for parque in lista_de_parques:
                        if parque.privacidade_parque():#Parque é privado
                            #Incrementa o número de parques privados
                            numero_privados+=1
                    #Calcula a percentagem de parques privados
                    percentagem_privados=numero_privados*100/len(lista_de_parques)
                    print(f"{numero_privados} ,({percentagem_privados:.2f}%)")

                except ZeroDivisionError:
                    #Emite erro caso não haja parque registados
                    print('Erro:Não há parques registados.')

            elif opcao == 4: #Veículos por ano de registo
                #Chama função que cria um gráfico de barras
               desenha_barras(lista_de_parques)

            elif opcao == 5: #Visualizar mapa de parques
                #Chama função que cria um gráfico com círculos a fazer de mapa de parques
                desenha_circulos(lista_de_parques)

            elif opcao == 0: #Sair do parque
                console.print(f'A sair do {titulo}...')
                break

            else: #Opção inválida
                #Emite erro
                raise ValueError("Opção inválida. Escolha entre 0 e 5.")

        except Exception as e:
            print(f"Erro: {e}")





