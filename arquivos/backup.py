import os 
import datetime
import shutil

y = datetime.datetime.now


lista = ['checagem_arquivos.txt', 'relatorio.txt', 'log_execucao.txt', 'vagabundo.txt']

os.makedirs('backup_2025-04-07', exist_ok = True)

with open('backup_2025-04-07/relatorio_backup.txt', 'w') as log:
    for arquivos in lista:
        if os.path.exists(arquivos):
            status = f'{y} - ENCONTRADO: {arquivos}\n'
            shutil.copy(arquivos, 'backup_2025-04-07')
        else:
            status = f'{y}- NAO ENCONTRADO: {arquivos}\n'
        
        log.write(status)