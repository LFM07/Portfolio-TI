#filter parece com MAP

numeros = [34, 55, 9, 32]

def men20(x):
    return x > 20


print(list(filter(men20, numeros)))

print(list(filter(lambda x : x > 20, numeros)))