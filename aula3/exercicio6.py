nome = input("Digite o nome do jogador: ")
idade = int(input("Digite a idade do jogador: "))

if idade < 10:
    categoria = "Escolinha"

elif idade >= 10 and idade <= 17:
    categoria = "Categorias de base"

elif idade >= 18 and idade <= 40:
    categoria = "Profissional"

else:
    categoria = "Master"

print(f"Nome: {nome}")
print(f"Idade: {idade}")
print(f"Categoria: {categoria}")