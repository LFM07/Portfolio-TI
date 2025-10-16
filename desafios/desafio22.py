cidades = {
    'Alemanha' : 'Berlim',
    'Franca' : 'Paris',
    'Russia' : 'Moscou',
    'Colombia' : 'Bogota',
    'Espanha' : 'Madrid'

}

cidade_usuario = input('Digite a cidade que voce deseja: ')

if cidade_usuario in cidades:
    print(f'Cidade {cidade_usuario} , Capital e {cidades[cidade_usuario]}')
else:
    print('Cidade nao esta no dicionario')



lista1 = ['Carlos','Enzo','Vinicius','Davi','Lorenzo']
lista2 = ['Enzo','Davi','Luis','Felipe','Chiquinho']

new_list = set([pessoa for pessoa in lista1 if pessoa in lista2])

print(new_list)

def calculo(base,expoente= None):
    if expoente == None:
        return base**2
    elif base >= 1 and expoente >= 1:
        return base** expoente
    
base_1 = int(input('Digite a base: '))
exp_1 = int(input('Digite o expoente: '))

print(calculo(base_1,exp_1))