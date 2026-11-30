hora = float(input("Digite o numero de horas trabalhadas por ano:"))
extra = float(input("Digite o numero de horas extras anual :"))

print(f"O total de  horas trabalhadas é R${hora * 10.00 } ")
print(f"O total de horas extras é R${extra * 15.00}")

salario = (hora * 10.00) + (extra * 15.00)
print (f"O seu salario anual é R$ {salario}")