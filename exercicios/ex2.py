lista_A = ['Anderson', 'Jhennifer', 'Luis', 'Amanda', 'Anibal', 'Carlos']

new_A = {palavra : sum(1 for letra in palavra if letra.lower() in 'aeiou') for palavra in lista_A}

print(new_A)

lista_A = ['Anderson', 'Jhennifer', 'Luis', 'Amanda', 'Anibal', 'Carlos']

new_A = [palavra.upper() for palavra in lista_A]

print(new_A)

lista_impar = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]

new_impar = [num for num in lista_impar if num % 3 == 0]

print(new_impar)