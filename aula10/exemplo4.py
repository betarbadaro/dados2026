def operacoes (a,b):
    return[a+b, a-b, a*b, a/b]

div = operacoes(10,2)

print(f"Divisão:{div[3]}")

# FUNÇÕES COM MAIS DE UM RETORNO

def operacoes (a,b):
    return a + b, a - b, a * b, a / b

soma, sub, mult, div = operacoes(10,2)
print(f'Soma: {soma}\n'
      f'Subtração: {sub}\n'
      f'Multiplicação: {mult}\n'
      f'Divisão: {div}\n'
      )


def operacoes2(a, b):
    return {
        "soma": a + b,
        "subtracao": a - b,
        "multiplicacao": a * b, 
        "divisao": a / b
        }


resultados = operacoes2(10, 2)
print(resultados["subtracao"])