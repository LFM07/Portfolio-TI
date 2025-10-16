import os 
import shutil
import datetime


with open("C:arquivos/numeros.txt", "r") as x:
    linhas = x.readlines()
    for num in linhas:
        num = num.strip()
        if num.isdigit():
            if int(num) % 2 == 0:
                with open('pares.txt', 'a') as log:
                    log.write(num + '\n')