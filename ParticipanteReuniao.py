class ParticipanteReuniao():
    def __init__(self, email:str, papel:str):
            self.email = email
            self.papel = papel

    def setEmailPapel(self, email, papel):
        self.email = email
        self.papel = papel

    def setEmail(self, email):
        self.email = email

    def setPapel(self, papel):
        self.papel = papel