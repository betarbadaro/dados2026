numeros = (12, 7, 25, 8, 42, 15, 30, 3, 18, 21)

#mostra o total de numeros
print(f"Esse é o TOTAL de numeros{len(numeros)}")

#mostra cada numero dentro da lista
for i in range(len(numeros)):
    print(f"Essa é a lista de números:{numeros[i]}")

# imprime o maior numero
print(f"Esse é o MAIOR Numero: {max(numeros)}")

# imprime o menor numero
print(f"Esse é o MENOR Numero: {min(numeros)}")

# imprime a SOMA dos numeros
print(f"Esse é o MENOR Numero: {sum(numeros)}")

# imprime a SOMA dos numeros
print(f"Esse é o MENOR Numero: {min(numeros)}")

# imprime a MÉDIA dos numeros
media = sum(numeros) / len(numeros)
print(f"Média  dos números: {media:.2f}")

# imprime os numeros PARES
pares = 0

for i in numeros:
    if i % 2 == 0:
         print(i)
         pares += 1
print(f"Os números PARES são: {pares}")    

# imprime os numeros IMPAR
pares = 0

for i in numeros:
    if i % 2 !=0:
         print(i)
         pares += 1
print(f"Os números IMPAR {pares}")   

#imprimi os numeros maiores que 20
for i in numeros:
    if i > 20:
        print(i)

for i in numeros:
    if i < 10:
        print(i)





