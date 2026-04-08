tarefas =[]
def nova_tarefa(nome,status):
    tarefas.append({"tarefa":nome , "status":status})
    return tarefas

def listar_tarefa ():
    i = 0
    for i in range (len(tarefas)):
        print(i +1 , "-",tarefas[i]["tarefa"],tarefas[i]["status"])
        i += 1

def mudar_tarefa():
    i=0
    for f in tarefas:
        print(i +1 ,"-",tarefas[i]["tarefa"],tarefas[i]["status"]) 
        i +=1
        

    tarefas[int(input("informe o numero da tarefa poara encarrar:"))]["status"] = "concluido"

def remover_tarefa():
    i=0
    for f in tarefas:
        print(i +1 ,"-",tarefas[i]["tarefa"],tarefas[i]["status"]) 
        i +=1
    
    tarefas.pop(int(input("informe o numero da tarefa a ser removida:")))