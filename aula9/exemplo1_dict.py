aluno = {
    "nome": "Antõnio",
    "idade": 25,
    "curso": "Progamação"

}

aluno ["curso"] = "Programação em Python"
aluno["peso"] = 80
aluno["ativo"] = True

aluno.update({'bairro': 'Centro', 'uf': 'RJ'})

print(aluno.get('nome'))

for nome, curso in aluno.items():

    print(nome,curso)

aluno2 = {}

aluno2['nome'] = input("Digite o seu nome: ")
aluno2['idade'] = input("Digite a sua idade: ")
aluno2['curso'] = input("Digite o seu curso: ")

print(aluno2)

