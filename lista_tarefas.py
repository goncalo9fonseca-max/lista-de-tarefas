import json
import os

FICHEIRO = "tarefas.json"

def carregar_tarefas(ficheiro=FICHEIRO):
    if os.path.exists(ficheiro):
        with open(ficheiro, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def guardar_tarefas(tarefas, ficheiro=FICHEIRO):
    with open(ficheiro, "w", encoding="utf-8") as f:
        json.dump(tarefas, f, ensure_ascii=False, indent=2)

def adicionar_tarefa(tarefas, texto):
    tarefas.append({"texto": texto, "feita": False})

def marcar_feita(tarefas, numero):
    if not 1 <= numero <= len(tarefas):
        raise IndexError("Número inválido.")
    tarefas[numero - 1]["feita"] = True

def apagar_tarefa(tarefas, numero):
    if not 1 <= numero <= len(tarefas):
        raise IndexError("Número inválido.")
    return tarefas.pop(numero - 1)

def ler_numero(pergunta):
    while True:
        try:
            return int(input(pergunta))
        except ValueError:
            print("Erro: escreve um número inteiro, por exemplo 1 ou 2.")

def mostrar_tarefas(tarefas):
    if not tarefas:
        print("Não há tarefas.")
    for i, tarefa in enumerate(tarefas, start=1):
        estado = "✓" if tarefa["feita"] else " "
        print(f"{i}. [{estado}] {tarefa['texto']}")

def main():
    tarefas = carregar_tarefas()
    while True:
        print("\n1 - Ver tarefas")
        print("2 - Adicionar tarefa")
        print("3 - Marcar tarefa como feita")
        print("4 - Apagar tarefa")
        print("5 - Sair")
        opcao = input("Escolhe uma opção: ")

        if opcao == "1":
            mostrar_tarefas(tarefas)
        elif opcao == "2":
            texto = input("Nova tarefa: ")
            adicionar_tarefa(tarefas, texto)
            guardar_tarefas(tarefas)
            print("Tarefa adicionada.")
        elif opcao == "3":
            numero = ler_numero("Número da tarefa: ")
            try:
                marcar_feita(tarefas, numero)
            except IndexError as erro:
                print(f"Erro: {erro}")
            else:
                guardar_tarefas(tarefas)
                print("Tarefa marcada como feita.")
        elif opcao == "4":
            numero = ler_numero("Número da tarefa a apagar: ")
            try:
                apagada = apagar_tarefa(tarefas, numero)
            except IndexError as erro:
                print(f"Erro: {erro}")
            else:
                guardar_tarefas(tarefas)
                print(f"Tarefa apagada: {apagada['texto']}")
        elif opcao == "5":
            print("Até já!")
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()
