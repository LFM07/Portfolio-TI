import os
import shutil



with open("arquivos/relatoriotexto.txt", 'r') as x:
    linhas = x.readlines()
    qtd_linhas = len(linhas)
    contador = 0
    for linha in linhas:
        palavras = linha.split()
        contador += len(palavras)
    with open('estatisticas.txt', 'a') as log:
        log.write(f"Total de linhas = {qtd_linhas}\n")
        log.write(str(contador))