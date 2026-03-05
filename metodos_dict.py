contatos = {
    "guilherme@gmail.com": {"nome":"Guilherme", "telefone": "3333-2221"},
    "giovana@gmail.com": {"nome":"Giovana", "telefone": "3333-2121"},
    "chappie@gmail.com": {"nome":"Chappie", "telefone": "3333-2421"},
    "melaine@gmail.com": {"nome":"Melaine", "telefone": "3333-2521"}
}


# clear - limpa tudo
contatos.clear()

#copy - copia um dicionario dentro de outro dicionario, porem o copião não altera em nada no primeiro dicionario

copia = contatos.copy

#fromkeys - cria chaves para você

dict.fromkeys(["nome", "telefone"]) # {"nome": None, "telefone": None}
dict.fromkeys(["nome", "telefone"], "vazio") #{"nome": "vazio", "telefone": "vazio"}

#get
contato = {
    "guilherme@gmail.com": {"nome":"Guilherme", "telefone": "3333-2221"},
}

contato ["chave"] #keyerror

contatos.get("chave")
contatos.get("chave", {}) # se você não encontrar a chave retorne um dicionario vazio
contatos.get("guilherme@gmail.com", {}) 

#items - retorna uma lista de tuplas

#keys - retorna so as chaves do dicionário

#pop - remove valores do dicionario

contatos.pop ("guilherme@gmail.com")
contatos.pop ("guilherme@gmail.com", {}) #caso não exista, ele retorna um dicionario vazio

#popitem

contatos.popitem() # ('guilherme@gmail.com, {'nome': 'Guilherme', 'telefone': '3333-2221'})
contatos.popitem() #KeyError

#update - permite atualizar um dicionario com outro dicionario, ou os elementos
