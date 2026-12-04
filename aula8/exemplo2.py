try:
    numeros = [20,40,19]
    print(numeros[3])
except IndexError:
    print("ERRO! Tentativa de acesso a um indíce fora da faixa do vetor")
finally:
    print("Fecha os arquivos, encerrar conexão com banco de dados.")
print("Fim do programa!")        
