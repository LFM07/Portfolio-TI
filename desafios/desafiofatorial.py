def fatorial(num):
    contador = 1
    for i in range(1, num +1):
        contador *= i
    return contador


print(fatorial(10))



def dobro(num):
    return num*2


def quadrado(numero_1):
    return numero_1 **2


x = int(input('Digite um numero:'))

print(quadrado(dobro(x)))


cubo = lambda x: x **3 

print(cubo(2))

multiplicacao = lambda x, y: x*y

print(multiplicacao(2,3))

par_impar = lambda z : 'par' if z % 2 == 0 or 'impar' else z % 2 == 1

vapo = int(input('Digite o numero : '))

print(par_impar(vapo))