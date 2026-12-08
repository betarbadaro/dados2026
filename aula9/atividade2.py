biblioteca = {
    "Use a Cabeça Java": {
        "autor": "Kathy Sierra",
        "ano": 2002,
        "status": "Disponível"
    },
    "O Pequeno Príncipe": {
        "autor": "Antoine de Saint-Exupéry",
        "ano": 1943,
        "status": "Disponível"
    },
    "A Culpa é das Estrelas": {
        "autor": "John Green",
        "ano": 2012,
        "status": "Disponível"
    },
    "1984": {
        "autor": "George Orwell",
        "ano": 1949,
        "status": "Disponível"
    },
    "Extraordinário": {
        "autor": "R. J. Palacio",
        "ano": 2012,
        "status": "Disponível"
    }
}

while True:

    print("\n=== MENU BIBLIOTECA ===")
    print("1 - Exibir todos os livros cadastrados e suas informações")
    print("2 - Pesquisar um livro pelo título")
    print("3 - Cadastrar um novo livro")
    print("4 - Alterar autor de um livro cadastrado")
    print("5 - Excluir um livro do dicionário")
    print("6 - Exibir a quantidade total de livros cadastrados")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

  
    if opcao == "1":
        for titulo, dados in biblioteca.items():
            print(f"\nTítulo: {titulo}")
            print(f"Autor: {dados['autor']}")
            print(f"Ano: {dados['ano']}")
            print(f"Status: {dados['status']}")


    elif opcao == "2":

        busca = input("Digite o nome do título do livro: ").strip().lower()

        encontrado = False
        for titulo, dados in biblioteca.items():
          
            if titulo.lower() == busca:
                print(f"Título: {titulo}")
                print(f"Autor: {dados['autor']}")
                print(f"Ano: {dados['ano']}")
                print(f"Status: {dados['status']}")
                encontrado = True
                break

        if not encontrado:
            print("Livro não encontrado!")

  
    elif opcao == "3":

        titulo = input("Digite o título: ")

        if titulo in biblioteca:
            print("Este livro já está cadastrado!")
        else:
            autor = input("Digite o autor: ")
            try:
                ano = int(input("Digite o ano de publicação: "))

                biblioteca[titulo] = {
                    "autor": autor,
                    "ano": ano,
                    "status": "Disponível"
                }

                print("Livro cadastrado com sucesso!")
            except ValueError:
                print("ERRO! O ano precisa ser um número inteiro.")


    elif opcao == "4":

        titulo = input("Digite o título do livro: ")

        if titulo in biblioteca:
            novo_autor = input("Digite o novo autor: ")

            biblioteca[titulo]["autor"] = novo_autor

            print("Autor alterado com sucesso!")
        else:
            print("Livro não encontrado!")

    elif opcao == "5":

        titulo = input("Digite o título do livro: ")

        if titulo in biblioteca:
            del biblioteca[titulo]
            print("Livro excluído com sucesso!")
        else:
            print("Livro não encontrado!")

   
    elif opcao == "6":

        print(f"Total de livros: {len(biblioteca)}")


    elif opcao == "0":
        print("Encerrando o programa...")
        break

    else:
        print("Opção inválida!")
         




          

    

    