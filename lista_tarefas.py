tarefas = []

while True:
    print("\n1 - Ver tarefas")
    print("2 - Adicionar tarefa")
    print("3 - Marcar tarefa como feita")
    print("4 - Sair")
    opcao = input("Escolhe uma opção: ")

    if opcao == "1":
        if not tarefas:
            print("Não há tarefas.")
        for i, tarefa in enumerate(tarefas, start=1):
            estado = "✓" if tarefa["feita"] else " "
            print(f"{i}. [{estado}] {tarefa['texto']}")

    elif opcao == "2":
        texto = input("Nova tarefa: ")
        tarefas.append({"texto": texto, "feita": False})
        print("Tarefa adicionada.")

    elif opcao == "3":
        numero = int(input("Número da tarefa: "))
        if 1 <= numero <= len(tarefas):
            tarefas[numero - 1]["feita"] = True
            print("Tarefa marcada como feita.")
        else:
            print("Número inválido.")

    elif opcao == "4":
        print("Até já!")
        break

    else:
        print("Opção inválida.")
