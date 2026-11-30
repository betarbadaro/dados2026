idade = int(input("Digite a sua idade: "))

#print("Menor de idade ", idade >=0 and idade <18)
#print("Idade Adulta", idade >=18 and idade <60)
#print("Sênior" , idade >=60 )

resultado = (
    "Menor de idade" if idade >=0 and idade < 18 else
    "Idade adulta" if idade >= 18 and idade < 60 else
    "Sênior" if idade  >= 60 else
    "Idade inválida"

)

print(resultado)

