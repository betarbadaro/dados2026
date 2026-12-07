produtos = []
quantidades = []

print("=== Cadastro de Produtos em Estoque ===")

while True:
    produto = input("Informe o nome do produto: ").strip()
    estoque = int(input("Informe a quantidade em estoque: "))

    produtos.append(produto)
    quantidades.append(estoque)
    print(f"Produto '{produto}' cadastrado com sucesso!")

    continuar = input("Deseja cadastrar um novo produto? (S/N): ").strip().upper()
    if continuar != "S":
        break
