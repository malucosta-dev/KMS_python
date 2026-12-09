from abc import ABCMeta, abstractmethod
from Dados import funcionarios, externos

class Pessoa(metaclass = ABCMeta):
    def __init__(self, nome, email):
        self.email = email
        self.nome = nome

    @abstractmethod
    def cadastrar(self):
        return True

    @abstractmethod
    def exibir(self):
        return True

class Funcionario(Pessoa):
    def __init__(self, nome:str, email:str, matricula:str, setor:str):
        super().__init__(nome, email)
        self.matricula = matricula
        self.setor = setor
    
    def cadastrar(self):
        # -=NOME=-
        if len(self.nome.replace(" ", "")) == 0 or self.nome == None:
            print("Erro no cadastro! Nome vazio.")
            return False

        # -=EMAIL=-
        if len(self.email.replace(" ", "")) == 0 or self.email == None:
            print("Erro no cadastro! Email vazio.")
            return False

        for email in funcionarios.keys():
            if email == self.email:
                print("Erro no cadastro! Email já existe no sistema")
                return False

        for email in externos.keys():
            if email == self.email:
                print("Erro no cadastro! Email já existe no sistema")
                return False

        # -=MATRICULA=-
        if len(self.matricula.replace(" ", "")) == 0 or self.matricula == None:
            print("Erro no cadastro! Matricula vazia.")
            return False

        if not self.matricula.isnumeric():
            print("Erro no cadastro! Matricula precisa ser numerico.")
            return False

        # -=SETOR=-
        if len(self.setor.replace(" ", "")) == 0 or self.setor == None:
            print("Erro no cadastro! Setor vazio.")
            return False

        funcionarios[self.email] = {
            'objeto': self,
            'nome': self.nome,
            'matricula': self.matricula,
            'setor': self.setor
            }
        
        print("Funcionario cadastrado com sucesso.")
        return True

    def exibir(self):
        print(f"Nome: {self.nome}\nEmail: {self.email}\nMatricula: {self.matricula}\nSetor: {self.setor}")
        return True
    
class ParticipanteExterno(Pessoa):
    def __init__(self, nome:str, email:str, instituicao:str, telefone:str):
        super().__init__(nome, email)
        self.instituicao = instituicao
        self.telefone = telefone

    def cadastrar(self):
        # -=NOME=-
        if len(self.nome.replace(" ", "")) == 0 or self.nome == None:
            print("Erro no cadastro! Nome vazio.")
            return False
        
        # -=EMAIL=-
        #if len(self.titulo.email(" ", "")) == 0 or self.email == None:
        if len(self.email.replace(" ", "")) == 0 or self.email == None: #<----- 
            print("Erro no cadastro! Email vazio.")
            return False
        
        for email in funcionarios.keys():
            if email == self.email:
                print("Erro no cadastro! Email já existe no sistema")
                return False
        
        for email in externos.keys():
            if email == self.email:
                print("Erro no cadastro! Email já existe no sistema")
                return False

        # -=TELEFONE=-
        if len(self.telefone.replace(" ", "")) == 0 or self.telefone == None:
            print("Erro no cadastro! Nome vazio.")
            return False

        if not self.telefone.isnumeric():
            print("Erro no cadastro! Nome vazio.")
            return False
        
        externos[self.email] = {
            'objeto': self,
            'nome': self.nome,
            'instituicao': self.instituicao,
            'telefone': self.telefone
            }
        
        print("Participante externo cadastrado com sucesso.")
        return True
    
    def exibir(self):
        print(f"Nome: {self.nome}\nEmail: {self.email}\nInstituicao: {self.instituicao}\nTelefone: {self.telefone}")
        return True
    
    def atualizarContato(self, telefoneNovo):
        self.telefone = telefoneNovo
        return True