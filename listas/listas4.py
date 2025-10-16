
cor_escolha = input('Escolha a cor desejada: ')


cores = ['azul', 'vermelho', 'amarelo', 'cinza']


if cor_escolha.lower() in cores:
    print('Existe no estoque')
else:
    print('Nao temos')

# .lower se for letra maiuscula ou miniscula converte tudo para minuscula
