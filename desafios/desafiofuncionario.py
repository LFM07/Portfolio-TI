funcionarios = ['Ana', 'Marcos', 'Alice', 'Pedro', 'Sofia', 'Bruno', 'Melissa']
turno_dia = ['Ana', 'Marcos', 'Alice', 'Melissa']
turno_noite = ['Pedro', 'Sofia', 'Bruno']
tem_carro = ['Marcos', 'Alice', 'Bruno', 'Melissa']

dia_carro = set(pessoa for pessoa in turno_dia if pessoa in tem_carro)

noite_carro = set(pessoa for pessoa in turno_noite if pessoa in tem_carro)

sem_carro = set(pessoa for pessoa in funcionarios if pessoa not in tem_carro)


print(dia_carro)