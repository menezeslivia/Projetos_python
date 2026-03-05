lista = []

#metodo APPEND utilizado para adicionar elementos a uma lista
lista.append(1)
lista.append("Python")
lista.append([40,30,20])

print (lista)


lista = [1, "Python", [40,30,20]]

# METODO CLEAR utilizado para limpar 
print (lista)
lista.clear()
print (lista)

# COPY - Copia uma lista em outra variável. São objetos diferente, o que é feito em l2, não reflete na lista original

l2 = lista.copy()

print (lista)
print (l2)
print(id(l2), id(lista))

# COUNT - utilizado para contar quantas vezes um objeto aparece na lista

cores = ["vermelho", "azul", "verde", "azul"]

print (cores.count("vermelho"))
print (cores.count("azul"))
print (cores.count("verde"))

#EXTEND - Utilizado para adicionar novos elementos de outra lista

linguagens = ["python", "c", "ruby"]

linguagens.extend(["javascript", "java"])
print (linguagens)

#INDEX - Utilizado para descobrir o indice do elemento, se o elemento for repetido ele apenas emite a primeira posição

linguagens = ["javacript","java","python","c++"]

print  (linguagens.index("java"))

#POP - remove o ultimo elemento da lista, mas também é possivel tirar informando o indice*pilhas

linguagens = ["python", "c", "ruby", 'java']

linguagens.pop()
linguagens.pop(0)
print (linguagens)

#REMOVE - Forma de tirar elemento da lista por meio do nome do proprio objeto em si

linguagens.remove("ruby")
print (linguagens)

#REVERSE - espelhamento da lista

linguagens = ["python", "js", "c", "java", "csharp"]
linguagens.reverse()
print (linguagens)

#SORT - ordena a lista

linguagens = ["python", "js", "c", "java", "csharp"]
linguagens.sort() #ordena em ordem alfabetica

linguagens.sort(reverse=True) #põe em ordem alfabetica e inverte

linguagens.sort(key=lambda x: len(x)) #organiza por tamanho do item, do menor para o maior
linguagens.sort(key=lambda x: len(x), reverse=True) #organiza por tamanho do item, do maior para o menor

#LEN - ele informa o tamanho da lista
len(linguagens)

#sorted - semelhante ao sorted, porem é uma funcao

sorted(linguagens, key=lambda x: len(x)) #organiza por tamanho do item, do menor para o maior
sorted(linguagens, key=lambda x: len(x), reverse=True) #organiza por tamanho do item, do maior para o menor


