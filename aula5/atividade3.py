soma = 0
quantidade = 0
continuar = "S"

while continuar == "S" or continuar == "s":
    numero = float(input("Digite um número: "))
    soma = soma + numero
    quantidade = quantidade + 1

    continuar = input("Deseja continuar? (S/N): ")

media = soma / quantidade

print("Soma total:", soma)
print("Média:", media)