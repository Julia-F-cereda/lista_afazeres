
while True:
    print("|_____lista de afazeres_____|")
    print("|1-inserir tarefas          |")
    print("|2-listar tarefas           |")
    print("|3-marcar com concluido     |")
    print("|4-remover tarefa           |")
    print("|0-sair                     |")

    escolha = int(input("Qual opção voce gostaria?:"))

    #opção 1
    if escolha == 1:

        quantidade_tarefas = int(input("Quantas tarefas voce tem?:"))
        qnt_afazeres = 1
        tarefas = 1
        lista_anotado = [] #lista
        while qnt_afazeres <= quantidade_tarefas:
            tarefas = input(f"escreva a tarefa numero {qnt_afazeres}:")
            qnt_afazeres = qnt_afazeres + 1
            lista_anotado.append(tarefas)
            




    elif escolha == 2:
        for percorrer in lista_anotado:
            print(percorrer)
      
        
          

    elif escolha == 3:
        concluida = input("qual tarefa voce concluiu?")
        lista_anotado[concluida] = lista_anotado[concluida] + "x"
        for percorrer in lista_anotado:
            print(percorrer)


       
        
        

    elif escolha == 4:
        remover = int(input("qual item voce quer remover?:"))
        lista_anotado.remove(remover)
        for percorrer in lista_anotado:
            print(percorrer)
  

    elif escolha == 0:
        print("voce saiu do jogo")

    

                    
