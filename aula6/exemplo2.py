nomes = ["Ana", "Roberta", "Carlos", "Sandro"]

proucurar = input("Digite o nome a ser proucurado: ")

for i in nomes:
    if proucurar.lower() == i.lower():
        print("Nome encontrado.")
        break
else :
    print("Nome não encontrado.")
