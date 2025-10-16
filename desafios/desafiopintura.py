def calcula_parede(altura, largura):
    area = altura*largura
    return area


tinta = int(input("Qual e o rendimento da lata(mquadrados): "))
altura_parede = float(input('Qual e a altura da parede: '))
largura_parede = float(input('Qual e a largura da parede: '))


rendimento = calcula_parede(altura_parede, largura_parede) / tinta

print(f'Voce precisa  de {rendimento} de tinta')

    
