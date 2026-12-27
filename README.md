# Lista de tarefas

Programa de linha de comandos em Python para gerir uma lista de tarefas com prioridades.

## Como usar

1. Corre o programa:
   `python lista_tarefas.py`
2. Escolhe uma opção do menu:
   - **1** para ver as tarefas
   - **2** para adicionar uma tarefa (com prioridade alta, média ou baixa)
   - **3** para marcar uma tarefa como feita
   - **4** para apagar uma tarefa
   - **5** para sair

As tarefas são sempre mostradas por ordem de prioridade: alta, média e baixa. As tarefas guardadas sem prioridade passam a ser média.

## Testes

Para correr os testes:

1. Instala o pytest:
   `sudo pacman -S python-pytest`
2. Corre:
   `pytest`

Se todos passarem, aparece `7 passed`.

## O que aprendi
- Guardar e carregar dados em JSON
- Ordenar listas de dicionários com `sort` e `lambda`
- Validar opções com dicionários
- Escrever testes automáticos com `pytest`
