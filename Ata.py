import datetime
from Reuniao import Reuniao
from Dados import atas
from PalavraChave import PalavraChave
from Sugestao import Sugestao

class Ata(Reuniao):
  def __init__(self, reuniao: Reuniao, pauta:str, descricao:str, visibilidade:str = "publica"):
    self.reuniao = reuniao
    self.codigoReuniao = reuniao.codigoReuniao
    self.titulo = reuniao.titulo
    self.dataEmissao = datetime.datetime.now()
    self.dataReuniao = reuniao.data
    self.pauta = pauta
    self.descricao = descricao
    self.status = "emitida"
    self.horaInicio = reuniao.horaInicio
    self.horaFim = reuniao.horaFim
    self.visibilidade = visibilidade
    self.participantes = reuniao.participantes
    self.palavraChave = []
    self.sugestao = None

  def _sincronizar_status(self):
    try:
      atas[self.codigoReuniao]["status"] = self.status
    except KeyError:
      pass

  def atualizarPauta(self, pauta:str):
    if len(pauta.replace(" ", "")) == 0 or pauta == None:
      print("Erro! Pauta nao pode estar vazia.")
      return False

    self.pauta = pauta
    try:
      atas[self.codigoReuniao]["pauta"] = pauta
    except KeyError:
      pass
    print("Pauta atualizada com sucesso")
    return True

  def atualizarDescricao(self, desc:str):
    if len(desc.replace(" ", "")) == 0 or desc == None:
      print("Erro! Descricao nao pode estar vazia.")
      return False

    self.descricao = desc
    try:
      atas[self.codigoReuniao]["descricao"] = desc
    except KeyError:
      pass
    print("Descricao atualizada com sucesso")
    return True

  def atualizarVisibilidade(self, visibilidade: str):
    validas = ["publica", "privada"]
    if visibilidade not in validas:
      print("Visibilidade invalida! Apenas 'Publica' ou 'Privada' sao permitidas")
      return False

    self.visibilidade = visibilidade
    try:
      atas[self.codigoReuniao]["visibilidade"] = visibilidade
    except KeyError:
      pass
    print("Visiblidade atualizada com sucesso")
    return True

  def validar(self):
    # -=DATA E HORA=-
    if (self.dataReuniao == None) or (self.horaFim == None) or (self.horaInicio == None):
        print("Data ou horarios vazios. Por favor, atualize esses dados.")
        return False

    # -=PARTICIPANTES=-
    if len(self.participantes) < 2:
        print("Ata invalida. Ata precisa ter, no minmo, 2 participantes.")
        return False

    if len(self.participantes) > 10:
        print("Ata invalida. No maximo 10 participantes podem estar na Ata.")
        return False

    emissores = sum(1 for participante in self.participantes if participante.papel == "emissor")
    revisores = sum(1 for pparticipante in self.participantes if pparticipante.papel == "revisor")
    if emissores != 1 or revisores != 1:
        print("Ata invalida. A Ata precisa ter exatamente 1 Emissor e 1 Revisor.")
        return False

    # -=TITULO=-
    if len(self.titulo.replace(" ", "")) == 0 or self.titulo == None:
        print("Ata invalida. Titulo deve ter pelo menos um caractere.")
        return False

    # -=PAUTA=-
    if len(self.pauta.replace(" ", "")) == 0 or self.pauta == None:
      print("Ata invalida! Pauta nao pode estar vazia.")
      return False

    # -=DESCRICAO=-
    if len(self.descricao.replace(" ", "")) == 0 or self.descricao == None:
      print("Ata invalida! Descricao nao pode estar vazia.")
      return False

    # -=VISIBILIDADE=-
    validas = ["publica", "privada"]
    if self.visibilidade not in validas:
      print("Visibilidade invalida! Apenas 'Publica' ou 'Privada' sao permitidas")
      return False

    # -=PALAVRA CHAVE=-
    if not self.palavraChave or len(self.palavraChave) < 1 or len(self.palavraChave) > 5:
        print("Ata invalida! Ata precisa de pelo menos 1 ou no maximo 5 palavras chave.")
        return False

    return True

  def emitir(self):
    if self.reuniao.status != "valida":
      print("Reuniao precisa ser 'valida' para cadastrar uma ata")
      return False

    if self.validar():
      self.status = "emitida"
      self.reuniao.ata = self
      atas[self.codigoReuniao] = {
          "objeto": self,
          "titulo": self.titulo,
          "dataEmissao": self.dataEmissao,
          "dataReuniao": self.dataReuniao,
          "pauta": self.pauta,
          "descricao": self.descricao,
          "status": self.status,
          "horaInicio": self.horaInicio,
          "horaFim": self.horaFim,
          "visibilidade": self.visibilidade,
          "participantes": self.participantes,
          "palavraChave": self.palavraChave
      }
      print("Ata emitida com sucesso.")
      return True

    return False


  def aprovarAta(self, usuario:str, aceitarSugestao:bool=False):
    if atas.get(self.codigoReuniao, {}).get("objeto") is not self:
        print("Ata ainda nao foi emitida.")
        return False

    if self.status == "concluida":
      print("Ata concluida")
      return False

    participante = None
    for p in self.participantes:
      if p.email == usuario:
        participante = p
        break

    if participante is None:
        print("Voce nao participa dessa ata.")
        return False
    
    #Verifica, com sugestao so o emissor pode aprovar, sem sugestao so o revisor aprova
    if self.sugestao is not None:
        if participante.papel != "emissor":
            print("Essa ata tem uma sugestao, apenas o emissor pode aprovar.")
            return False
        self.sugestao.aceita = aceitarSugestao
    else:
        if participante.papel != "revisor":
            print("Apenas o revisor pode aprovar a ata.")
            return False
    
    self.status = "concluida"
    self._sincronizar_status()

    if self.sugestao is None:
      print("Ata aprovada. Status: Concluida")
    elif self.sugestao.aceita:
      print("Sugestao aceita. Ata aprovada. Status: Concluida") 
    else:
      print("Sugestao nao aceita. Ata aprovada. Status: Concluida") #Se o emissor recusa a sugestao, a ata ainda é aprovada, mas sem a sugestao
    return True


  def emitirSugestao(self, usuario:str, descricao:str):
    if atas.get(self.codigoReuniao, {}).get("objeto") is not self:
      print("Ata ainda nao foi emitida.")
      return False
          
    if self.status == "concluida":
              print("Ata concluida")
              return False

    participante = None
    for p in self.participantes:
      if p.email == usuario:
        participante = p
        break

    if participante is None:
              print("Voce nao participa dessa ata")
              return False

    if participante.papel != "revisor":
              print("Apenas o revisor pode emitir uma sugestao")
              return False

    if self.sugestao is not None:
              print("Essa ata ja tem uma sugestao")
              return False

    if descricao is None or len(descricao.replace(" ", "")) == 0:
      print("A sugestao nao pode estar vazia")
      return False
          
    self.sugestao = Sugestao(descricao)
    self.status = "revisando"
    self._sincronizar_status()
    print("Sugestao emitida.")
    return True

  def exibir(self, usuario:str):
    if self.visibilidade == "privada":
      participantesAta = []
      for participante in self.participantes:
        participantesAta.append(participante.email)
      if usuario not in participantesAta:
        print("Voce nao tem permissao para visualizar essa ata.")
        return False

    data_emissao = self.dataEmissao.strftime("%d/%m/%Y %H:%M") if self.dataEmissao else "vazio"
    hora_inicio = self.horaInicio.strftime("%H:%M") if self.horaInicio else "vazio"
    hora_fim = self.horaFim.strftime("%H:%M") if self.horaFim else "vazio"
    data_reuniao = self.dataReuniao.strftime("%d/%m/%y") if self.dataReuniao else "vazio"

    print("=" * 40)
    print(f"Ata: ({self.codigoReuniao})")
    print(f"Título: {self.titulo}")
    print(f"Pauta: {self.pauta}")
    print(f"Descricao: {self.descricao}")
    print(f"Palavras-chave:")
    for p in self.palavraChave:
      print(f"  - {p.termo}")
    print("")
    print(f"Visibilidade: {self.visibilidade}")
    print(f"Status: {self.status}")
    print("")
    print(f"Data de emissao: {data_emissao}")
    print(f"Data da reuniao: {data_reuniao}")
    print(f"Horario: {hora_inicio} - {hora_fim}")
    print("")
    print("Participantes:")
    for p in self.participantes:
        print(f"  - {p.email} ({p.papel})")
    print("=" * 40)

  def atualizarPalavraChave(self, termos:list[str]):
    if len(termos) == 0:
      print("Erro! Nenhum termo informado.")
      return False
    
    termos = [PalavraChave(termo) for termo in termos]
    for termo in termos:
      if not termo.validarTermo():#<----Faltava parenteses
        return False

    try:
      atas[self.codigoReuniao]["palavraChave"] = termos
    except(KeyError):
      pass

    self.palavraChave = termos
    print("Temos adicionados com sucesso.")
    return True



if __name__== "__main__":#<---- Coloquei para nao importar esse teste pro menu
#Para mostrar "mensagem de erro", e so inverter os papeis de lucas e luiza 
#Com sugestao apenas o emissor pode aprovar, sem sugestao apenas o revisor aprova
#Se o emissor reprovar a sugestao a ata ainda sera aprovada, mas sem a sugestao
  reuniao = Reuniao("Teste")
  reuniao.atualizarParticipantes("adicionar", [("catarina@", "padrao"), ("luiza@", "revisor"), ("lucas@", "emissor")])
  reuniao.atualizarData("20/12/2026")
  reuniao.atualizarHora("15:00", "18:00")
  reuniao.emitir()
  ata = Ata(reuniao, "Testar exibicao", "Teste teste teste")
  ata.visibilidade = "privada"
  ata.atualizarPalavraChave(["Teste", "Aleatorio", "Aleatorio", "Aleatorio", "Aleatorio"])
  ata.exibir("catarina@")
  ata.emitir()
  ata.emitirSugestao("luiza@", "Nova Pauta") 
  ata.aprovarAta("lucas@", True)


