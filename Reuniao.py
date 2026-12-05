import random
import datetime
from Dados import reunioes, funcionarios, externos

class Reuniao():
    def __init__(self, titulo:str, participantes:list[tuple[str, str]]):
        self.codigoReuniao = "".join(str(n) for n in (random.choices(range(9), k=5)))
        self.titulo = titulo
        self.status = "a validar"
        self.data = None
        self.horaInicio = None
        self.horaFim = None
        self.participantes = [ParticipanteReuniao(email, papel) for email, papel in participantes]

    # Checa reuniao eh valida
    def validarReuniao(self):

        #DATA E HORA
        if (self.data == None) or (self.horaFim == None) or (self.horaInicio == None):
            print("Data ou horarios vazios. Por favor, atualize esses dados.")
            self.status = "invalida"
            return False

        #PARTICIPANTES
        if len(self.participantes) < 2:
            print("Reuniao invalida. Reuniao precisa ter, no minmo, 2 participantes.")
            self.status = "invalida"
            return False

        if len(self.participantes) > 10:
            print("Reuniao invalida. No maximo 10 participantes podem estar na reuniao.")
            self.status = "invalida"
            return False

        self.status = "valida"
        return True

    # Atualiza data da reuniao 
    def atualizarData(self, data:str):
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
            self.status = "a validar"
            return True

        # Verifica se ha erros de digitacao
        except(ValueError, IndexError):
            print("Data invalida. Use o formato DD/MM/AAAA.")
            return False

    # Atualiza hora da reuniao 
    def atualizarHora(self, horaInicio:str, horaFim:str):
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
            self.horaFim = novaHoraFim
            self.status = "a validar"
            return True

        # Verifica se ha erros de digitacao
        except(ValueError, IndexError):
            print("Horario invalido. Use o formato HH:MM.")
            return False

    def atualizarParticipantes(self, escolha:str, participantes:list[tuple[str, str]]):
        match(escolha):
            case("adicionar"):
                for email, papel in participantes:
                    for participante in self.participantes:
                        if email == participante.email:
                            print("Participante já está na reuniao.")
                            return False
                        
                for email, papel in participantes:
                    self.participantes.append(ParticipanteReuniao(email, papel))

                print("Participantes adicionados com sucesso.")
                self.status = "a validar"
                return True

            case("editar"):
                if not self.participantes:
                    print("Erro! Nao ha participantes na reuniao.")
                    return False
                for participante in self.participantes:
                    for tupla in participantes:
                        if participante.email == tupla[0]:
                            participante.setEmail(tupla[0])
                            participante.setPapel(tupla[1])
                print("Participantes editados com sucesso.")
                self.status = "a validar"
                return True

            case("excluir"):
                if not self.participantes:
                    print("Erro! Nao ha participantes na reuniao.")
                    return False
                for participante in self.participantes[:]:
                    for tupla in participantes:
                        if participante.email == tupla[0]:
                            self.participantes.remove(participante)
                print("Participantes removidos com sucesso.")
                self.status = "a validar"
                return True
        return False

    def cadastrarReuniao(self):
        if self.validarReuniao():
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

    def exibiReuniao(self):
        data_formatada = self.data.strftime("%d/%m/%Y") if self.data else "Não definida"
        hora_inicio_formatada = self.horaInicio.strftime("%H:%M") if self.horaInicio else "--:--"
        hora_fim_formatada = self.horaFim.strftime("%H:%M") if self.horaFim else "--:--"

        print("=" * 40)
        print(f"Código:  {self.codigoReuniao}")
        print(f"Título:  {self.titulo}")
        print(f"Status:  {self.status}")
        print(f"Data:    {data_formatada}")
        print(f"Horário: {hora_inicio_formatada} às {hora_fim_formatada}")
        print("Participantes:")

        if not self.participantes:
            print("  Nenhum participante cadastrado.")
        else:
            for participante in self.participantes:
                print(f"  - {participante.email} ({participante.papel})")

        print("=" * 40)

    
class ParticipanteReuniao():
    def __init__(self, email:str, papel:str):
            self.email = email
            self.papel = papel

    def setEmail(self, email):
        self.email = email

    def setPapel(self, papel):
        self.papel = papel

reuniao = Reuniao("Teste", [("catarina@", "Emissor"), ("luiza@", "Revisor"), ("lucas@", "Padrao")])
reuniao.atualizarHora("15:00", "16:00")
reuniao.atualizarData("24/12/2026")
reuniao.cadastrarReuniao()
reuniao.exibiReuniao()



# self.data.strftime("%d/%m/%Y")
# self.horaInicio.strftime("%H:%M")