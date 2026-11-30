nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
condicao = input("Possui alguma condição especial? (deficiente/gestante/nenhuma): ").lower()

if idade > 65 or condicao == "deficiente" or condicao == "gestante":
    print("Fila preferencial")
else:
    print("Fila comum")