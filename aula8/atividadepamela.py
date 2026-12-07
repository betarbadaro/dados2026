try:
    Temperatura = int(input("Digite a temperatura:"))
    if Temperatura < -50  or Temperatura > 60:
        raise ValueError ("Temperatura invalida")
    print (f"A temperatura é: {Temperatura}°C")
    
except ValueError:
    print("Somente números são permitidos")
print ("fim de programa!")
