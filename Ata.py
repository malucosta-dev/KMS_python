import datetime
from Reuniao import Reuniao

class Ata(Reuniao):
  def __init__(self, reuniao: Reuniao, pauta:str, descricao:str, visibilidade:str = "publica"):
    self.reuniao = reuniao
    self.codigoReuniao = reuniao.codigoReuniao
    self.titulo = reuniao.titulo
    self.dataEmissao = datetime.datetime.now()
    self.dataReuniao = reuniao.data
    self.pauta = pauta
    self.descricao = descricao
    self.status = "a validar"
    self.horaInicio = reuniao.horaInicio
    self.horaFim = reuniao.horaFim
    self.visibilidade = visibilidade
    self.participantes = reuniao.participantes
    self.palavraChave = None
    self.tipo = None

  def atualizarPauta(self, pauta:str):
    if len(pauta.replace(" ", "")) == 0 or pauta == None:
      print("Erro! Pauta nao pode estar vazia.")
      return False

    self.status = "a validar"
    self.pauta = pauta
    print("Pauta atualizada com sucesso")
    return True

  def atualizarDescricao(self, desc:str):
    if len(desc.replace(" ", "")) == 0 or desc == None:
      print("Erro! Descricao nao pode estar vazia.")
      return False

    self.status = "a validar"
    self.descricao = desc
    print("Descricao atualizada com sucesso")
    return True

  def atualizarVisibilidade(self, visibilidade: str):
    if visibilidade != "Publica" or visibilidade != "Privada":
      print("Visibilidade invalida! Apenas 'Publica' ou 'Privada' sao permitidas")
      return False

    self.status = "a validar"
    self.descricao = desc
    print("Visiblidade atualizada com sucesso")
    return True

  def validar(self):
    # -=DATA E HORA=-
    if (self.data == None) or (self.horaFim == None) or (self.horaInicio == None):
        print("Data ou horarios vazios. Por favor, atualize esses dados.")
        self.status = "invalida"
        return False

    # -=PARTICIPANTES=-
    if len(self.participantes) < 2:
        print("Ata invalida. Ata precisa ter, no minmo, 2 participantes.")
        self.status = "invalida"
        return False

    if len(self.participantes) > 10:
        print("Ata invalida. No maximo 10 participantes podem estar na Ata.")
        self.status = "invalida"
        return False

    emissores = sum(1 for participante in self.participantes if participante.papel == "Emissor")
    revisores = sum(1 for pparticipante in self.participantes if pparticipante.papel == "Revisor")
    if emissores != 1 or revisores != 1:
        print("Ata invalida. A Ata precisa ter exatamente 1 Emissor e 1 Revisor.")
        self.status = "invalida"
        return False

    # -=TITULO=-
    if len(self.titulo.replace(" ", "")) == 0 or self.titulo == None:
        print("Ata invalida. Titulo deve ter pelo menos um caractere.")
        self.status = "invalida"
        return False

    #-=PAUTA=-
    if len(self.pauta.replace(" ", "")) == 0 or self.pauta == None:
      print("Ata invalida! Pauta nao pode estar vazia.")
      return False

    # -=DESCRICAO=-
    if len(self.descricao.replace(" ", "")) == 0 or self.descricao == None:
      print("Ata invalida! Descricao nao pode estar vazia.")
      return False

    # -=VISIBILIDADE=-
    if self.visibilidade != "Publica" or self.visibilidade != "Privada":
      print("Ata invalida! Ata permitida apenas com visibilidades 'Publica' ou 'Privada'.")
      return False

    # -=PALAVRA CHAVE=-
    if len(self.palavraChave) < 1 or len(self.palavraChave) > 5:
        print("Ata invalida! Ata precisa de pelo menos 1 ou no maximo 5 palavras chave.")

    self.status = "valida"
    return True

  def exibir(self):
    data_emissao = self.dataEmissao.strftime("%d/%m/%Y %H:%M") if self.dataEmissao else "vazio"
    hora_inicio = self.horaInicio.strftime("%H:%M") if self.horaInicio else "vazio"
    hora_fim = self.horaFim.strftime("%H:%M") if self.horaFim else "vazio"
    data_reuniao = self.dataReuniao.strftime("%d/%m/%y") if self.dataReuniao else "vazio"

    print("=" * 40)
    print(f"Ata: ({self.codigoReuniao})")
    print(f"Título: {self.titulo}")
    print(f"Pauta: {self.pauta}")
    print(f"Descricao: {self.descricao}")
    print(f"Palavras-chave: {self.palavraChave or 'vazio'}")
    print("")
    print(f"Visibilidade: {self.visibilidade}")
    print(f"Status: {self.status}")
    print(f"Tipo: {self.tipo or 'vazio'}")
    print("")
    print(f"Data de emissao: {data_emissao}")
    print(f"Data da reuniao: {data_reuniao}")
    print(f"Horario: {hora_inicio} - {hora_fim}")
    print("")
    print("Participantes:")
    for p in self.participantes:
        print(f"  - {p.email} ({p.papel})")
    print("=" * 40)

  def emitir(self):
     if self.reuniao.status != "valida":
        print("Reuniao precisa ter o status 'valida' para cadastrar uma ata")
        return False
     
     if self.validar():
        self.status = "emitida"
        print("Ata emitida com sucesso. Aguardando aprovacao do revisor da ata.")
        return True

     return False
       
       

from Reuniao import Reuniao

reuniao = Reuniao("Titulo reuniao")
reuniao.atualizarData("08/12/2026")
reuniao.atualizarHora("15:00", "16:00")
reuniao.atualizarParticipantes("adicionar", [("catarina@", "emissor"),("luiza@", "revisor"), ("lucas@", "padrao")])

ata = Ata(reuniao, "Teste pauta", "Descricao teste")
ata.atualizarParticipantes("excluir", [("lucas@", None)])
ata.exibir()