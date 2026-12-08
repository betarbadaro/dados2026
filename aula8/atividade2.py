produtos = []
quantidades = []

print("=== Cadastro de Produtos em Estoque ===")

while True:

    try:
        produto = input("Informe o nome do produto: ").strip()

        if produto == "":
            raise ValueError("O nome do produto não pode ficar vazio!")

        estoque = int(input("Informe a quantidade em estoque: "))

        if estoque < 0:
            raise ValueError("A quantidade não pode ser negativa!")

        produtos.append(produto)
        quantidades.append(estoque)
        print(f"Produto '{produto}' cadastrado com sucesso!")

    except ValueError as erro:
        if "invalid literal for int()" in str(erro):
            print("ERRO! Valor inválido, informe um número inteiro (sem letras ou casas decimais).")
        else:
            print("ERRO:", erro)

    except Exception:
        print("ERRO! Ocorreu um erro inesperado!")

    finally:
        print("-" * 40)

    # Só aceita S ou N; qualquer outra resposta pergunta novamente
    continuar = input("Deseja cadastrar um novo produto? (S/N): ").strip().upper()
    while continuar not in ("S", "N"):
        print("Opção inválida! Digite apenas S ou N.")
        continuar = input("Deseja cadastrar um novo produto? (S/N): ").strip().upper()

    if continuar == "N":
        break


print("\n=== Produtos em Estoque ===")

total = 0
for i in range(len(produtos)):
    print(f"{produtos[i]} - {quantidades[i]} unidades")
    total += quantidades[i]

print(f"\nQuantidade de produtos cadastrados: {len(produtos)}")
print(f"Total de itens em estoque: {total}")
print("Fim do programa!")
