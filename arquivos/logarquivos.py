import os
import datetime

y = datetime.datetime.now()

if os.path.exists('relatorio.txt'):
    with open('verificacao_log.txt', 'w') as x:
        x.write(f'{y} - Arquivo "relatorio.txt" - ENCONTRADO\n')

else:
    with open('verificacao_log.txt', 'w') as x:
        x.write(f'{y} - Arquivo "relatorio.txt" - NÃO ENCONTRADO\n')

if os.path.exists('log_execucao.txt'):
    with open('verificacao_log.txt', 'a') as x:
        x.write(f'{y} - Arquivo "log_execucao.txt" - ENCONTRADO\n')

else:
    with open('verificacao_log.txt', 'a') as x:
        x.write(f'{y} - Arquivo "log_execucao" - NÃO ENCONTRADO\n')

if os.path.exists('log_execucao2.txt'):
    with open('verificacao_log.txt', 'a') as x:
        x.write(f'{y} - Arquivo "log_execucao2.txt" - ENCONTRADO\n')

else:
    with open('verificacao_log.txt', 'a') as x:
        x.write(f'{y} - Arquivo "log_execucao2" - NÃO ENCONTRADO\n')




