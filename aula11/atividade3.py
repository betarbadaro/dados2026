# zip - combina duas listas 
# dict - transforma as lista em um dicionario

nomes = ['Carlos', 'Adriano', 'Maria']
idade = [11,21,45]

dicionario = dict(zip(nomes, idade))
print(dicionario)

tupla = tuple(zip(nomes, idade))
print(tupla)

lista = list(zip(nomes, idade))
print(lista)