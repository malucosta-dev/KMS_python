import datetime

class Sugestao():
    def __init__(self, descricao:str):
        self.descricao = descricao
        self.dataRegistro = datetime.datetime.now()
        self.aceita = False 
