filas = 10
colunas = 12
valor_assento = 25.00



cinema = []

for i in range(filas):
    linha = [0] * colunas
    cinema.append(linha)


def exibir_assentos():
    print("\n===== MAPA DE ASSENTOS =====")
    print("        ", end="")

    for j in range(colunas):
        print(f"{j + 1:3}", end="")

    print()

    for i in range(filas):
        print(f"Fila {i + 1:2}", end=" ")

        for j in range(colunas):
            print(f"{cinema[i][j]:3}", end="")

        print()
    print()


exibir_assentos()


while True:
    print("===== RESERVA DE ASSENTOS =====")

    linha = int(input(f"Qual é a sua linha (1 a {filas})? Caso não tenha, digite um número negativo para sair: "))
    if linha < 0:
        break

    coluna = int(input(f"Qual é a sua coluna (1 a {colunas})? Caso não tenha, digite um número negativo para sair: "))
    if coluna < 0:
        break


    if linha < 1 or linha > filas or coluna < 1 or coluna > colunas:
        print("Assento não existe!\n")
        continue

  
    if cinema[linha - 1][coluna - 1] == 1:
        print("Assento já está reservado! Escolha outro.\n")
        continue

  
    cinema[linha - 1][coluna - 1] = 1
    print("Assento reservado com sucesso!")
    exibir_assentos()


total_assentos = filas * colunas

reservados = 0
for fila in cinema:
    reservados += fila.count(1)

nao_reservados = total_assentos - reservados
perc_reservados = reservados / total_assentos * 100
perc_nao_reservados = nao_reservados / total_assentos * 100
total_arrecadado = reservados * valor_assento

print("\n===== RELATÓRIO FINAL =====")
print(f"Assentos reservados:     {reservados} ({perc_reservados:.2f}%)")
print(f"Assentos não reservados: {nao_reservados} ({perc_nao_reservados:.2f}%)")
print(f"Total arrecadado:        R$ {total_arrecadado:.2f}")