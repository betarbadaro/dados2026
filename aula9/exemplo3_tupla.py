funcionarios = (
    ("Ana", 5000),
    ("Cristina", 9000),
    ("Arhur",3500)
)

total = 0

for f in funcionarios:
  
    total = total + f[1]
print(f"O total de salário pago é: R${total:2f}")