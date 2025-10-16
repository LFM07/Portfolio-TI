import os
import shutil
import datetime


with open("C:arquivos/relatorio.txt", "r")as f:
    linhas = f.readlines()
    y = len(linhas)
    with open('outro.txt', 'w') as x:
        x.writelines(linhas)
        x.write(f'\nTotal de linhas {y}')
    


    
