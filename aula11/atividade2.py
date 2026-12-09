usuario = {
"nome": "Mariana",
"idade": 38,
"endereco":{"rua": "Rua Bingen,", "bairro" : "Bairro Bingen"}

}

def apresentar(nome, idade,endereco):
    print(nome)
    print(idade)
    print(endereco["rua"],endereco["bairro"])

apresentar(**usuario)       # uso de 2 ## para dicionario

numeros = [10,10,4]

def somar (a,b,c):
    print(a+b+c)
somar(*numeros)    # uso de 1 # para lista