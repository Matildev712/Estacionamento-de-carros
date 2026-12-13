
#Esta classe define objetos do tipo veiculo tem com atributos a matrícula, o tipo, a marca, o modelo, o proprietário e o ano
#e métodos para imprimir as informações dos veículos e para comparar veículos
class Veiculo:
    def __init__ (self,matricula,tipo,marca,modelo,proprietario,ano):
        self.__matricula=matricula
        self.__tipo=tipo
        self.__marca=marca
        self.__modelo=modelo
        self.proprietario=proprietario
        self.__ano=ano

#Conseguir consultar os atributos escondidos
    @ property
    def matricula(self):
        return self.__matricula
    @ property
    def tipo(self):
        return self.__tipo
    @ property
    def marca(self):
        return self.__marca
    @ property
    def modelo(self):
        return self.__modelo
    @ property
    def ano(self):
        return self.__ano

    def __str__(self):
        #Função qeu imprime a informação de um veículo
        return f"{self.__matricula},{self.__tipo},{self.__marca},{self.__modelo},{self.proprietario},{self.__ano}"


    def __eq__(self, other):
        #Função que permite comparar veículos

       #execao se other não for da class Veiculo
        return self.__matricula == other.__matricula