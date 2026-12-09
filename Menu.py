from Pessoa import Funcionario, ParticipanteExterno
from Reuniao import Reuniao
from Ata import Ata
from Dados import reunioes, atas


class Menu():
  def acesso(self, texto, acoes, saida):
    opcao=""
    while opcao != saida:
      opcao=input(texto).strip()
      if opcao in acoes:
        acoes[opcao]()
      elif opcao != saida:
        print("Opcao invalida!")

##Acrescenta algumas funções para exibir no menu

#=======================CADASTRO====================

  def cadastrar_funcionario(self):
    Funcionario(input("NOme: "), input("Email: ").strip(), input("Matricula: ").strip(), input("Setor: ")).cadastrar()

  def cadastrar_visitante(self):
    ParticipanteExterno(input("Nome: "), input("Email: ").strip(), input("Instituicao: ").strip(), input("Telefone: ").strip()).cadastrar()

#======================REUNIAO======================

  def registrar_reuniao(self):
    reuniao = Reuniao(input("Titulo da reuniao: "))
    participantes = input("Quantidade de participantes: ").strip()
    for _ in range(int(participantes) if participantes.isdigit() else 0):
      reuniao.atualizarParticipantes("adicionar", [(input("email:").strip(),input("Papel(emnissor/revisor/padrao): ").strip().lower())])
    reuniao.atualizarData(input("Data(DD/MM/AAAA): ").strip())
    reuniao.atualizarHora(input("Inicio (HH:MM): ").strip(), input("FIm (HH:MM): ").strip())
    if reuniao.emitir():
      reuniao.exibir()

#=======================ATA==========================

  def registrar_ata(self):
    dados= reunioes.get(input("Codigo da reuniao: ").strip())
    if dados is None:
      print("Reuniao nao encontrada")
      return
    ata = Ata(dados["objeto"], input("Pauta: "), input("Descricao:"), input("Visibilidade(publica/privada): ").strip().lower())
    ata.atualizarPalavraChave([t.strip() for t in input("Palavras-chave (separadas por virgula): ").split(",")])
    ata.emitir()

  def revisar_ata(self):
    dados=atas.get(input("Codigo da ata: ").strip())
    if dados is None:
      print("Ata nao encontrada")
      return
    usuario=input("Seu email: ").strip()
    if input("Enviar sugestao? (s = sugestao/ n = aprovar): ").strip().lower()=="s":
      dados["objeto"].emitirSugestao(usuario, input("Sugestao: "))
    else: 
      dados["objeto"].aprovarAta(usuario)

  def buscar_ata(self):
    termo=input("Buscar por nome, status ou palavra-chave: ").strip().lower()
    usuario = input("Seu email: ").strip()
    for dados in atas.values():
      ata=dados["objeto"]
      if termo in ata.titulo.lower() or termo in ata.status.lower() or any (termo in p.termo.lower() for p in ata.palavraChave):
        ata.exibir(usuario)

#=======================MENUS======================

  def menu(self):#Menu principal

    print("======SISTEMA DE GESTAO DE CONHECIMENTO======")
    self.acesso("\nO que deseja acessar?\n1.Cadastro\n2.Reunioes\n3.Ata\n4.Sair\n", {"1": self.menu_cadastro, "2": self.menu_reuniao, "3": self.menu_ata}, "4")
  
  def menu_cadastro(self):#Menu cadastro chamado no principal
    self.acesso("(*CADASTRO*) O que deseja fazer?\n1.Cadastrar funcionario\n2.Cadastrar visitante\n3.Voltar\n", {"1": self.cadastrar_funcionario, "2": self.cadastrar_visitante}, "3")

  def menu_reuniao(self):#Menu reuniao chamado no principal
    self.acesso("\n(*REUNIAO*) O que deseja fazer?\n1.Registrar reuniao\n2.Voltar\n", {"1": self.registrar_reuniao}, "2")

  def menu_ata(self):#Menu ata chamado no principal
    self.acesso("\n(*ATA*) O que deseja fazer?\n1.Registrar ata\n2.Revisar ata\n3.Buscar ata\n4.Voltar\n", {"1": self.registrar_ata, "2": self.revisar_ata, "3": self.buscar_ata}, "4")
