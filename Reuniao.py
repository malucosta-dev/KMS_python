import datetime
from Dados import reunioes

class Reuniao():
    def __init__(self, codigoReuniao, titulo, participantes):
        self.codigoReuniao = codigoReuniao
        self.titulo = titulo
        self.data = None
        self.horaInicio = None
        self.horaFim = None
        self.participantes = participantes

    # Checa se data ou horário são válidos
    def validarHorario(self):
        if (self.data == None) or (self.horaFim == None) or (self.horaInicio == None):
            print("Data ou horários vazios.")
            return False
        elif self.data >= datetime.date.today():
            return True
        else:
            print("Data inválida. Precisa ser igual o maior que hoje")
            return False

    def atualizarHora(self, data, horaInicio, horaFim):
        try:
            # DATA
            dataFormatada = data.split("/")
            if len(dataFormatada) != 3:
                raise ValueError("Data deve estar no formato DD/MM/AAAA.")
            
            dia = int(dataFormatada[0])
            mes = int(dataFormatada[1])
            ano = int(dataFormatada[2])
            novaData = datetime.date(ano, mes, dia)
            self.data = novaData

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
            if novaHoraFim < novaHoraInicio:
                print("Hora marcada para o fim deve ser maior que a hora marcada para o início.")
                return False

            self.horaInicio = novaHoraInicio
            self.horaFim = novaHoraFim
            
            return True

        # Verifica se há erros de digitação
        except(ValueError, IndexError):
            print("Data ou horário inválido. Use DD/MM/AAAA para data e HH:MM para horas.")
            return False

    def cadastrarReuniao(self):
        if self.validarHorario():
            reunioes[self.codigoReuniao] = [self, self.titulo, self.data, self.horaInicio, self.horaFim, self.participantes]
            print("Reuniao cadastrada com sucesso.")
            return True
        return False