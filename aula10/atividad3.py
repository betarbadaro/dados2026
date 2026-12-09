# CONVERSÃO DE 24 HORAS PARA 12 HORAS

def converter_hora(hora: int, periodo: str = ''):
    if hora < 12:
        periodo = 'A'
    else:
        periodo = 'P'

    if hora == 0:
        hora = 12
    elif hora > 12:
        hora = hora - 12
    return hora, periodo


def mostrar_hora(hora: int, minuto: int, periodo: str):
    if periodo == 'A':
        print(f"{hora}:{minuto:02d} A.M.")
    else:
        print(f"{hora}:{minuto:02d} P.M.")


continuar = 's'

while continuar == 's':
    hora = int(input("Digite a hora (0 a 23): "))
    minuto = int(input("Digite os minutos (0 a 59): "))

    if hora < 0 or hora > 23 or minuto < 0 or minuto > 59:
        print("Horário inválido!")
    else:
        hora12, periodo = converter_hora(hora)
        mostrar_hora(hora12, minuto, periodo)

    continuar = input("Deseja converter outro horário? (s/n): ").lower()

print("Programa encerrado.")
