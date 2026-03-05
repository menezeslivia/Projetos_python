#estrutura de dados parecidas com lista, as tuplas são imutáveis, enquanto listas são mutáveis. 
#Podemos criar tuplas através da classe tuple ou colocando valores separados por parenteses

frutas = ("laranja", "banana", "uva",)
letras = tuple("python")
numeros = tuple([1,2,3,4])
pais = ("Brasil",)

#acesso direto
frutas[0]
frutas[2]
frutas[-1]
frutas[-3]

#tuplas aninhadas 

matriz = (
    (1,"a",2),
    ("b", 3, 4),
    (6,5,"c")
)

matriz[0] #Vai acessar (1,"a",2)
matriz[0][0] #1
matriz [0][-1]#2
matriz[-1][-1] # "c"

#iterar

carros = ("gol", "celta", "palio",)

for carro in carros:
    print (carro)

#enumerado

for indice, carro in enumerate(carros):
    print (f"{indice}: {carro}")