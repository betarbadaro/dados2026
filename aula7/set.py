numeros = [10,4,9,10,5,4,30,20,1,9,50,100]
nuns = list(set(numeros))

print(nuns)

cores = ["Verde", "Azul", "Amarelo", "Preto", "Branco"]
cores2 = ["Rosa", "Lilás", "Grena", "Cinza"]
cores3 = cores2

print(id(cores))
print(id(cores2))
print(id(cores3))


#print(sorted(cores))
#print(cores)
#cores.sort()
#print(cores)