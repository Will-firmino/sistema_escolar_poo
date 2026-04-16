from pessoa import Pessoa
# Aluno - Subclass
#     - Atributo: `matricula`- Método sobrescrito: mostrar_detalhes() → mostra também a matrícula.
class Aluno(Pessoa):
    def __init__(self, nome, idade, cpf, endereco, telefone, matricula):
        super().__init__(nome, idade, cpf, endereco, telefone)
        self.matricula = matricula
    
    # Sobreescrita de Método
    def mostrar_detalhes(self):
        detalhes_pessoa = super().mostrar_detalhes()
        return f''' {detalhes_pessoa}
        matricula: {self.matricula}
        '''
