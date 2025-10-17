class ToDoList:
    def __init__(self):
        self.tarefas = {}
        self.next_id = 1

    def adicionar_tarefa(self, nome, descricao):
        if not nome:
            raise ValueError("O nome da tarefa não pode ser vazio.")
        
        tarefa_id = self.next_id
        self.tarefas[tarefa_id] = {
            "nome": nome,
            "descricao": descricao,
            "status": "em andamento"
        }
        self.next_id += 1
        return tarefa_id

    def obter_tarefa(self, tarefa_id):
        if tarefa_id not in self.tarefas:
            raise KeyError(f"Tarefa com ID {tarefa_id} não encontrada.")
        return self.tarefas[tarefa_id]

    def marcar_como_concluida(self, tarefa_id):
        tarefa = self.obter_tarefa(tarefa_id)
        if tarefa["status"] == "concluída":
            raise ValueError("A tarefa já está concluída.")
        tarefa["status"] = "concluída"

    def marcar_como_em_andamento(self, tarefa_id):
        tarefa = self.obter_tarefa(tarefa_id)
        if tarefa["status"] == "em andamento":
            raise ValueError("A tarefa já está em andamento.")
        tarefa["status"] = "em andamento"

    def editar_tarefa(self, tarefa_id, novo_nome, nova_descricao):
        tarefa = self.obter_tarefa(tarefa_id)
        tarefa["nome"] = novo_nome
        tarefa["descricao"] = nova_descricao

    def excluir_tarefa(self, tarefa_id):
        if tarefa_id not in self.tarefas:
            raise KeyError(f"Tarefa com ID {tarefa_id} não encontrada.")
        del self.tarefas[tarefa_id]

