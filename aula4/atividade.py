nome = input("Nome do cliente: ")
saldo = float (input("Digite o saldo do cliente: "))
saque = float(input("Digite o valor do saque: "))

if saque <= 0:
    print("{nome} o valor do saque inválido!")

elif saque > saldo:
    print("{nome}Valor insulficiente para realizar o saque!")

else: 
    saldo -= saque
    print ("==========COMPROVANTE==========")
    print (f"Saque realizado com sucesso!\n {nome}, seu saldo atual é: R${saldo:.2f}")        
