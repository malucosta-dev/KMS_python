import random
import datetime
from Dados import reunioes, funcionarios, externos
from ParticipanteReuniao import ParticipanteReuniao

class Reuniao():
    def __init__(self, titulo:str):
        self.codigoReuniao = "".join(str(n) for n in (random.choices(range(10), k=5)))
        self.titulo = titulo
        self.status = "a validar"
        self.data = None
        self.horaInicio = None
        self.horaFim = None
        self.participantes = []
        self.ata = None

    # Checa reuniao eh valida
    def validar(self):

        # -=DATA E HORA=-
        if (self.data == None) or (self.horaFim == None) or (self.horaInicio == None):
            print("Data ou horarios vazios. Por favor, atualize esses dados.")
            self.status = "invalida"
            try:
                reunioes[self.codigoReuniao]["status"] = self.status
            except(KeyError):
                pass
            return False

        # -=PARTICIPANTES=-
        if len(self.participantes) < 2:
            print("Reuniao invalida. Reuniao precisa ter, no minmo, 2 participantes.")
            self.status = "invalida"
            try:
                reunioes[self.codigoReuniao]["status"] = self.status
            except(KeyError):
                pass
            return False

        if len(self.participantes) > 10:
            print("Reuniao invalida. No maximo 10 participantes podem estar na reuniao.")
            self.status = "invalida"
            try:
                reunioes[self.codigoReuniao]["status"] = self.status
            except(KeyError):
                pass
            return False

        emissores = sum(1 for participante in self.participantes if participante.papel == "emissor")
        revisores = sum(1 for pparticipante in self.participantes if pparticipante.papel == "revisor")
        if emissores != 1 or revisores != 1:
            print("Reuniao invalida. A reuniao precisa ter exatamente 1 Emissor e 1 Revisor.")
            self.status = "invalida"
            try:
                reunioes[self.codigoReuniao]["status"] = self.status
            except(KeyError):
                pass
            return False

        # -=TITULO=-
        if len(self.titulo.replace(" ", "")) == 0 or self.titulo == None:
            print("Reuniao invalida. Titulo deve ter pelo menos um caractere.")
            self.status = "invalida"
            try:
                reunioes[self.codigoReuniao]["status"] = self.status
            except(KeyError):
                pass
            return False

        self.status = "valida"
        try:
            reunioes[self.codigoReuniao]["status"] = self.status
        except(KeyError):
            pass
        return True

    # Atualiza data da reuniao 
    def atualizarData(self, data:str):
        if self.ata != None:
            print("Ata da reuniao ja criada. Nao eh possivel fazer mais mudancas.")
        try:
            dataFormatada = data.split("/")
            if len(dataFormatada) != 3:
                print("Data deve estar no formato DD/MM/AAAA.")
                return False
            
            dia = int(dataFormatada[0])
            mes = int(dataFormatada[1])
            ano = int(dataFormatada[2])
            novaData = datetime.date(ano, mes, dia)

            if novaData < datetime.date.today():
                print("Data invalida. Precisa ser igual o maior que hoje")
                return False

            self.data = novaData
            try:
                reunioes[self.codigoReuniao]["data"] = novaData
            except(KeyError):
                pass
            self.status = "a validar"
            try:
                reunioes[self.codigoReuniao]["status"] = self.status
            except(KeyError):
                pass
            return True

        # Verifica se ha erros de digitacao
        except(ValueError, IndexError):
            print("Data invalida. Use o formato DD/MM/AAAA.")
            return False

    # Atualiza hora da reuniao 
    def atualizarHora(self, horaInicio:str, horaFim:str):
        if self.ata != None:
            print("Ata da reuniao ja criada. Nao eh possivel fazer mais mudancas.")
        try:
            # HORA INICIO
            horaInicioFormatada = horaInicio.split(":")
            if len(horaInicioFormatada) != 2:
                raise ValueError("Hora de início deve estar no formato HH:MM.")
            
            hora = int(horaInicioFormatada[0])
            minuto = int(horaInicioFormatada[1])
            novaHoraInicio = datetime.time(hora, minuto, 0)

            # HORA FIM
            horaFimFormatada = horaFim.split(":")
            if len(horaFimFormatada) != 2:
                raise ValueError("Hora de fim deve estar no formato HH:MM.")
            
            hora = int(horaFimFormatada[0])
            minuto = int(horaFimFormatada[1])
            novaHoraFim = datetime.time(hora, minuto, 0)

            # TESTE SE FIM > INICIO
            if novaHoraFim <= novaHoraInicio:
                print("Hora marcada para o fim deve ser maior que a hora marcada para o início.")
                return False

            self.horaInicio = novaHoraInicio
            try:
                reunioes[self.codigoReuniao]["horaInicio"] = novaHoraInicio
            except(KeyError):
                pass
            self.horaFim = novaHoraFim
            try:
                reunioes[self.codigoReuniao]["horaFim"] = novaHoraFim
            except(KeyError):
                pass
            self.status = "a validar"
            try:
                reunioes[self.codigoReuniao]["status"] = self.status
            except(KeyError):
                pass
            return True

        # Verifica se ha erros de digitacao
        except(ValueError, IndexError):
            print("Horario invalido. Use o formato HH:MM.")
            return False

    def atualizarParticipantes(self, escolha:str, participantes:list[tuple[str, str]]):
        if self.ata != None:
            print("Ata da reuniao ja criada. Nao eh possivel fazer mais mudancas.")

        for email, papel in participantes:
            if papel == "emissor" and email in externos.keys():
                print(f"Participante '{email}' invalido! O papel de emissor eh exclusivo de funcionarios.")
                return False
            if papel == "revisor" and email in externos.keys():
                print(f"Participante '{email}' invalido! O papel de revisor eh exclusivo de funcionarios.")
                return False

        if not participantes:
            print("Erro! Nenhum participante foi declarado.")
            return False 

        match(escolha):
            case("adicionar"):
                emailsUsados = [] # Checagem de duplicidade
                participantesValidos = [] 

                for email, papel in participantes:
                    # Testa se participante já está na reuniao
                    for participante in self.participantes:
                        if email == participante.email:
                            print(f"Participante '{email}' já está na reuniao.")
                            return False

                    # Teste de duplicidade
                    if email in emailsUsados:
                        print(f"Conflito! Dois participantes com mesmo email '{email}' enviados ao mesmo tempo.")
                        return False

                    # Se tudo der certo, vai para a lista de emails usados e participantes validos
                    emailsUsados.append(email)
                    participantesValidos.append(tuple([email, papel]))

                # Só adiciona efetivamente os participantes se todos os testes passarem
                [self.participantes.append(ParticipanteReuniao(email, papel)) for email, papel in participantesValidos]
                try:
                    reunioes[self.codigoReuniao]["participantes"] = self.participantes
                except(KeyError):
                    pass
                print("Participantes adicionados com sucesso.")
                self.status = "a validar"
                try:
                    reunioes[self.codigoReuniao]["status"] = self.status
                except(KeyError):
                    pass
                return True

            case("editar"):
                if not self.participantes:
                    print("Erro! Nao ha participantes na reuniao.")
                    return False

                # Guarda participantes e tuplas validas
                participantesValidos = []
                tuplasValidas = []
                for tupla in participantes:

                    # Variavel para checar se encontramos ou nao um participante
                    encontrado = False
                    for participante in self.participantes:
                        
                        # Se tiver correspondencia, adicionar tupla e participante para a lista de validos
                        if participante.email == tupla[0]:
                            participantesValidos.append(participante)
                            tuplasValidas.append(tupla)
                            encontrado = True
                            break

                    # Se nao encontrado, quebra o metodo antes de atualizar os valores
                    if not encontrado:
                        print(f"participante '{tupla[0]}' nao encontrado. Tente novamente")
                        return False

                [participantesValidos[i].setEmailPapel(tuplasValidas[i][0], tuplasValidas[i][1]) for i in range(len(participantesValidos))]
                try:
                    reunioes[self.codigoReuniao]["participantes"] = self.participantes
                except(KeyError):
                    pass
                print("Participantes editados com sucesso.")
                self.status = "a validar"
                try:
                    reunioes[self.codigoReuniao]["status"] = self.status
                except(KeyError):
                    pass
                return True

            case("excluir"):
                if not self.participantes:
                    print("Erro! Nao ha participantes na reuniao.")
                    return False
                
                # Guarda email validos
                participantesValidos = []
                for email, papel in participantes:
                
                    # Variavel para checar se encontramos ou nao um participante
                    encontrado = False
                    for participante in self.participantes:
                
                        # Se tiver correspondencia, adicionar email e participante para a lista de validos
                        if participante.email == email:
                            participantesValidos.append(participante)
                            encontrado = True
                            break
                
                    # Se nao encontrado, quebra o metodo antes de atualizar os valores
                    if not encontrado:
                        print(f"participante '{email}' nao encontrado. Tente novamente")
                        return False
                
                [self.participantes.remove(participantesValidos[i]) for i in range(len(participantesValidos))]
                try:
                    reunioes[self.codigoReuniao]["participantes"] = self.participantes
                except(KeyError):
                    pass
                print("Participantes excluidos com sucesso.")
                self.status = "a validar"
                try:
                    reunioes[self.codigoReuniao]["status"] = self.status
                except(KeyError):
                    pass
                return True

            case _:
                print("Erro! Metodo invalido. Apenas 'excluir', 'adicionar' e 'editar'")

        return False

    def atualizarTitulo(self, titulo:str):
        if self.ata != None:
            print("Ata da reuniao ja criada. Nao eh possivel fazer mais mudancas.")

        if len(titulo.replace(" ", "")) == 0 or titulo == None:
            print("Erro! Titulo vazio.")
            return False

        if len(titulo) > 30:
            print("Erro! Titulo muito grande. Tamanho maximo de 30 caracteres")
            return False

        try:
            reunioes[self.codigoReuniao]["titulo"] = titulo
        except(KeyError):
            pass

        self.status = "a validar"
        try:
            reunioes[self.codigoReuniao]["status"] = self.status
        except(KeyError):
            pass
        self.titulo = titulo
        print("Titulo atualizado com sucesso.")
        return True


    def emitir(self):
        if self.validar():
            reunioes[self.codigoReuniao] = {
                "objeto": self, 
                "titulo": self.titulo,
                "status": self.status,
                "data": self.data,
                "horaInicio": self.horaInicio, 
                "horaFim": self.horaFim, 
                "participantes": self.participantes
                }
            print("Reuniao cadastrada com sucesso.")
            return True
        return False

    def exibir(self):
        data_formatada = self.data.strftime("%d/%m/%Y") if self.data else "Não definida"
        hora_inicio_formatada = self.horaInicio.strftime("%H:%M") if self.horaInicio else "--:--"
        hora_fim_formatada = self.horaFim.strftime("%H:%M") if self.horaFim else "--:--"

        print("=" * 40)
        print(f"Código:  {self.codigoReuniao}")
        print(f"Título:  {self.titulo}")
        print(f"Status:  {self.status}")
        print("")
        print(f"Data:    {data_formatada}")
        print(f"Horário: {hora_inicio_formatada} às {hora_fim_formatada}")
        print("")
        print("Participantes:")
        if not self.participantes:
            print("  Nenhum participante cadastrado.")
        else:
            for participante in self.participantes:
                print(f"  - {participante.email} ({participante.papel})")
        print("=" * 40)

if __name__ == "__main__":
    reuniao = Reuniao("     ")
    reuniao.validar()
    reuniao.atualizarParticipantes("adicionar", [("catarina@", "padrao"), ("luiza@", "revisor"), ("lucas@", "padrao")])
    reuniao.atualizarHora("15:00", "16:00")
    reuniao.atualizarData("24/12/2026")
    reuniao.exibir()
    reuniao.atualizarParticipantes("excluir", [("catarina@", None)])
    reuniao.exibir()
    reuniao.atualizarParticipantes("adicionar", [("catarina@", "emissor")])
    reuniao.exibir()
    reuniao.atualizarParticipantes("editar", [("catarina@", "padrao")])
    reuniao.exibir()
    reuniao.atualizarParticipantes("a", [("catarina@", "padrao")])
    reuniao.validar()
    reuniao.exibir()
    reuniao.atualizarParticipantes("editar", [("luiza@", "emissor")])
    reuniao.validar()
    reuniao.exibir()
    reuniao.atualizarParticipantes("editar", [("lucas@", "revisor")])
    reuniao.validar()
    reuniao.exibir()
    reuniao.atualizarTitulo("Titulo teste")
    reuniao.emitir()
    reuniao.exibir()