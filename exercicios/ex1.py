#Crie uma lista de números e gere uma nova lista contendo o dobro de cada número, mas apenas para os números ímpares. Imprima essa nova lista.

lista1 = [2, 3 ,4, 5, 6, 7, 8, 9]

new_list = [num * 2 for num in lista1 if num % 2 == 1]

print(new_list)
    
#Crie uma lista de palavras e gere uma nova lista contendo somente as palavras que têm mais de 5 letras. Imprima essa nova lista.

lista_palavras = ['Fruta', 'Cacau', 'Mozambique', 'Pluto', 'Paliaco']

new_palavras = [palavra for palavra in lista_palavras if len(palavra) > 5]

print(new_palavras)

#Crie uma lista de números e gere uma nova lista contendo os quadrados dos números, mas apenas para os números que são múltiplos de 3. Imprima essa nova lista.

lista2 = [2, 3 ,4, 5, 6, 7, 8, 9]

new_num = [num ** 2 for num in lista2 if num % 3 == 0]

print(new_num)

#Crie uma lista de números e gere uma nova lista contendo os números que são divisíveis por 4, mas apenas se o número também for maior que 10. Imprima essa nova lista

lista3 = [12, 13 , 14, 15, 16, 17, 18, 19]

new_num4 = [num for num in lista3 if num % 4 ==  0 and num > 10]

print(new_num4)

#Crie uma lista de números e gere uma nova lista contendo o triplo dos números, mas apenas para os números que são ímpares. Imprima essa nova lista.

lista4 = [2, 3 ,4, 5, 6, 7, 8, 9]

new_impar = [num * 3 for num in lista4 if num % 2 == 1]

print(new_impar)

#Crie uma lista de palavras e gere uma nova lista contendo apenas as palavras que começam com a letra "P". Imprima essa nova lista.

lista_palavras1 = ['Fruta', 'Cacau', 'Mozambique', 'Pluto', 'Paliaco']

new_palavras1 = [palavra for palavra in lista_palavras1 if palavra[0].lower() == 'p']

print(new_palavras1)

#Crie uma lista de números e gere uma nova lista contendo os números que são divisíveis por 5, mas apenas se o número também for par. Imprima essa nova lista.

lista5 = [20, 35 ,40, 55, 60, 75, 80, 95]

new_5 = [num for num in lista5 if num % 5 == 0 and num % 2 == 0]

print(new_5)

#Crie um dicionário a partir de uma lista de palavras, onde as chaves serão as palavras e 
#os valores serão o número de letras que são vogais (A, E, I, O, U) na palavra. Utilize compreensão de dicionários para realizar isso. Imprima o dicionário.

lista_pal = ['Fruta', 'Cacau', 'Mozambique', 'Pluto', 'Paliaco']

dicionario = {palavra :sum(1 for letra in palavra if letra.lower() in 'aeiou') for palavra in lista_pal }

print(dicionario)

#Crie uma lista de números e gere uma nova lista contendo apenas os números que possuem mais de dois divisores (ou seja, que não são primos nem 1).





lista_vogal = ['Lua', 'Sol', 'Céu', 'Terra', 'Mar', 'Oceano']


new_vogal = [palavra for palavra in lista_vogal if sum(1 for letra in palavra if letra.lower() in 'aeiou') >= 2]


print(new_vogal)


