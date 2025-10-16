# dicionarios structs no C

nome = 'luisinho'

idade = 17

aluno = {'nome': nome, 
         'idade': idade, 
         'nota_final': 'B', 
         'materias' : ['Quimica', 'Matematica', 'Biologia']}

print(aluno.get('Materias'))

print(aluno)

#atualizando itens no dicionario

aluno.update({'endereco': 'Rua A'})

print(aluno.get('endereco', 'Nao existe'))

# del remoove do dicionario

#looping dentro do dicionario

for i, j in aluno.items():
    print(i, j)

print(aluno.items())
print(aluno.keys())
print(aluno.values())