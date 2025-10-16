import os
import shutil

palavra = input('Qual palavra voce quer buscar dentro do texto: ')

with open("C:arquivos/relatorio.txt", "r")as f:
    linhas = f.readlines()
    for linha in linhas:
        if palavra in linha:
            with open('encontrados.txt', 'w') as x:
                x.write(linha)
