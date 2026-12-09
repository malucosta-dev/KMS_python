from Pessoa import Funcionario, ParticipanteExterno
from Reuniao import Reuniao
from Ata import Ata
from Dados import reunioes, atas, externos, funcionarios


class Menu():

#==================NAVEGACAO=======================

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

  def atualizar_contato(self): #checar se esta batendo certinho com a classe Pessoa
    email = input("Email do visitante: ").strip()
    dados = externos.get(email)

    if dados is None:
      print("Visitante nao encontrado")
      return

    telefone = input("Novo telefone: ").strip()

    """dados["objeto"].atualizarContato(telefone)<----Passar para a classe ParticipanteExterno
    dados["telefone"]= telefone

    print("Contato atualizado com sucesso!!")
    """
#======================REUNIAO======================

  def registrar_reuniao(self):
    titulo=input("Titulo da reuniao: ")
    reuniao = Reuniao(titulo)

    qtd_participantes = input("Quantidade de participantes: ").strip()

    if not qtd_participantes.isdigit():
        print("Quantidade invalida!")
        return

    for _ in range(int(qtd_participantes)):
      email=input("Email: ").strip()
      papel=input("Papel (emissor/revisor/padrao): ").strip().lower()

      if email not in funcionarios and email not in externos:
        print("Erro! Participante nao cadastrado.")
        return

      if papel in ["emissor", "revisor"] and email not in funcionarios:
        print("Erro! Emissor e revisor precisam ser funcionarios.")
        return

      if papel not in ["emissor", "revisor", "padrao"]:
        print("Papel invalido")
        return

      reuniao.atualizarParticipantes("adicionar", [(email, papel)])

    data=input("Data (DD/MM/AAAA: )").strip()
    reuniao.atualizarData(data)

    inicio=input("Inicio (HH:MM): ").strip()
    fim= input("Fim (HH:MM): ").strip()

    reuniao.atualizarHora(inicio, fim)

    if reuniao.emitir():
        reuniao.exibir()


  def atualizar_reuniao(self):
    codigo = input("Codigo da reuniao: ").strip()
    dados= reunioes.get(codigo)

    if dados is None:
      print("Reuniao nao encontrada")
      return

    reuniao = dados["objeto"]

    if reuniao.ata is not None:
      print("A reuniao ja possui uma ata. Nao pode ser atualizada!")
      return

    opcoes = input("\nAtualizar:\n1.Titulo\n2.Data\n3.Horario\n4.Participantes\n").strip()

    if opcoes == "1":
      titulo=input("Novo titulo: ")
      reuniao.atualizarTitulo(titulo)

    elif opcoes == "2":
      data=input("Nova data (DD/MM/AAAA): ").strip()
      reuniao.atualizarData(data)

    elif opcoes == "3":
      inicio = input("Nova hora de inicio(HH:MM): ").strip()
      fim = input("Nova hora de fim(HH:MM): ").strip()
      reuniao.atualizarHora(inicio, fim)

    elif opcoes == "4":
      acao = input("adicionar/editar/excluir: ").strip().lower()

      if acao not in ["adicionar", "editar", "excluir"]:
        print("Acao invalida")
        return

      email=input("Email participante: ").strip()

      if acao == "excluir":
        papel = None
      else:
        papel= input("Novo papel(emissor/revisor/padrao): ").strip().lower()

      reuniao.atualizarParticipantes(acao, [(email, papel)])

    else:
      print("Opcao invalida!")
      return

    reuniao.validar()
    reuniao.exibir()


#=======================ATA==========================

  def registrar_ata(self):
    codigo=input("Codigo da reuniao: ").strip()
    dados=reunioes.get(codigo)

    if dados is None:
      print("Reuniao nao encontrada")
      return

    reuniao= dados["objeto"]
    
    if reuniao.ata is not None:
      print("Essa reuniao ja tem uma ata.")
      return

    pauta= input("Pauta: ").strip()
    descricao = input("Descricao: ").strip()
    visibilidade =input("Visibilidade(publica/privada): ").strip().lower()

    ata = Ata(reuniao, pauta, descricao, visibilidade)

    palavras_chave=input("Palavras-chave (separadas por virgula): ").strip().lower()
    palavras_chave =[p.strip() for p in palavras_chave.split(",") if p.strip()]

    ata.atualizarPalavraChave(palavras_chave)
    ata.emitir()


  def revisar_ata(self):
    codigo=input("Codigo da ata: ").strip()
    dados=atas.get(codigo)

    if dados is None: 
      print("Ata nao encontrada")
      return

    ata=dados["objeto"]
    usuario=input("Seu email: ").strip()

    if ata.status == "concluida":
      print("Ata ja concluida!!")
      return

    papel = None

    for participante in ata.participantes:
      if participante.email==usuario:
        papel = participante.papel
        break

    if papel is None:
      print("Usuario nao participa desta ata")
      return

    if ata.sugestao is not None:
      if papel=="emissor":
        print("Sugestao do revisor: ", ata.sugestao.descricao)

        resposta = input("Aceitar sugestao? (s/n): ").strip().lower()

        ata.aprovarAta(usuario, resposta == "s")

      else:
        print("A ata ja possui uma sugestao aguardando resposta")      
      return

    if papel != "revisor":
          print("Somente o revisor pode enviar uma sugestao.")
          return
    
    resposta=input("Enviar uma sugestao? (s/n): ").strip().lower()

    if resposta == "s":
          sugestao= input("DIgite sua sugestao: ").strip()
          ata.emitirSugestao(usuario, sugestao)

    else:
        ata.aprovarAta(usuario, False)


  def buscar_ata(self):
    usuario=input("Seu email: ").strip()

    if usuario not in funcionarios:
      print("Acesso permitido somente a funcionarios internos/cadastrados.")
      return
    
    termo=input("Buscar por nome, status ou palavra-chave: ").strip().lower()

    if not termo:
      print("Digite um termo para realizar a busca")
      return

    encontrou = False

    for dados in atas.values():
      ata = dados["objeto"]

      emails = [participante.email
                for participante in ata.participantes]

      pode_ver = (
            ata.visibilidade == "publica"
            or usuario in emails)

      encontrou_titulo = termo in ata.titulo.lower()
      encontrou_status = termo in ata.status.lower()

      encontrou_palavra_chave = any(termo in palavra.termo.lower() for palavra in ata.palavraChave)

      if pode_ver and (encontrou_titulo or encontrou_status or encontrou_palavra_chave):
        ata.exibir(usuario)
        encontrou= True

    if not encontrou:
      print("Nenhuma ata encontrada.")
    

  def atualizar_ata(self):
    codigo=input("Codigo da ata: ").strip()
    dados=atas.get(codigo)

    if dados is None:
      print("Ata nao encontrada")
      return

    ata= dados["objeto"]

    if ata.status =="concluida":
      print("Ata concluida, nao pode ser atualizada!")
      return

    opcao = input("\nAtualizar:\n1.Pauta\n2.Descricao\n3.Visibilidade\n4.Palavras-chave\n").strip()

    if opcao == "1":
      pauta=input("Nova pauta: ")
      ata.atualizarPauta(pauta)

    elif opcao == "2":
      descricao=input("Nova descricao: ")
      ata.atualizarDescricao(descricao)

    elif opcao == "3":
      visibilidade = input("Alterar visibilidade(publica/privada): ").strip().lower()
      ata.atualizarVisibilidade(visibilidade)

    elif opcao == "4":
      palavra= input("Atualizar palavra-chave(separadas por virgula): ").strip().lower()

      palavra_chave = [p.strip() for p in palavra.split(",") if p.strip()]

      ata.atualizarPalavraChave(palavra_chave)

    else:
      print("Opcao invalida!")

#=======================MENUS======================

  def menu(self):#Menu principal

    print("======SISTEMA DE GESTAO DE CONHECIMENTO======")
    self.acesso(
      "\nO que deseja acessar?\n1.Cadastro\n2.Reunioes\n3.Ata\n4.Sair\n",
        {
          "1": self.menu_cadastro,
          "2": self.menu_reuniao,
          "3": self.menu_ata
          },"4")
  
  def menu_cadastro(self):#Menu cadastro chamado no principal
    self.acesso(
      "\n(*CADASTRO*) O que deseja fazer?\n1.Cadastrar funcionario\n2.Cadastrar visitante\n3.Atualizar contato\n4.Voltar\n",
        {
          "1": self.cadastrar_funcionario,
          "2": self.cadastrar_visitante,
          "3": self.atualizar_contato
          },"4")

  def menu_reuniao(self):#Menu reuniao chamado no principal
    self.acesso(
        "\n(*REUNIAO*) O que deseja fazer?\n1.Registrar reuniao\n2.Atualizar reuniao\n3.Voltar\n",{
            "1": self.registrar_reuniao,
            "2": self.atualizar_reuniao},
              "3")

  def menu_ata(self):#Menu ata chamado no principal
    self.acesso(
        "\n(*ATA*) O que deseja fazer?\n1.Registrar ata\n2.Revisar ata\n3.Buscar ata\n4.Atualizar ata\n5.Voltar\n",
            {
              "1": self.registrar_ata,
              "2": self.revisar_ata,
              "3": self.buscar_ata,
              "4": self.atualizar_ata
            },"5")
