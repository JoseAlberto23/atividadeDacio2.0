import unittest
from todo_list import ToDoList

class TestToDoList(unittest.TestCase):

    def setUp(self):
        """Configuração inicial para cada teste."""
        self.todo_list = ToDoList()

    # REQ-01: Adicionar tarefas
    def test_01_adicionar_tarefa_com_sucesso(self):
        """TEST-01: Verificar se uma nova tarefa é criada corretamente quando fornecidos nome e descrição válidos."""
        tarefa_id = self.todo_list.adicionar_tarefa("Comprar Leite", "Ir ao supermercado e comprar leite integral.")
        self.assertIsNotNone(tarefa_id)
        tarefa = self.todo_list.obter_tarefa(tarefa_id)
        self.assertEqual(tarefa["nome"], "Comprar Leite")
        self.assertEqual(tarefa["descricao"], "Ir ao supermercado e comprar leite integral.")
        self.assertEqual(tarefa["status"], "em andamento")

    def test_02_adicionar_tarefa_sem_nome(self):
        """TEST-02: Verificar se o sistema rejeita a criação de tarefa sem nome (ou com nome vazio)."""
        with self.assertRaisesRegex(ValueError, "O nome da tarefa não pode ser vazio."):
            self.todo_list.adicionar_tarefa("", "Descrição válida.")

    # REQ-02: Marcar como concluída
    def test_03_marcar_tarefa_como_concluida(self):
        """TEST-03: Verificar se, ao marcar uma tarefa como concluída, seu status é atualizado corretamente."""
        tarefa_id = self.todo_list.adicionar_tarefa("Estudar TDD", "Revisar o ciclo Red-Green-Refactor.")
        self.todo_list.marcar_como_concluida(tarefa_id)
        tarefa = self.todo_list.obter_tarefa(tarefa_id)
        self.assertEqual(tarefa["status"], "concluída")

    def test_04_marcar_tarefa_ja_concluida(self):
        """TEST-04: Verificar se tarefas já concluídas não podem ser marcadas novamente."""
        tarefa_id = self.todo_list.adicionar_tarefa("Tarefa Única", "Descrição.")
        self.todo_list.marcar_como_concluida(tarefa_id)
        
        # Tentativa de marcar novamente deve levantar um erro ou aviso
        with self.assertRaisesRegex(ValueError, "A tarefa já está concluída."):
            self.todo_list.marcar_como_concluida(tarefa_id)

    # REQ-03: Marcar como em andamento
    def test_05_marcar_tarefa_como_em_andamento(self):
        """TEST-05: Verificar se uma tarefa pode ser marcada como “em andamento”."""
        tarefa_id = self.todo_list.adicionar_tarefa("Tarefa A", "Descrição A.")
        self.todo_list.marcar_como_concluida(tarefa_id) # Primeiro conclui para depois voltar
        self.todo_list.marcar_como_em_andamento(tarefa_id)
        tarefa = self.todo_list.obter_tarefa(tarefa_id)
        self.assertEqual(tarefa["status"], "em andamento")

    def test_06_marcar_concluida_como_em_andamento_nao_permitido(self):
        """TEST-06: Verificar se não é possível marcar como “em andamento” uma tarefa já concluída (Reinterpretação do requisito: A tarefa já está em andamento por padrão, o teste deve garantir que o status é alterado corretamente). O teste 05 já cobre o caso de mudança de status. Vamos focar no caso de tentar marcar como 'em andamento' uma tarefa que já está 'em andamento'."""
        tarefa_id = self.todo_list.adicionar_tarefa("Tarefa B", "Descrição B.")
        
        # Tentativa de marcar como "em andamento" uma tarefa que já está "em andamento"
        with self.assertRaisesRegex(ValueError, "A tarefa já está em andamento."):
            self.todo_list.marcar_como_em_andamento(tarefa_id)

    # REQ-04: Editar tarefa
    def test_07_editar_tarefa_existente(self):
        """TEST-07: Verificar se é possível atualizar o nome e a descrição de uma tarefa existente."""
        tarefa_id = self.todo_list.adicionar_tarefa("Nome Antigo", "Descrição Antiga")
        self.todo_list.editar_tarefa(tarefa_id, "Nome Novo", "Descrição Nova")
        tarefa = self.todo_list.obter_tarefa(tarefa_id)
        self.assertEqual(tarefa["nome"], "Nome Novo")
        self.assertEqual(tarefa["descricao"], "Descrição Nova")

    def test_08_editar_tarefa_inexistente(self):
        """TEST-08: Verificar se o sistema impede edição de uma tarefa inexistente."""
        with self.assertRaisesRegex(KeyError, "Tarefa com ID 999 não encontrada."):
            self.todo_list.editar_tarefa(999, "Nome", "Desc")

    # REQ-05: Excluir tarefa
    def test_09_excluir_tarefa_com_sucesso(self):
        """TEST-09: Verificar se uma tarefa pode ser removida da lista com sucesso."""
        tarefa_id = self.todo_list.adicionar_tarefa("Para Excluir", "Esta será removida.")
        self.todo_list.excluir_tarefa(tarefa_id)
        
        # Tentar obter a tarefa deve levantar um erro
        with self.assertRaises(KeyError):
            self.todo_list.obter_tarefa(tarefa_id)

    def test_10_excluir_tarefa_inexistente(self):
        """TEST-10: Verificar se o sistema trata corretamente a tentativa de excluir uma tarefa inexistente."""
        with self.assertRaisesRegex(KeyError, "Tarefa com ID 999 não encontrada."):
            self.todo_list.excluir_tarefa(999)
            
    # Teste auxiliar para obter tarefa (necessário para os testes de status)
    def test_aux_obter_tarefa_inexistente(self):
        """Verifica se a função obter_tarefa levanta erro para ID inexistente."""
        with self.assertRaisesRegex(KeyError, "Tarefa com ID 999 não encontrada."):
            self.todo_list.obter_tarefa(999)

if __name__ == '__main__':
    unittest.main()

