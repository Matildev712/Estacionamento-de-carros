from rich.console import Console #Biblioteca usada para colocar cores no menú
from rich.text import Text #Biblioteca usada para colocar cores no menú

console = Console()

def menu_gestao_de_parque(parque,veiculo_dict,lista_de_parques):
    #Função que cria um menú interativo que permite ao utilizador fazer as operações que envolvem um parque

    #Menú interativo é diferente se o parque for publico ou privado
    if parque.privacidade_parque(): #O parque é privado
        #Menú se o parque for privado
        titulo=Text(f"[bold magenta] Menú de Gestão do {parque.nome} [/bold magenta]",style="bold magenta", justify="right")
        menu = f"""
                    {titulo}
                    [bold green]1.[/bold green]Registar entrada
                    [bold green]2.[/bold green]Registar saída
                    [bold green]3.[/bold green]Listar veículos
                    [bold green]4.[/bold green]Exportar estado
                    [bold green]5.[/bold green]Listar permissões
                    [bold green]6.[/bold green]Permitir acesso
                    [bold green]7.[/bold green]Revogar acesso
                    [bold red]0.[/bold red] Voltar"""
        console.print(menu)

        opcao = 1
        #Ciclo while que permite ao utilizador navegar no menú até querer sair colocando a opção 0
        while opcao != 0:

            try:
                #Utilizador insere a opção pretendida
                opcao = int(console.input('[bold blue] Selecione a opção pretendida: [/bold blue] '))
            except ValueError:
                #Erro se não é inserido um inteiro
                print("Erro: Insira um número válido.")
                continue
            try:
                if opcao == 1:  #Registar entrada
                    #Utilizador insere a matrícula do veículo que quer registar
                    matricula = input(' Matrícula:')
                    try:
                        if matricula in veiculo_dict:  #Matrícula está no dicionário
                            #Usa a matrícula como chave para obter o objeto veículo
                            veiculo = veiculo_dict[matricula]
                            #Itera sobre a lista de parques
                            for parque in lista_de_parques:
                                if veiculo in parque.veiculos_no_parque: #Veículo já estacionado
                                    #Emite erro
                                    raise ValueError('Este veículo está estacionado.')
                            print(parque)
                            #Chama método da classe parque para registar a entrada do veículo
                            parque.registar_entrada(veiculo, veiculo_dict)
                        else:  #Matrícula não está no dicionário
                            #Emite erro
                            raise KeyError('Matrícula não encontrada no registo.')
                    except Exception as e:
                        print(f'Erro: {e}')

                elif opcao == 2:  #Registar saida
                    try:
                        if len(parque.veiculos_no_parque)==0: #Não há veículos no parque
                            #Emite erro
                            raise ValueError('Não há veículos registados no parque.')
                        #Utilizador insere a matrícula do veículo que quer que saia do parque
                        matricula = input('Matrícula:')
                        if matricula in veiculo_dict:  # Matrícula está no dicionário
                            #Usa a matrícula como chave para obter o objeto veículo
                            veiculo = veiculo_dict[matricula]
                            #Chama método da classe parque para registar a saída do veículo
                            parque.registar_saida(veiculo)
                        else:  #Matrícula não está no dicionário
                            #Emite erro
                            raise KeyError('Matrícula não encontrada no registo.')
                    except Exception as e:
                        print(f'Erro: {e}')


                elif opcao == 3:  #Listar veículos
                    try:
                        #Chama método da classe parque para listar veículos
                        parque.lista_veiculos()
                    except Exception as e:
                        print(f'Erro: {e}')

                elif opcao == 4:  #Exportar estado
                    #Utilizador insere o nome do ficheiro no qual quer escrever a informação
                    nome_file = str(input('Ficheiro:'))
                    #Abre o ficheiro em modo escrever no fim (append)
                    file = open(nome_file, 'a')
                    #Escreve as informações sobre o parque
                    file.write(str(parque) + '\n\n')
                    #Itera sobre todos os veículos que estão na lista veículos_no_parque
                    for veiculo in parque.veiculos_no_parque:
                        #Escreve a informação do veículo no ficheiro
                        file.write(str(veiculo) + '\n')
                    #Fecha o ficheiro para assegurar o bom funcionamento do código
                    file.close()
                    print(f'O estado do seu parque foi exportado para {nome_file}.')


                ##Opções só disponíveis para parques privados##
                elif opcao == 5:  #Listar permissões
                    try:
                        #Chama método da classe parque para listar permissões
                        parque.lista_veiculos_permitidos()
                    except Exception as e:
                        print(f'Erro: {e}')

                elif opcao == 6:  #Permitir acesso
                    try:
                        #Utilizador insere a matrícula do veículo a que quer permitir acesso
                        matricula = input('Matrícula:')
                        if matricula in veiculo_dict:  #Matrícula está no dicionário
                            #Usa a matrícula como chave para obter o objeto veículo
                            veiculo = veiculo_dict[matricula]
                            #Chama função para permitir acesso ao parque
                            parque.permitir_acesso(veiculo)
                        else:  #Matrícula não está no dicionário
                            #Emite erro
                            raise KeyError('Matrícula não encontrada no registo.')
                    except Exception as e:
                        print(f'Erro: {e}')

                elif opcao == 7:  #Revogar acesso
                    try:
                        #Utilizador insere a matrícula do veículo a que quer revogar acesso
                        matricula = input('Matrícula:')
                        if matricula in veiculo_dict:  # Matrícula está no dicionário
                            #Usa a matrícula como chave para obter o objeto veículo
                            veiculo = veiculo_dict[matricula]
                            if veiculo in parque.veiculos_permitidos:  #Veículo tem acesso ao parque
                                #Chama método da classe parque para revogar acesso ao parque
                                parque.revogar_acesso(veiculo)
                            else:  #Matrícula não tem permissão
                                #Emite erro
                                raise PermissionError('Veículo já não tem permissão para entrar no parque.')
                        else: #O veículo não está no dicionário
                            raise KeyError('Matrícula não encontrada no registo.')
                    except Exception as e:
                        print(f'Erro: {e}')

                elif opcao == 0:  #Sair do menú
                    console.print(f'A sair do {titulo}...')
                    break

                else:  #Opção inválida
                    #Emite erro
                    raise ValueError("Opção inválida. Escolha uma opção entre 0 e 7.")

            except ValueError as e:
                print(f'Erro: {e}')

    else: #Parque é público
        #Menú se o parque for público
        titulo = Text(f"[bold magenta] Menú de Gestão do {parque.nome} [/bold magenta]", style="bold magenta",
                      justify="right")
        menu = f"""
        {titulo}
            [bold green]1.[/bold green]Registar entrada
            [bold green]2.[/bold green]Registar saída
            [bold green]3.[/bold green]Listar veículos
            [bold green]4.[/bold green]Exportar estado
            [bold red]0.[/bold red] Voltar"""
        console.print(menu)

        opcao = 1
        #Ciclo while que permite ao utilizador navegar no menú até querer sair colocando a opção 0
        while opcao != 0:

            try:
                #Utilizador insere a opção pretendida
                opcao = int(console.input('[bold blue] Selecione a opção pretendida: [/bold blue] '))
            except ValueError:
                #Erro se não é inserido um inteiro
                print("Erro: Insira um número válido.")
                continue
            try:
                if opcao == 1:  #Registar entrada
                    #Utilizador insere a matrícula do veículo que quer registar
                    matricula = input(' Matrícula:')
                    try:
                        if matricula in veiculo_dict:  #Matrícula está no dicionário
                            #Usa a matrícula como chave para obter o objeto veículo
                            veiculo = veiculo_dict[matricula]
                            # Itera sobre a lista de parques
                            for parque in lista_de_parques:
                                if veiculo in parque.veiculos_no_parque:  #Veículo já estacionado
                                    #Emite erro
                                    raise ValueError('Este veículo já está estacionado noutro parque.')
                            #Chama método da classe parque para registar a entrada do veículo
                            parque.registar_entrada(veiculo, veiculo_dict)
                        else:  #Matrícula não está no dicionário
                            # Emite erro
                            raise KeyError('Matrícula não encontrada no registo.')
                    except Exception as e:
                        print(f'Erro: {e}')

                elif opcao == 2:  # Registar saida
                    try:
                        if len(parque.veiculos_no_parque) == 0:  #Não há veículos no parque
                            #Emite erro
                            raise ValueError('Não há veículos registados no parque.')
                        #Utilizador insere a matrícula do veículo que quer que saia do parque
                        matricula = input('Matrícula:')
                        if matricula in veiculo_dict:  # Matrícula está no dicionário
                            #Usa a matrícula como chave para obter o objeto veículo
                            veiculo = veiculo_dict[matricula]
                            #Chama método da classe parque para registar a saída do veículo
                            parque.registar_saida(veiculo)
                        else:  #Matrícula não está no dicionário
                            #Emite erro
                            raise KeyError('Matrícula não encontrada no registo.')
                    except Exception as e:
                        print(f'Erro: {e}')


                elif opcao == 3:  #Listar veículos
                    try:
                        #Chama método da classe parque para listar veículos
                        parque.lista_veiculos()
                    except Exception as e:
                        print(f'Erro: {e}')

                elif opcao == 4:  #Exportar estado
                    #Utilizador insere o nome do ficheiro no qual quer escrever a informação
                    nome_file = str(input('Ficheiro:'))
                    #Abre o ficheiro em modo escrever no fim (append)
                    file = open(nome_file, 'a')
                    #Escreve as informações sobre o parque
                    file.write(str(parque) + '\n\n')
                    #Itera sobre todos os veículos que estão na lista veículos_no_parque
                    for veiculo in parque.veiculos_no_parque:
                        #Escreve a informação do veículo no ficheiro
                        file.write(str(veiculo) + '\n')
                    #Fecha o ficheiro para assegurar o bom funcionamento do código
                    file.close()
                    print(f'O estado do seu parque foi exportado para {nome_file}.')
                    break
                elif opcao==0: #Sair do menú
                    console.print(f'A sair do {titulo}...')
                    break

                else:#Opção inválida
                    #Emite erro
                    raise ValueError("Opção inválida. Escolha uma opção entre 0 e 4.")

            except Exception as e:
                print(f'Erro: {e}')




        
        

