from Class_veiculo_T1 import Veiculo #T1-Classe Veiculo

#Esta classe define objetos do tipo Parque tem com atributos o nome, a localização, a privacidade e a capacidade
#e métodos para permitir acesso a veículos a parque privados, revogar acesso a veículos a parques privados
#verificar se um parque é privado ou não, registar a entrada de veículos no parque, registar a saida de veículos do parque,
#verificar se um veículo está no parque, listar os veículos que estão no parque,
#listar os veículos que tem permissão para entrar no parque, calcular a ocupação do parque
# e fazer "print" das informações do parque
class Parque:
    def __init__(self, nome,localizacao,privacidade,capacidade):
        self.__nome = nome
        self.__localizacao = localizacao
        self.__privacidade = privacidade
        self.__capacidade = capacidade
        self.__veiculos_no_parque = []
        self.__veiculos_permitidos = []

    #propriedades que permitem consultar os atributos
    @ property
    def nome(self):
        return self.__nome
    @property
    def localizacao(self):
        return self.__localizacao
    @property
    def privacidade(self):
        return self.__privacidade
    @property
    def capacidade(self):
        return self.__capacidade
    @property
    def veiculos_no_parque(self):
        return self.__veiculos_no_parque
    @property
    def veiculos_permitidos(self):
        return self.__veiculos_permitidos


    def privacidade_parque(self):
        #Função que permite ao "script" perceber se o parque é Privado ou Publico.

        if self.__privacidade== 'Privado':
            return True
        else:
            return False

    def verificar_estadia(self, veiculo):
        #Função que permite verificar se um certo veiculo se encontra no parque

        if veiculo in self.__veiculos_no_parque: #O veiculo encontra-se no parque
            return True
        else: #O veículo naõ se encontra no parque
            return False


    def permitir_acesso(self,veiculo):
        #Função que Permite o Acesso de veículos a parques privados
        self.__veiculos_permitidos.append(veiculo)
        return


    def revogar_acesso(self,veiculo):
        #Função que revoga o acesso de um veículo a parques privados
        if veiculo in self.__veiculos_permitidos:
            self.__veiculos_permitidos.remove(veiculo)
        else:
            #Emite erro caso o veículo não tenha já permissão
            raise PermissionError('Este veículo já não tinha permissão para entrar no parque.')


    def registar_entrada(self,veiculo,veiculo_dict):
        #Função que regista entrada do veículo no parque
        if isinstance(veiculo,Veiculo): #Argumento veículo é da classe pretendida

            if not self.privacidade_parque():#O parque é publico
                #O veículo já está no parque e ainda há lugares disponíveis
                if (len(self.__veiculos_no_parque) < self.__capacidade) and veiculo not in self.__veiculos_no_parque:
                    #Adiciona o veículo á lista
                    self.__veiculos_no_parque.append(veiculo)
                    print(f"Registada a entrada de {veiculo.matricula}.-{self}")
                    return
                elif len(self.__veiculos_no_parque) == self.__capacidade:  # Se o parque está cheio
                    # Emite erro
                    raise ValueError("O parque está cheio.")

            elif veiculo not in veiculo_dict.values(): #O veículo não está no registo de veículos
                #Emite erro
                raise KeyError('Matrícula não encontrada no registo.')

            elif self.verificar_estadia(veiculo): #O veículo ja está registado no parque
                #Emite erro
                raise ValueError("O veículo já está no parque.")

            elif self.privacidade_parque(): #O parque é privado
                if veiculo in self.__veiculos_permitidos: #O veículo tem permissão para entrar
                    #Adiciona o veículo á lista
                    self.__veiculos_no_parque.append(veiculo)
                    print(f"Registada a entrada de {veiculo.matricula}.")
                    return

                else: #O veículo não tem permissão de entrada
                    #Emite erro
                    raise PermissionError("O veículo não tem permissão para entrar no parque.")

            elif veiculo.tipo == 'pesado': #O veículo pesado
                #Emite erro
                raise PermissionError("Não são permitidos veículos pesados.")

            elif len(self.__veiculos_no_parque) == self.__capacidade: #Se o parque está cheio
                #Emite erro
                raise ValueError("O parque está cheio.")


    def registar_saida(self, veiculo):
        #Função que regista a saida de um veículo do parque.

        if self.verificar_estadia(veiculo):#O veículo encontra-se no parque
            #Remove o veículo da lista
            self.__veiculos_no_parque.remove(veiculo)
            print(f"Registada a saida de {veiculo.matricula}.")
            return

        else:#O veículo não está no parque o
            #Emite erro
            raise ValueError("O veículo já não está no parque.")


    def lista_veiculos(self):
        #Função que imprime a informação sobre todos os veículos no parque

            if len(self.__veiculos_no_parque) > 0:#Há parques registados
                #Ciclo for que percorre todos os veículos na lista veículos_no_parque e os imprime
                for veiculo in self.__veiculos_no_parque:
                    print(veiculo)
            else: #A lista estive vazia
                raise ValueError ("Não há veículos no parque.")


    def lista_veiculos_permitidos(self):
        #Função que imprime as matrículas dos veículos permitidos num parque que seja privado

        if len(self.__veiculos_permitidos) > 0: #Há parque registados
            #Ciclo for que percorre todos os veículos na lista veículos_permitidos
            for veiculo in self.__veiculos_permitidos:
                print(veiculo.matricula)
        else: #A lista está vazia
            #Emite erro
            raise PermissionError('Não ha veículos com permissão para entrar no parque.')


    def ocupacao_parque(self):
        #Função que permite consultar a ocupação do parque

        #Retorna a quantidade de veículos no parque / a capacidade do parque
        return str(len(self.__veiculos_no_parque))+'/'+str(self.__capacidade)


    def __str__(self):
        #Função que permite imprimir a informação do parque
        return f"{self.__nome}, {self.__localizacao} - {self.__privacidade} - {len(self.veiculos_no_parque)}/{self.__capacidade}"

