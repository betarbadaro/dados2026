
    'nome':"Adriana",
    "contato": {"email": "adriana@gmail.com", "cidade": "Rio de Janeiro"},
    "notas": [9.5, 10.0, 9.0],
},
}

print(usuarios["usuario_02"]["contato"]["email"])
print(usuarios.get("usuario_01").get("contato"))