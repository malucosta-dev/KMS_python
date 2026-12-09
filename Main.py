from Pessoa import Funcionario
from Pessoa import ParticipanteExterno
from Reuniao import Reuniao
from Dados import reunioes
from Menu import Menu

catarina = Funcionario("Catarina", "catarina@gmail.com", "676767", "Finaceiro")
lucas = Funcionario("Lucas", "lucas@gmail.com", "696969", "RH")
catarina.cadastrar()
lucas.cadastrar()

eric = ParticipanteExterno("Eric", "eric@gmail.com", "Unit", "79 99999-9999")
eric.cadastrar()

"""
validarEntregas = Reuniao("123", "Validar Entregas", ["catarina@gmail.com", "lucas@gmail.com", "eric@gmail.com"])
validarEntregas.atualizarHora("27/11/2026", "11:00", "10:30")
validarEntregas.cadastrarReuniao()
"""

print(reunioes)

Menu().menu()