#TERNÁRIO
idade = int(input("Digite a sua idade: "))
resposta = "Maior de idade " if idade >= 18 else "Menor de idade"
print(resposta)


if True:
    print("Imprima algo")
    print("Teste")

ativo = True

if not ativo:
    print("inativado")    
else:
    print("O recurso esta ok")