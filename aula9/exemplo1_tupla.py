pessoa = ("Roberta Rocha", 42, "Casasda", ("Programador", "Java" ))

#type mostra o tipo de dados
print(type(pessoa))
#len percorre a tupla
print(len(pessoa))
print(pessoa)
print(pessoa[0], pessoa[1], pessoa[2], pessoa[3][0])
pessoa_antiga = pessoa
print(id(pessoa))
pessoa = pessoa + ("roberta@gmail.com",)
print(id(pessoa))
print(pessoa)

print(pessoa_antiga)