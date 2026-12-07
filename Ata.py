import datetime
from Reuniao import Reuniao

"""
self.codigoReuniao = "".join(str(n) for n in (random.choices(range(10), k=5)))
self.titulo = titulo
self.status = "a validar"
self.data = None
self.horaInicio = None
self.horaFim = None
self.participantes = []
self.ata = None
"""


class Ata(Reuniao):
  def __init__(self, reuniao: Reuniao):
    self.codigoReuniao = reuniao.codigoReuniao
    self.titulo = reuniao.titulo
    self.dataEmissao = None
    self.pauta = None
    self.descricao = None
    self.status = None
    self.visibilidade = None
    self.participantes = reuniao.participantes
    self.palavraChave = None
    self.tipo = None

  """
  def emitirAta(reuniao):
    novaAta = Ata(reuniao)
    reuniao.ata = novaAta
    novaAta.dataEmissao = datetime.datetime.now()
    novaAta.status = "emitida"
    """


reuniao = Reuniao("tal")


print(reuniao)

