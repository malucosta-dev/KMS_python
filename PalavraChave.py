class PalavraChave():
    def __init__(self, termo):
        self.termo = termo

    def validarTermo(self):
        if len(self.termo.replace(" ", "")) == 0 or self.termo == None:
            print(f"Erro! Termo vazio.")
            return False 

        if len(self.termo) > 17:
            print(f"Erro! Termo '{self.termo}' grande demais.")
            return False

        return True