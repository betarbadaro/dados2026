paes = int(input("Digite a quantidade de pães vendidos: "))
broas = int(input("Digite a quantidade de broas vendidas: "))

total_paes = paes * 0.50
total_broas = broas * 5.00

total_arrecadado = total_paes + total_broas

poupanca = total_arrecadado * 0.10

print(f"Total arrecadado com pães: R$ {total_paes:.2f}")
print(f"Total arrecadado com broas: R$ {total_broas:.2f}")
print(f"Total arrecadado no dia: R$ {total_arrecadado:.2f}")
print(f"Valor para guardar na poupança: R$ {poupanca:.2f}")