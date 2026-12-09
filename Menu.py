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

##Acrescentei algumas funções para exibir no menu

#=======================CADASTRO====================

  def cadastrar_funcionario(self):
    nome=input("Nome: ")
    email= input("Email: ").strip()
    matricula= input("Matricula: ").strip()
    setor= input("Setor: ")

    funcionario = Funcionario(nome, email, matricula, setor)
    funcionario.cadastrar()

  def cadastrar_visitante(self):
    nome=input("Nome: ")
    email= input("Email: ").strip()
    instituicao= input("Instituicao: ").strip()
    telefone= input("Telefone: ").strip()

    visitante = ParticipanteExterno(nome, email, instituicao, telefone)
    visitante.cadastrar()

#======================REUNIAO======================

  def registrar_reuniao(self):
    titulo=input("Titulo da reuniao: ")
    reuniao = Reuniao(titulo)

    qtd_participantes = input("Quantidade de participantes: ").strip()

    if qtd_participantes.isdigit():
        for _ in range(int(qtd_participantes)):
          email=input("Email: ").strip()
          papel=input("Papel (emissor/revisor/padrao): ").strip().lower()
          reuniao.atualizarParticipantes("adicionar", [(email, papel)])

    data=input("Data (DD/MM/AAAA)").strip()
    reuniao.atualizarData(data)

    inicio=input("Inicio (HH:MM): ").strip()
    fim= input("Fim (HH:MM): ").strip()
    reuniao.atualizarHora(inicio, fim)

    if reuniao.emitit():
      reuniao.exibir()

#=======================ATA==========================

  def registrar_ata(self):
    codigo=input("Codigo da reuniao: ").strip()
    dados=reunioes.get(codigo)

    if dados is None:
      print("Reuniao nao encontrada")
      return

    pauta= input("Pauta: ")
    descricao = input("Descricao: ")
    visibilidade =input("Visibilidade(publica/privada): ").strip().lower()

    ata = Ata(dados["objeto"], pauta, descricao, visibilidade)

    palavras_chave=input("Palavras-chave (separadas por virgula): ").strip().lower()
    palavras_chave =[p.strip() for p in palavras_chave.split(",")]

    ata.atualizarPalavraChave(palavras_chave)
    ata.emitir()

  def revisar_ata(self):
    codigo=input("Codigo da ata: ").strip()
    dados=atas.get(codigo)

    if dados is None: 
      print("Ata nao encontrada")
      return

    usuario=input("Seu email: ").strip()
    ata=dados["objeto"]

    if ata.sugestao is not None:
      print("Sugestao do revisor: ", ata.sugestao.descricao)

    resposta = input("Enviar sugestao? (s/n): ").strip().lower()

    if resposta == "s":
      sugestao = input("Sugestao")
      ata.emitirSugestao(usuario, sugestao)
    else:
      aceitar=input("Aceitar a sugestao (se houver)? (s/n): ").strip().lower()
      ata.aprovarAta(usuario, aceitar)

  def buscar_ata(self):
    termo=input("Buscar por nome, status ou palavrra-chave: ").strip().lower()
    usuario= input("Seu email: ").strip()

    for dados in atas.values():
      ata = dados["objeto"]

      encontrou_titulo = termo in ata.titulo.lower()
      encontrou_status = termo in ata.status.lower()
      encontrou_palavra_chave = any(termo in p.termo.lower() for p in ata.palavraChave)

      if encontrou_titulo or encontrou_status or encontrou_palavra_chave:
        ata.exibir(usuario)

#=======================MENUS======================

  def menu(self):#Menu principal

    print("======SISTEMA DE GESTAO DE CONHECIMENTO======")
    self.acesso(
      "\nO que deseja acessar?\n1.Cadastro\n2.Reunioes\n3.Ata\n4.Sair\n",
        {
          "1": self.menu_cadastro,
          "2": self.menu_reuniao,
          "3": self.menu_ata},
          "4")
  
  def menu_cadastro(self):#Menu cadastro chamado no principal
    self.acesso(
      "\n(*CADASTRO*) O que deseja fazer?\n1.Cadastrar funcionario\n2.Cadastrar visitante\n3.Voltar\n",
        {
          "1": self.cadastrar_funcionario,
          "2": self.cadastrar_visitante},
          "3")

  def menu_reuniao(self):#Menu reuniao chamado no principal
    self.acesso(
        "\n(*REUNIAO*) O que deseja fazer?\n1.Registrar reuniao\n2.Voltar\n",
          {
            "1": self.registrar_reuniao
            }, "2")

  def menu_ata(self):#Menu ata chamado no principal
    self.acesso(
        "\n(*ATA*) O que deseja fazer?\n1.Registrar ata\n2.Revisar ata\n3.Buscar ata\n4.Voltar\n",
            {
              "1": self.registrar_ata,
              "2": self.revisar_ata,
              "3": self.buscar_ata
              
            },"4")
