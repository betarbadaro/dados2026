quantidade = int(input("Quantas pessoas? "))

maiores = 0
menores = 0

for i in range(quantidade):
    idade = int(input("Digite a idade: "))

    if idade >= 18:
        maiores = maiores + 1
    else:
        menores = menores + 1

print("Maiores de idade:", maiores)
print("Menores de idade:", menores)