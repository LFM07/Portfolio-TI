from array import array

#array substui tuples e listas

letras = ['a', 'b', 'c', 'd']
numeros_i = [10, 20, 30, 40]
numeros_f = [1.2 , 3.2, 5.5]

letras = array('u', ['a', 'b', 'c', 'd'])



print(letras)

#existe um site pra descobrir o typecode que fica dentro da array 
# o 'u' e para string
# 'i' inteiro
# 'f' float
#nao pode puxar uma array e puxar o typecode errado