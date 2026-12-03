import datetime

class Ata():
  def __init__(self, codigoReuniao: int, titulo: str, pauta: str, descricao: str, visibilidade: str, participantes:str, palavraChave:str, tipo: str):
    self.codigoReuniao = codigoReuniao
    self.titulo = titulo
    self.dataEmissao = datetime.date.today()
    self.pauta = pauta
    self.descricao = descricao
    self.status = visibilidade
    self.participantes = participantes
    self.palavraChave = palavraChave
    self.tipo = tipo

