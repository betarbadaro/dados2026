paises = ["Brasil", "Estados Unidos", "China", "Chile", "Bolivia"]
pais = input("Insira o país que será remivido da lista: ")

for i in (paises):

    if i.lower() == pais.lower():

        paises.remove(i)
print(paises)        

