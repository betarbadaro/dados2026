import traceback

try:

    idade = int(input("Informe a sua idade: "))
  

    if idade <= 0:
        print("ERRO! Não pode ser zero ou  negativa!")

    elif idade >= 130:   
            print("ERRO! Idade acima do limite!")

    else:

      print(f"A idade nformada é {idade}")

except ValueError:
     traceback.print_exc() # imprime a linha de erro para o programador

     print("ERRO! Idade precisa ser um número inteiro!")

finally:
     print("Fim do programa!")
     


