import traceback

try:
    idade = int(input("Digite a idade: "))
    if idade < 0 or idade > 130:
        raise ValueError("Idade deve ser entre 0 e 130!") # raise interrrompe a execução do try e gera um erro
    print("Idade correta!")
    print("Continuando o programa ......")

except ValueError as erro:
    print("Erro: ", erro)    
    