from Gestão_de_parques_main_T4 import ficheiro_para_dicionario
from Estatisticas_e_informacoes_T6 import desenha_circulos
import random #Biblioteca usada para atribuir aleatoriamente carros a parques
from Class_parque_T3 import Parque

veiculo_dict=ficheiro_para_dicionario()
lista_de_parques = [Parque("Parque Central", (20, 170), "Público", 5000),
    Parque("Parque da Cidade", (34, 40), "Público", 3000),
    Parque("Parque do Campo Grande", (-47, 60), "Público", 500),
    Parque("Parque Eduardo VII", (40.0945, -30), "Público", 30),
    Parque("Parque Leste", (80, 5), "Público", 800),
    Parque("Parque Oeste", (-40, 20), "Público", 100),
    Parque("Parque Equatorial", (0.0, 0.0), "Público", 8000),
    Parque("Parque Deserto", (-33.6, -160), "Público", 350),
    Parque("Parque Tropical", (-15.2, 45.7), "Público", 3000)]

#Iterar sobre todos os veículos no dicionário
for veiculo in veiculo_dict.values():
    #Escolhe aleatoriamente um parque
    parque=random.choice(lista_de_parques)
    #Adiciona o veículo ao parque escolhido
    parque.registar_entrada(veiculo,veiculo_dict)

#Testa o gráfico verificar gráfico de mapa de parques
print(desenha_circulos(lista_de_parques))

