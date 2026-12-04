import random

numero_secreto = random.randint(1, 100)
tentativas = 0

print("Adivinhe o número secreto!")

while True:

    palpite = int(input("Digite seu palpite: "))
    tentativas += 1

    if palpite == numero_secreto:
        print(f"Você acertou! O número era {numero_secreto}.")
        print(f"Total de tentativas: {tentativas}")
        break

    elif palpite > numero_secreto:
        print("O número secreto é MENOR!")

    else:
        print("O número secreto é MAIOR!")