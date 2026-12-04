
try:
    numero = int(input("Digite um nº :"))
    print(60/numero)
    print("Continuação de programa ...")

except ZeroDivisionError:
    print("ERRO! Não é posiivel dividir número por zero")  
except ValueError:
    print("ERRO! digite apenas número inteiro!")  
except Exception:
    print("ERRO! Ocorreu um erro inesperado!")    
print("Fim do programa!")      

