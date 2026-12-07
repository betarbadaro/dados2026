import traceback

try:

    temperatura = int(input("Informe a temperatura em ºC : "))


    if temperatura < -50 or temperatura > 50:
            raise ValueError("Temperatura inválida!") 

    print (f"A temperatura é{temperatura}ºC")
    

  
except ValueError as erro:
     if "invalid literal for int()" in str(erro):
         print("Você digitou um caracter, precisa informar um número inteiro")
     else:
        print("Erro:", erro)
      

     