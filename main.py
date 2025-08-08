opcoes = [1,2,3,4,99]
escolha = 99
f = open("afazeres.txt", "x")
def salvar(lista_anotado):
    with open ("afazeres.txt", "a") as f:
        for tarefa in lista_anotado:
            f.write(tarefa + "\n") #\n é enter



while escolha in opcoes:
    print("|_____lista de afazeres_____|")
    print("|1-inserir tarefas          |")
    print("|2-listar tarefas           |")
    print("|3-marcar com concluido     |")
    print("|4-remover tarefa           |")
    print("|0-sair                     |")

            
        
        
    escolha = int(input("Qual opção voce gostaria?:"))

        #opção 1



    if escolha == 0:
        salvar(lista_anotado)
        break

    
    if escolha == 1:

        quantidade_tarefas = int(input("Quantas tarefas voce tem?:"))
        qnt_afazeres = 1
        tarefas = 0
        lista_anotado = [] #lista
        while qnt_afazeres <= quantidade_tarefas:
            tarefas = input(f"escreva a tarefa numero {qnt_afazeres}:")
            qnt_afazeres = qnt_afazeres + 1
            lista_anotado.append(tarefas)
                




    elif escolha == 2:
        for percorrer in lista_anotado:
            print(percorrer)
        
            
            

    elif escolha == 3:
        concluido = int(input("qual tarefa esta concluida?"))
        lista_anotado[concluido] = "[x]" + lista_anotado[concluido]
        print(lista_anotado)


        
            
            

    elif escolha == 4:
        remover = int(input("qual tarefa vce deseja remover?"))
        lista_anotado.pop(remover)
        print(lista_anotado)

        

    
        print("voce saiu do jogo")

    #with open ("afazeres.txt", "a") as f:
               # f.write(f"{lista_anotado}")
                #f.close()