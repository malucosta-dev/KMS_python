from Pessoa import Pessoa
from Reuniao import Reuniao
from Ata import Ata

class Menu():
  def __init__(self, menu): #Assim posso utilizar os metodos de outras classes por composicao
    self.menu= menu
    self.pessoa=Pessoa()
    self.reuniao=Reuniao()
    self.ata=Ata()

  def menu(self, opcao: int):

    opcao= "" 
    
    print("======SISTEMA DE GESTAO DE CONHECIMENTO======")
  
    while opcao!=4:
      opcao=int(input("1.Cadastro\n2.Reuniao\n3.Ata\n4.Sair"))
      if opcao == 1:
        return True
      elif opcao == 2:
        return True
      elif opcao == 3:
        return True
      else:
        print("Opção inválida!")
        return False
    




#("O que deseja fazer?\n1.Cadastrar participante:\n2.Registrar reuniao:\n3.Registrar ata:\n4.Buscar ata:\n5.Sair:\n6.Sair:"))
