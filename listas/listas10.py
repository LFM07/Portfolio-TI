# Sets
# evitam itens duplicados

lista1 = [10, 40, 50, 70]
lista2 = [10, 40, 55, 90, 91]

num1 = set(lista1)
num2 = set(lista2)


print(num1 | num2) # union junta as listas

print(num1 - num2) #diferenca da primeira lista pra segunda

print(num1 ^ num2) # diferenca simetrica

print(num1 & num2) # tem numa lista e na outra\

# tudo isso so da pra fazer com sets

#pode criar ja um set de primeiro com chaves mas e obrigatorio a colocar itens dentro
 #nos sets da pra usar .add .remove .discard .update 
 # .intersection .difference que sao para strings