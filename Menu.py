from Pessoa import Funcionario
from Pessoa import ParticipanteExterno
from Reuniao import Reuniao
from Ata import Ata

class Menu():
  def __init__(self): #Assim posso utilizar os metodos de outras classes por composicao
    self.funcionario=Funcionario()
    self.externo=ParticipanteExterno()
    self.reuniao=Reuniao()
    self.ata=Ata()

  def menu(self):#Menu principal

    print("======SISTEMA DE GESTAO DE CONHECIMENTO======")
    opcao=""
    while opcao!=4:
      opcao=int(input("Qual área deseja acessar?\n1.Cadastro\n2.Reuniao\n3.Ata\n4.Sair"))
    
      if opcao == 1:
        self.menu_cadastro()
      elif opcao == 2:
        self.menu_reuniao()
      elif opcao == 3:
        self.menu_ata()
      elif opcao !=4:
        print("Opção inválida!")
    
  def menu_cadastro(self):#Menu de cadastro chamado no menu principal

    opcao=""
    while opcao!=3:
      opcao=int(input("O que deseja fazer?\n1.Cadastrar funcionario interno\n2.Cadastrar visitante\n3.Voltar"))
      if opcao == 1:
        self.funcionario.cadastrar()
      elif opcao == 2:
        self.externo.cadastrar()
      elif opcao !=3:
        print("Opção inválida!")

"""
  def menu_reuniao(self):#Menu de reuniao chamado no menu principal

    opcao=""
    while opcao!=3:
      opcao=int(input("O que deseja fazer?\n1.Cadastrar funcionario interno\n2.Cadastrar visitante\n3.Voltar"))
      if opcao == 1:
        self.funcionario.cadastrar()
      elif opcao == 2:
        self.externo.cadastrar()
      elif opcao !=3:
        print("Opção inválida!")
"""