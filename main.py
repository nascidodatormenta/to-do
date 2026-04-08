import funçoes
while True:
    print("---MENU---")
    print("1 - cadastrar Tarefa")
    print("2 - Listar Tarefas")
    print("3 - Concluir Tarefa")
    print("4 - Remover Tarefa")
    print("5 - Sair")

    menu = int(input("informe o comando:"))

    if menu == 1:

        nome = input("nome da tarefa: ")
        status = input("status da tarefa: ")

        add_tarefa = funçoes.nova_tarefa(nome,status)
    if menu == 2:
        tarefas = funçoes.listar_tarefa()
        print(tarefas)
    
    if menu == 3:
        mudar_tarefa = funçoes.mudar_tarefa()
    
    if menu == 4:
        remover_tarefa=funçoes.remover_tarefa()

    if menu == 5:
        break
        
        