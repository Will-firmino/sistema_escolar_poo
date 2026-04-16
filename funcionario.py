from pessoa import Pessoa
# Funcionario - Subclass
#     - Atributo: `cargo`- Método sobrescrito: mostrar_detalhes() → mostra também o cargo.
class Funcionario(Pessoa):
    def __init__(self, nome, idade, cpf, endereco, telefone, cargo):
        super().__init__(nome, idade, cpf, endereco, telefone)
        self.cargo = cargo
    
    # Sobreescrita de Método
    def mostrar_detalhes(self):
        detalhes_pessoa = super().mostrar_detalhes()
        return f''' {detalhes_pessoa}
        cargo: {self.cargo}
        '''
