# tal de listas comprehhension e pra substituir o for


carros1 = ['gol', 'sandero', 'palio', 'uno', 'cronos', 'argo']

carros2 = [iten for iten in carros1 if 'a' in iten]

print(carros2)

valores = [x * 10 for x in range(6)]

#for x in range(6):
#    valores.append(x * 10)

print(valores)
