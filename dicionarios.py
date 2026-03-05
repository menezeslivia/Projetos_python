# dicionario é um conjunto não-ordenado de pares chave:valor, onde as chaves são unicas em uma dada instância do dicionário.

pessoa = {"nome": "Guilherme", "idade": 28}
pessoa = dict (nome="Guilherme", idade =28)

pessoa ["telefone"] = "3333-1234" # {"nome": "Guilherme", "idade":28, "telefone":"3333-1234"}

# acessando os dados

pessoa["nome"]
pessoa["idade"]
pessoa["telefone"]

#Alterando
pessoa ["nome"] = "Maria"

#dicionarios aninhados

contatos = {
    "guilherme@gmail.com": {"nome": "Guilherme", "telefone": "3333-1234"},
    "bruna@gmail.com": {"nome": "Bruna", "telefone": "3333-1234"},
    "rafaela@gmail.com": {"nome": "Rafaela", "telefone": "3333-1234"}
}

telefone = contatos ["bruna@gmail.com"]["telefone"]
print (telefone)