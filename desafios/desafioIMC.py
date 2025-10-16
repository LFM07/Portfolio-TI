def calculaIMC(peso, altura):

    return float(peso/altura**2)


peso_pessoa = float(input('Digite o peso da pessoa em questao: '))
altura_pessoa = float(input('Digite a altura da pessoa em questao: '))

resultado_imc = calculaIMC(peso_pessoa, altura_pessoa)

if resultado_imc < 18.5:
    print('MAGREZA ELEVADA')
elif resultado_imc >= 18.5 and resultado_imc <= 24.9:
    print('NORMAL')
elif resultado_imc <= 29.9 and resultado_imc >= 25:
    print('SOBREPESO')
elif resultado_imc >= 29.9 and resultado_imc <= 39.9:
    print('OBESIDADE')
elif resultado_imc >= 40.0:
    print('OBESIDADE MORBIDA OU GRAVE')

print(resultado_imc)