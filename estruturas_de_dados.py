# listas em python podem armazenar de maneira sequencial qualquer tipo de objeto, podemos criar listas utilizando o construtor list
# a função range ou colocando valores separados por vírgula dentro de colchetes. Listas são objetos mutáveis, portanto podemos alterar seus valores após a criação

frutas = ["laranja", "maca", "uva"]
print (frutas)

frutas = [] #uma lista vazia
print (frutas)

letras = list("python") #construtor, vai colocar uma lista onde cada letra é um elemento
print (letras)

numeros = list(range(10)) #gera uma lista de numeros iniciando pelo indice 0
print (numeros)

carro = ["Ferrari", "F8", 4200000, 2020, 2900, "São Paulo", True]
print (carro)

# acessamos os elementos a partir do indice que se inicia com 0
#indices negativos pega elementos de trás para frente

# LISTAS ANINHADAS (Matriz)

matriz = [
    [1, "a", 2],
    ["b", 3, 4],
    [6, 5, "c"]
]

#FATIAMENTO
#Além de acessar elementos diretamente, podemos extrair um conjunto de valores de uma sequência.
#Para isso basta passar o índice inicial e/ou final para acessa o conjunto.
#Podemos ainda informar quantas posições o cursor deve "pular" no acesso.

lista = ["p", "y","t","h","o","n"]

lista[2:] #começa a contar a partir do indice 2
lista[:2] #vai do zero até o ponto de parada, no caso indice 2.
lista[1:3] #inicial e um final, seguindo a logica dos indices
lista[0:3:2] #inicial, final e step. Vai de 0 a três pulando de dois em dois
lista[::] #emite tudo
lista[::-1] #emite tudo ao contrario

#ITERAR LISTAS e ENUMERATE

carros = ["gol", "celta", "palio"]

for indice, carro in enumerate(carros):
    print (f"{indice}:{carro}")

