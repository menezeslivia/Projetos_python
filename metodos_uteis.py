# A classe string do python é famosa por ser rica em métodos e possuir uma interface muito fácil de trabalhar

# MAIÚSCULAS, MINÚSCULAS E TITULO
curso = "pYtHon"

print (curso.upper()) # Converte todos para maiusculo 
print(curso.lower())# Converte todos para minusculo
print (curso.title()) # Inicia com maiusculo e todo o resto com minusculo.

# ELIMINANDO ESPAÇOS EM BRANCO

curso = "   Python  "

print (curso.strip()) #remove os espaços em branco da esquerda e direita
print (curso.lstrip()) #remove da esquerda
print (curso.rstrip()) #remove da direita 

# JUNÇÕES E CENTRALIZAÇÃO

curso = "Python"

print (curso.center(10, '#') ) #10 é o numero de caracteres a ser ocupados e o '#' é o caractere que você quer inserir nos espaços para ter aquela quantidade de caracteres
# é util para fazer um menu bonitinho

print (".".join(curso)) #ele funciona com todo tipo de iteravel, vai passar item a item e toda vez que for passando por cada item vai adicionando o caractere que foi escolhido, nesse caso o '.'
# é mais comum utilizado em listas

