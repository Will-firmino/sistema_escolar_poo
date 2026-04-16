from professor import Professor
from aluno import Aluno
from funcionario import Funcionario

def main():
    aluno1 = Aluno("João Silva", 20, "123.456.789-10", "Rua A, 123", "91234-5678", "2023001")
    professor1 = Professor("Maria Oliveira", 35, "987.654.321-00", "Rua B, 456", "99876-5698", "Matemática")
    funcionario1 = Funcionario("Carlos Souza", 40, "111.222.333-44", "Rua C, 789", "98654-4565", "Secretário")
    
    print('      Detalhes do Aluno: ')
    print(aluno1.mostrar_detalhes())
    print('\n -------------------------')
    print('      Detalhes do Professor: ')
    print(professor1.mostrar_detalhes())
    print('\n -------------------------')
    print('      Detalhes do Funcionário: ')
    print(funcionario1.mostrar_detalhes())
    print('\n -------------------------')

if __name__ == "__main__":
    main()