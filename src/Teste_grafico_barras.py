from Gestão_de_parques_main_T4 import ficheiro_para_dicionario
from Estatisticas_e_informacoes_T6 import desenha_barras
import random #Biblioteca usada para atribuir aleatoriamente carros a parques
from Class_parque_T3 import Parque

veiculo_dict=ficheiro_para_dicionario()
lista_de_parques = [Parque("Parque Central", (20.0, 150), "Público", 300),
                    Parque("Parque da Cidade", (34, 130), "Publico", 600),
                    Parque("Parque do Campo Grande", (30.0, 100), "Publico", 1200),
                    Parque("Parque Eduardo VII", (40.0945, 119.1553), "Publico", 30)]

#Iterar sobre todos os veículos no dicionário
for veiculo in veiculo_dict.values():
    # Escolhe aleatoriamente um parque
    parque=random.choice(lista_de_parques)
    # Adiciona o veículo ao parque escolhido
    parque.registar_entrada(veiculo,veiculo_dict)

#Testa o gráfico verificar gráfico de barras
print(desenha_barras(lista_de_parques))