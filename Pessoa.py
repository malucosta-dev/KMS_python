from abc import ABCMeta, abstractmethod
from Dados import pessoas

class Pessoa(metaclass = ABCMeta):
    def __init__(self, nome, email):
        self.email = email
        self.nome = nome

    @abstractmethod
    def cadastrar(self):
        return

    @abstractmethod
    def exibir(self):
        return

class Funcionario(Pessoa):
    def __init__(self, nome, email, matricula, setor):
        super().__init__(nome, email)
        self.matricula = matricula
        self.setor = setor

    def cadastrar(self):
        pessoas["funcionarios"][self.email] = [self, self.nome, self.matricula, self.setor]
        return

    def exibir(self):
        print(f"Nome: {self.nome}\nEmail: {self.email}\nMatricula: {self.matricula}\nSetor: {self.setor}")
        return
    
class ParticipanteExterno(Pessoa):
    def __init__(self, nome, email, instituicao, telefone):
        super().__init__(nome, email)
        self.instituicao = instituicao
        self.telefone = telefone

    def cadastrar(self):
        pessoas["externos"][self.email] = [self, self.nome, self.instituicao, self.telefone]
        return
    
    def exibir(self):
        print(f"Nome: {self.nome}\nEmail: {self.email}\nInstituicao: {self.instituicao}\nTelefone: {self.telefone}")
        return
    
    def atualizarContato(self, telefoneNovo):
        self.telefone = telefoneNovo
        return