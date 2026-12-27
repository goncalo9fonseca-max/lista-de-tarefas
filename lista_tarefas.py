import json
import os

FICHEIRO = "tarefas.json"

def carregar_tarefas():
    if os.path.exists(FICHEIRO):
        with open(FICHEIRO, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def guardar_tarefas(tarefas):
    with open(FICHEIRO, "w", encoding="utf-8") as f:
        json.dump(tarefas, f, ensure_ascii=False, indent=2)

tarefas = carregar_tarefas()

while True:
    print("\n1 - Ver tarefas")
    print("2 - Adicionar tarefa")
    print("3 - Marcar tarefa como feita")
    print("4 - Apagar tarefa")
    print("5 - Sair")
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
        guardar_tarefas(tarefas)
        print("Tarefa adicionada.")

    elif opcao == "3":
        numero = int(input("Número da tarefa: "))
        if 1 <= numero <= len(tarefas):
            tarefas[numero - 1]["feita"] = True
            guardar_tarefas(tarefas)
            print("Tarefa marcada como feita.")
        else:
            print("Número inválido.")

    elif opcao == "4":
        numero = int(input("Número da tarefa a apagar: "))
        if 1 <= numero <= len(tarefas):
            apagada = tarefas.pop(numero - 1)
            guardar_tarefas(tarefas)
            print(f"Tarefa apagada: {apagada['texto']}")
        else:
            print("Número inválido.")

    elif opcao == "5":
        print("Até já!")
        break

    else:
        print("Opção inválida.")
