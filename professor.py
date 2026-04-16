from pessoa import Pessoa
# Professor - Subclass
#     - Atributo: `disciplina`- Método sobrescrito: `mostrar_detalhes()` → mostra também a disciplina.
class Professor(Pessoa):
    def __init__(self, nome, idade, cpf, endereco, telefone, disciplina):
        super().__init__(nome, idade, cpf, endereco, telefone)
        self.disciplina = disciplina
    
    # Sobreescrita de Método
    def mostrar_detalhes(self):
        detalhes_pessoa = super().mostrar_detalhes()
        return f''' {detalhes_pessoa}
        Disciplina: {self.disciplina}
        '''
