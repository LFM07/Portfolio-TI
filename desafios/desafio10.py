frutas = ['uva','maca','pera','banana','caja','jaca', 'maca', 'maca']
vegetals = ['cenoura','batata','pepino','jaca']

for fruta in frutas:
    for vegetal in vegetals:
        print(f"Fruta {fruta}, Vegetal {vegetal}")


contador = 0
for num in frutas:
    if num == 'maca':
        contador +=1


print(contador)


while True:
    x = input('Digite o nome da fruta: ')
    if x == frutas[4]:
        print("Voce acertou a fruta")
        break

