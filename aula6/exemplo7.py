frutas = ["morango", "tangerina", "abacaxi", "uva"]

frutas = frutas + ["carambola"]
frutas.append("laranja") #inseri o elemento no final da lista
frutas.insert(0,"banana") #insere o elemento no inicio da lista
#frutas.append(input("Digite uma fruta: "))
frutas.remove("uva")
del frutas[0]
print(frutas)