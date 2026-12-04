#)Faça um programa que receba a temperatura média de cada mês do ano e armazene-as em uma lista.
#  Em seguida, calcule a média anual das temperaturas
#  e mostre a média calculada juntamente com todas as temperaturas acima da média anual,
#  e em que mês elas ocorreram (mostrar o mês por extenso: 1 – Janeiro, 2 – Fevereiro, . . . ).

meses = ["Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho",
         "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"]

temperaturas = []


for i in range(12):
     
     temp = float(input(f"Informe a temperatura média de {meses [i]}: "))
    
     temperaturas.append(temp) 

  
soma = 0
for i in range(12):
    soma = soma + temperaturas[i]

media = soma / 12

print("Média anual:", round(media))


print("Temperaturas acima da média:")
for i in range(12):
    if temperaturas[i] > media:
        print(i + 1, "-", meses[i], ":", temperaturas[i])
