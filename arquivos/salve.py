import os
import shutil
import datetime

y = datetime.datetime.now()

with open('log_execucao.txt', 'a') as x:
    x.write(f'Execucao registrada em: [{y.strftime('%Y-%m-%d %H:%M:%S')}]\n')





