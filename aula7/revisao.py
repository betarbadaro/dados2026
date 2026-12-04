import random

numero_secreto = random.randint(1,100)
tentativas = 0

print(" Tentativa de acerto do número. ")

while True:

    palpite = int(input("Digite seu palpite:"))
    tentativas += 1

    if palpite == numero_secreto:
         print(f" Você acretou o número! {numero_secreto} em {tentativas} tentativas!")
         break
    
    elif palpite > numero_secreto:
         print("Dica o número deve ser MENOR")

    else:
         print("Dica o número deve ser MAIOR")     

         


