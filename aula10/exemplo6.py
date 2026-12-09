def calcular_comissao(lista: list):
  
    comissao_quant_venda = 20.00 * len(lista)
    comissao_percentual = 0.01 * sum(lista)
    return [comissao_quant_venda, comissao_percentual]

vendas = {

    "Carlos":  [200,500,1000,2000,5000,3000],
    "Ana":     [800,500,1000,2000,5000,3000],
    "Adriana": [100,500,1000,2000,5000,3000],
    "Alberto": [250,500,1000,2000,5000,3000]
    
}

for vendedor in vendas:
    comissao1, comissao2 = calcular_comissao(vendas[vendedor])
    print(f"Vendedor:{vendedor}")
    print(f"Comissão por quantidade:{comissao1:.2f}")
    print(f"Comissão por percentual:{comissao2:.2f}")