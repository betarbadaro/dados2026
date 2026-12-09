

def imprimir_enesima(n:int):
    
    for i in range(1, n + 1):
        print(f"{i} " * i)


n = int(input("Digite um número inteiro: "))
imprimir_enesima(n)
