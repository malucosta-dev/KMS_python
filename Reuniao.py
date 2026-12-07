import random
import datetime
from Dados import reunioes, funcionarios, externos

class Reuniao():
    def __init__(self, titulo:str):
        self.codigoReuniao = "".join(str(n) for n in (random.choices(range(9), k=5)))
        self.titulo = titulo
        self.status = "a validar"
        self.data = None
        self.horaInicio = None
        self.horaFim = None
        self.participantes = []

    # Checa reuniao eh valida
    def validarReuniao(self):

        # -=DATA E HORA=-
        if (self.data == None) or (self.horaFim == None) or (self.horaInicio == None):
            print("Data ou horarios vazios. Por favor, atualize esses dados.")
            self.status = "invalida"
            return False

        # -=PARTICIPANTES=-
        if len(self.participantes) < 2:
            print("Reuniao invalida. Reuniao precisa ter, no minmo, 2 participantes.")
            self.status = "invalida"
            return False

        if len(self.participantes) > 10:
            print("Reuniao invalida. No maximo 10 participantes podem estar na reuniao.")
            self.status = "invalida"
            return False

        for participantes in self.participantes:
            if participantes.papel == "Emissor":
                pass
            else:
                print("Reuniao invalida. Precisa ter, pelo menos, um emissor participando da reuniao.")
                self.status = "invalida"
                return False

        # -=TITULO=-
        if len(self.titulo) == 0:
            print("Reuniao invalida. Titulo deve ter pelo menos um caractere.")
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
        for email, papel in participantes:
            if papel == "Emissor" and email in externos.keys():
                print(f"Participante '{email}' invalido! O papel de emissor eh exclusivo de funcionarios.")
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
                print("Participantes adicionados com sucesso.")
                self.status = "a validar"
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
                print("Participantes editados com sucesso.")
                self.status = "a validar"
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
                print("Participantes excluidos com sucesso.")
                self.status = "a validar"
                return True

            case _:
                print("Erro! Metodo invalido. Apenas 'excluir', 'adicionar' e 'editar'")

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

    def setEmailPapel(self, email, papel):
        self.email = email
        self.papel = papel

    def setEmail(self, email):
        self.email = email

    def setPapel(self, papel):
        self.papel = papel


 
    def atualizarAta(self, ata, nomeRevisor: str):
        if self.papel != "Revisor":
            print("Erro! Apenas revisores podem atualizar a ata. Revisor dessa reunião: {nomeRevisor} ")
            return False
        
        if ata.status == "concluida":
            print("Ata já foi concluída")
            return False

        ata.status = "revisando"
        print("Ata atualizada. Status da ata: revisando")
        return True
    
    def aprovarAta(self, ata, nomeRevisor: str):
        if self.papel != "Revisor":
            print("Erro! Apenas revisores podem atualizar a ata. Revisor dessa reunião: {nomeRevisor} ")
            return False
        
        if ata.status == "concluida":
            print("Ata já foi concluída")
            return False

        ata.status = "concluida"
        print("Ata aprovada. Status da ata: concluida")
        return True

reuniao = Reuniao("Teste")
reuniao.atualizarParticipantes("adicionar", [("catarina@", "Padrao"), ("luiza@", "Revisor"), ("lucas@", "Padrao")])
reuniao.atualizarHora("15:00", "16:00")
reuniao.atualizarData("24/12/2026")
reuniao.exibiReuniao()
reuniao.atualizarParticipantes("excluir", [("catarina@", None)])
reuniao.exibiReuniao()
reuniao.atualizarParticipantes("adicionar", [("catarina@", "Emissor")])
reuniao.exibiReuniao()
reuniao.atualizarParticipantes("editar", [("catarina@", "Padrao")])
reuniao.exibiReuniao()
reuniao.atualizarParticipantes("a", [("catarina@", "Padrao")])
reuniao.cadastrarReuniao()
reuniao.exibiReuniao()
reuniao.atualizarParticipantes("editar", [("luiza@", "Emissor")])
reuniao.cadastrarReuniao()
reuniao.exibiReuniao()