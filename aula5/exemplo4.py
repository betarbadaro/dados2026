senha = ""
bloqueio = 0

while senha != "123" and bloqueio < 3:
    senha = input("Digite a senha: ")
    bloqueio += 1

if senha == "123":
    print("Acesso permitido!")    


else:
    print("Senha bloqueada! Você excedeu o limite de tentativas.")    
