paises = ["Brasil", "França", "Alemanha", "Irã", "Chile"]

pais = input("Digite o nome do país: ")

for i in paises:
    if i == pais:
        print(f"O pais {pais} está na lista")
        break
else:
    print("País não encontrado")    

