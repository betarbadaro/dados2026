texto = str(input("Digite uma palavra: "))
texto_invertido = ""

for letra in texto:

    texto_invertido = letra + texto_invertido
  
    if texto == texto_invertido:
        print("É um palíndromo")
    else:
        print("Não é palíndromo")    