import pytest
from lista_tarefas import adicionar_tarefa, marcar_feita, apagar_tarefa

def test_adicionar_tarefa():
    tarefas = []
    adicionar_tarefa(tarefas, "Estudar Python", "alta")
    assert tarefas == [{"texto": "Estudar Python", "feita": False, "prioridade": "alta"}]

def test_ordenacao_por_prioridade():
    tarefas = []
    adicionar_tarefa(tarefas, "Baixa", "baixa")
    adicionar_tarefa(tarefas, "Alta", "alta")
    adicionar_tarefa(tarefas, "Média", "média")
    assert [t["texto"] for t in tarefas] == ["Alta", "Média", "Baixa"]

def test_prioridade_invalida():
    with pytest.raises(ValueError):
        adicionar_tarefa([], "Teste", "urgente")

def test_marcar_feita():
    tarefas = []
    adicionar_tarefa(tarefas, "Comprar pão")
    marcar_feita(tarefas, 1)
    assert tarefas[0]["feita"] is True

def test_marcar_feita_numero_invalido():
    with pytest.raises(IndexError):
        marcar_feita([], 1)

def test_apagar_tarefa():
    tarefas = []
    adicionar_tarefa(tarefas, "A apagar")
    adicionar_tarefa(tarefas, "A ficar")
    apagada = apagar_tarefa(tarefas, 1)
    assert apagada["texto"] == "A apagar"
    assert len(tarefas) == 1
    assert tarefas[0]["texto"] == "A ficar"

def test_apagar_numero_invalido():
    with pytest.raises(IndexError):
        apagar_tarefa([], 1)
