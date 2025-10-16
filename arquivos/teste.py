import os
import datetime

arquivos = ['dados.csv', 'usuarios.txt', 'config.yaml', 'backup.zip', 'relatorio.txt']

y = datetime.datetime.now()

with open('checagem_arquivos.txt', 'w') as log:
    for arquivo in arquivos:
        status = f'Encontrado {arquivo}, {y}' if os.path.exists(arquivo) else f'Nao Encontrado {arquivo}, {y}'

        log.write(f'{y} - Arquivo "{arquivo}" - {status}\n')